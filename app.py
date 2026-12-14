from rdflib import Graph
from pyshacl import validate
import streamlit as st

st.set_page_config(page_title="Culinária Italiana - Ontologia", layout="wide")
st.title("Culinária Italiana - Pipeline de Ontologia")

g = Graph()
g.parse("vocab.ttl", format="turtle")
g.parse("ontologia.ttl", format="turtle")

shacl_g = Graph()
shacl_g.parse("regras.shacl", format="turtle")
conforms, _, shacl_report = validate(g, shacl_graph=shacl_g)

col1, col2, col3 = st.columns(3)
col1.metric("Total de triplas", len(g))
col2.metric("Conceitos SKOS", len(list(g.subjects(predicate=None))))
col3.metric("Validação SHACL", "Válido" if conforms else "Com avisos/falhas")

aba_explorar, aba_shacl, aba_sparql = st.tabs(["Explorar Conceitos", "Validação SHACL", "Consulta SPARQL"])

with aba_explorar:
    query_conceitos = """
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

    SELECT ?c ?labelPt ?labelIt ?altPt ?altIt ?broader ?related WHERE {
      ?c a skos:Concept .
      OPTIONAL { ?c skos:prefLabel ?labelPt . FILTER(LANG(?labelPt) = 'pt') }
      OPTIONAL { ?c skos:prefLabel ?labelIt . FILTER(LANG(?labelIt) = 'it') }
      OPTIONAL { ?c skos:altLabel ?altPt . FILTER(LANG(?altPt) = 'pt') }
      OPTIONAL { ?c skos:altLabel ?altIt . FILTER(LANG(?altIt) = 'it') }
      OPTIONAL { ?c skos:broader ?broader }
      OPTIONAL { ?c skos:related ?related }
    }
    ORDER BY ?c
    """

    conceitos_map = {}
    for row in g.query(query_conceitos):
        uri = str(row.c)
        nome_local = uri.split("#")[-1]
        if uri not in conceitos_map:
            conceitos_map[uri] = {
                "uri": uri,
                "id": nome_local,
                "pt": str(row.labelPt) if row.labelPt else None,
                "it": str(row.labelIt) if row.labelIt else None,
                "alt": set(),
                "broader": set(),
                "related": set(),
            }
        if row.altPt:
            conceitos_map[uri]["alt"].add(str(row.altPt))
        if row.altIt:
            conceitos_map[uri]["alt"].add(str(row.altIt))
        if row.broader:
            conceitos_map[uri]["broader"].add(str(row.broader).split("#")[-1])
        if row.related:
            conceitos_map[uri]["related"].add(str(row.related).split("#")[-1])

    todos_termos = set()
    for item in conceitos_map.values():
        for val in [item["pt"], item["it"], item["id"], *item["alt"]]:
            if val:
                todos_termos.add(val)
    lista_termos_disponiveis = sorted(todos_termos, key=str.lower)

    col_filtro, col_termo = st.columns([1, 2])
    idioma = col_filtro.selectbox("Idioma preferencial", ["PT (fallback IT)", "IT (fallback PT)", "Todos os rótulos"])
    atalho_termo = col_termo.selectbox(
        "Filtrar por conceito ou sinônimo disponível",
        [""] + lista_termos_disponiveis,
        format_func=lambda x: "— todos os disponíveis —" if x == "" else x,
    )

    with st.expander(f"Todos os conceitos e sinônimos disponíveis ({len(lista_termos_disponiveis)})", expanded=True):
        st.write(", ".join(lista_termos_disponiveis))

    termo_efetivo = atalho_termo.strip().lower()

    itens_exibicao = []
    for item in conceitos_map.values():
        if idioma == "PT (fallback IT)":
            titulo = item["pt"] or item["it"] or item["id"]
        elif idioma == "IT (fallback PT)":
            titulo = item["it"] or item["pt"] or item["id"]
        else:
            rotulos = [r for r in [item["pt"], item["it"]] if r]
            titulo = " / ".join(rotulos) if rotulos else item["id"]

        texto_busca = " ".join([
            titulo,
            item["pt"] or "",
            item["it"] or "",
            " ".join(item["alt"]),
            item["id"],
        ]).lower()

        if termo_efetivo and termo_efetivo not in texto_busca:
            continue
        itens_exibicao.append((titulo, item))

    st.caption(f"Exibindo {len(itens_exibicao)} conceito(s)")

    if not itens_exibicao:
        st.info("Nenhum conceito corresponde ao filtro atual.")
    else:
        opcoes = [t for t, _ in itens_exibicao]
        selecionado_titulo = st.selectbox("Selecione um conceito para inspecionar as relações", opcoes)
        selecionado = dict(itens_exibicao)[selecionado_titulo]

        st.markdown(f"### {selecionado_titulo}")
        st.write(f"**URI:** `{selecionado['uri']}`")
        st.write(f"**Rótulo PT:** {selecionado['pt'] or '—'} | **Rótulo IT:** {selecionado['it'] or '—'}")
        st.write(f"**Termos alternativos (altLabel):** {', '.join(sorted(selecionado['alt'])) or 'Nenhum'}")
        st.write(f"**Mais amplo (skos:broader):** {', '.join(sorted(selecionado['broader'])) or 'Nenhum'}")
        st.write(f"**Relacionado (skos:related):** {', '.join(sorted(selecionado['related'])) or 'Nenhum'}")

with aba_shacl:
    st.write("**Resultado:**", "Em conformidade (`True`)" if conforms else "Não conforme (`False`)")
    st.code(shacl_report, language="text")

with aba_sparql:
    query_padrao = """PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?conceito ?labelPT ?labelIT WHERE {
  ?conceito a skos:Concept .
  OPTIONAL { ?conceito skos:prefLabel ?labelPT . FILTER(LANG(?labelPT) = 'pt') }
  OPTIONAL { ?conceito skos:prefLabel ?labelIT . FILTER(LANG(?labelIT) = 'it') }
}"""
    query_custom = st.text_area("Edite e execute uma consulta SPARQL", value=query_padrao, height=180)
    if st.button("Executar SPARQL"):
        try:
            resultados = list(g.query(query_custom))
            linhas = [
                {col: str(val) if val is not None else "" for col, val in zip(row.labels, row)}
                for row in resultados
            ]
            st.dataframe(linhas, use_container_width=True)
        except Exception as exc:
            st.error(f"Erro na consulta SPARQL: {exc}")
