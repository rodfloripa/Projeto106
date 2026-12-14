from rdflib import Graph
from pyshacl import validate

g = Graph()
g.parse("vocab.ttl", format="turtle")
g.parse("ontologia.ttl", format="turtle")
print(f"Triplas carregadas: {len(g)}")

shacl_g = Graph()
shacl_g.parse("regras.shacl", format="turtle")
conforms, _, report = validate(g, shacl_graph=shacl_g)
print("SHACL valido?", conforms)
print(report)

res = g.query("""
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
SELECT ?c ?label WHERE {
  ?c a skos:Concept ; skos:prefLabel ?label .
  FILTER(LANG(?label) = 'it')
}
""")
for c, label in res:
    print("-", label)
