
# Culinária Italiana – Pipeline de Ontologia

## 1. Objetivo

<p align="justify">Pipeline completo de engenharia do conhecimento e Web Semântica aplicado ao domínio da gastronomia italiana, integrando vocabulário controlado bilíngue (português e italiano), modelagem ontológica, validação automática de restrições, consultas semânticas e visualização interativa.</p>

<p align="justify">O projeto demonstra como transformar informações gastronômicas em conhecimento estruturado e interpretável por máquinas, utilizando tecnologias abertas para representar conceitos, estabelecer relacionamentos, organizar terminologias multilíngues e validar a consistência dos dados.</p>

## 2. Fundamentos da Web Semântica

<p align="justify">A arquitetura utiliza tecnologias complementares da Web Semântica, cada uma responsável por uma etapa da representação e organização do conhecimento: RDF, RDFS, SKOS e OWL.</p>

### 2.1. RDF – Representação dos Dados

<p align="justify">O RDF (Resource Description Framework) representa informações por meio de triplas compostas por sujeito, predicado e objeto. Essas triplas estabelecem relacionamentos entre recursos e permitem estruturar os dados em grafos de conhecimento.</p>

<p align="justify">Considerando o domínio da culinária italiana, podemos representar uma pizza e seus ingredientes por meio das seguintes declarações:</p>

```turtle
@prefix ex: <http://example.org/italian-food#> .

ex:Pizza ex:temIngrediente ex:Queijo .
ex:Pizza ex:temIngrediente ex:Tomate .
ex:Pizza ex:origem "Itália" .
```

<p align="justify">Nesse exemplo, temos três informações: Pizza possui Queijo como ingrediente, Pizza possui Tomate como ingrediente e sua origem é a Itália.</p>

<p align="justify"><strong>Em resumo:</strong> RDF representa os dados e seus relacionamentos por meio de grafos de triplas.</p>

### 2.2. RDFS – Organização e Hierarquia

<p align="justify">O RDFS (RDF Schema) permite definir classes, propriedades e hierarquias entre conceitos. Dessa forma, é possível organizar os recursos em categorias e estabelecer relações de especialização entre classes.</p>

```turtle
@prefix ex: <http://example.org/italian-food#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

ex:Alimento a rdfs:Class .
ex:Prato a rdfs:Class .
ex:Pizza a rdfs:Class .

ex:Prato rdfs:subClassOf ex:Alimento .
ex:Pizza rdfs:subClassOf ex:Prato .
```

<p align="justify">A estrutura estabelece a seguinte hierarquia:</p>

```text
Alimento
   |
  Prato
   |
  Pizza
```

<p align="justify">Com essa organização, podemos inferir que Pizza é uma subclasse de Prato e, consequentemente, também pertence à hierarquia de Alimento.</p>

<p align="justify"><strong>Em resumo:</strong> RDFS organiza os conceitos em classes, propriedades e hierarquias.</p>

### 2.3. SKOS – Vocabulário e Sinônimos

<p align="justify">O SKOS (Simple Knowledge Organization System) permite organizar vocabulários controlados, tesauros e conceitos multilíngues. É especialmente útil para representar diferentes nomes e sinônimos associados a um mesmo conceito.</p>

<p align="justify">No exemplo da culinária italiana, podemos representar os termos Pizza, Massa e Macarrão da seguinte maneira:</p>

```turtle
@prefix ex: <http://example.org/italian-food#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

ex:Pizza a skos:Concept ;
    skos:prefLabel "Pizza"@pt ;
    skos:prefLabel "Pizza"@it ;
    skos:altLabel "Piza"@pt .

ex:Massa a skos:Concept ;
    skos:prefLabel "Massa"@pt ;
    skos:prefLabel "Pasta"@it ;
    skos:altLabel "Macarrão"@pt .
```

<p align="justify">As principais propriedades utilizadas possuem as seguintes funções:</p>

- `skos:prefLabel`: define o rótulo preferencial do conceito.
- `skos:altLabel`: define nomes alternativos ou sinônimos.
- `@pt`: identifica o idioma português.
- `@it`: identifica o idioma italiano.

<p align="justify">Assim, uma busca pelo termo Macarrão pode recuperar o conceito Massa, permitindo que diferentes expressões linguísticas sejam associadas ao mesmo conceito.</p>

<p align="justify"><strong>Em resumo:</strong> SKOS organiza conceitos, sinônimos e vocabulários multilíngues.</p>

### 2.4. OWL – Definição Formal da Ontologia

<p align="justify">OWL (Web Ontology Language) permite definir formalmente classes, propriedades, relacionamentos e restrições semânticas. Sua expressividade é superior à do RDFS, possibilitando a construção de ontologias mais detalhadas e a realização de inferências lógicas.</p>

<p align="justify">Por exemplo, podemos definir Pizza como uma classe de Prato, Ingrediente como uma classe própria e temIngrediente como uma propriedade que relaciona pratos aos seus ingredientes.</p>

```turtle
@prefix ex: <http://example.org/italian-food#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

ex:Prato a owl:Class .
ex:Pizza a owl:Class ;
    rdfs:subClassOf ex:Prato .

ex:Ingrediente a owl:Class .

ex:temIngrediente a owl:ObjectProperty ;
    rdfs:domain ex:Prato ;
    rdfs:range ex:Ingrediente .

ex:Queijo a owl:NamedIndividual, ex:Ingrediente .
```

<p align="justify">As principais construções utilizadas são:</p>

- `owl:Class`: define uma classe da ontologia.
- `owl:ObjectProperty`: define uma propriedade que relaciona indivíduos.
- `rdfs:domain`: define o domínio da propriedade.
- `rdfs:range`: define o tipo esperado do objeto relacionado.
- `owl:NamedIndividual`: identifica um indivíduo nomeado da ontologia.

<p align="justify"><strong>Em resumo:</strong> OWL permite expressar formalmente o significado dos conceitos e seus relacionamentos, possibilitando inferências mais sofisticadas.</p>

### 2.5. Comparação entre RDF, RDFS, SKOS e OWL

| Tecnologia | Principal função | Exemplo |
|---|---|---|
| RDF | Representar dados | Pizza tem Queijo |
| RDFS | Organizar classes e hierarquias | Pizza é um Prato |
| SKOS | Organizar vocabulários e sinônimos | Macarrão é um rótulo alternativo de Massa |
| OWL | Definir semântica e restrições formais | Pizza é uma classe de Prato |

## 3. Arquitetura e Tecnologias

<p align="justify">O projeto reúne seis padrões e tecnologias fundamentais da pilha de Web Semântica em um fluxo de processamento ponta a ponta:</p>

<p align="justify"><strong>1. RDF (Resource Description Framework):</strong> Representação dos dados em grafos de triplas (<code>sujeito</code>, <code>predicado</code>, <code>objeto</code>), utilizando o formato Turtle (<code>.ttl</code>).</p>

<p align="justify"><strong>2. SKOS (Simple Knowledge Organization System):</strong> Estruturação do tesauro e do vocabulário controlado bilíngue (<code>@pt</code> e <code>@it</code>), incluindo rótulos preferenciais (<code>skos:prefLabel</code>), sinônimos (<code>skos:altLabel</code>), hierarquia (<code>skos:broader</code>) e associações semânticas (<code>skos:related</code>).</p>

<p align="justify"><strong>3. RDFS & OWL (Web Ontology Language):</strong> Definição formal de classes (<code>ex:Alimento</code>, <code>ex:Prato</code>, <code>ex:Pizza</code> e <code>ex:Ingrediente</code>), hierarquias (<code>rdfs:subClassOf</code>) e propriedades de objeto com domínio e imagem (<code>ex:temIngrediente</code>).</p>

<p align="justify"><strong>4. SHACL (Shapes Constraint Language):</strong> Validação automatizada da integridade estrutural e semântica do grafo por meio da biblioteca <code>pyshacl</code>.</p>

<p align="justify"><strong>5. SPARQL:</strong> Extração e filtragem multilíngue de conceitos e relacionamentos sobre o grafo unificado, utilizando a biblioteca <code>rdflib</code>.</p>

<p align="justify"><strong>6. Streamlit:</strong> Interface web interativa para exploração do vocabulário, inspeção de relações semânticas, auditoria SHACL e execução de consultas SPARQL em tempo real.</p>

## 4. Integração das Tecnologias

<p align="justify">As tecnologias trabalham de forma complementar na construção do grafo de conhecimento. O RDF fornece a estrutura de representação dos dados; o RDFS organiza as classes e hierarquias; o SKOS gerencia os conceitos e suas terminologias multilíngues; e o OWL formaliza a semântica da ontologia, permitindo inferências lógicas.</p>

<p align="justify">As demais tecnologias complementam o fluxo: SHACL verifica a conformidade dos dados, SPARQL permite consultar o conhecimento representado e Streamlit disponibiliza uma interface para exploração e auditoria.</p>

```text
             GRAFO DE CONHECIMENTO
                      |
                     RDF
                      |
             +--------+--------+
             |                 |
            RDFS              SKOS
             |                 |
        Hierarquias       Vocabulários
             |             e sinônimos
             |                 |
             +--------+--------+
                      |
                     OWL
                      |
              Ontologia formal
                      |
              Inferência lógica
                      |
              +-------+-------+
              |               |
            SHACL           SPARQL
              |               |
          Validação        Consultas
              |               |
              +-------+-------+
                      |
                  Streamlit
                      |
             Interface interativa
```

## 5. Estrutura do Repositório

<p align="justify">O projeto apresenta uma organização modular, separando os arquivos responsáveis pelo vocabulário, pela ontologia, pelas regras de validação, pelas consultas semânticas e pela interface de exploração.</p>

```text
projeto_ontologia_pipeline/
├── vocab.ttl          # Vocabulário controlado bilíngue (SKOS + RDF)
├── ontologia.ttl      # Definição de classes e propriedades (RDFS + OWL)
├── regras.shacl       # Restrições e regras de integridade (SHACL)
├── consultas.sparql   # Consulta de referência para extração de rótulos
├── consulta.py        # Script CLI de carga, validação SHACL e consulta SPARQL
├── app.py             # Aplicação interativa em Streamlit
├── requirements.txt   # Dependências do projeto
└── README.md          # Documentação
```

## 6. Demonstração da Interface

<p align="justify">A interface desenvolvida em Streamlit apresenta métricas consolidadas do grafo, incluindo o total de triplas, a quantidade de conceitos mapeados e o status de conformidade SHACL. Também permite filtrar conceitos por idioma ou termo disponível e inspecionar suas propriedades semânticas.</p>

<p align="justify">Um exemplo é a busca pelo sinônimo <code>Macarrão</code>, que permite localizar diretamente o conceito <code>Massa</code>, identificado pelo URI <code>http://example.org/italian-food#Pasta</code>. A interface possibilita examinar seus relacionamentos por meio das propriedades <code>skos:altLabel</code>, <code>skos:broader</code> e <code>skos:related</code>.</p>



![Figura 1 – Interface do pipeline de ontologia](fig1.png)

**Figura 1 – Interface interativa em Streamlit para exploração do vocabulário e visualização das relações semânticas da ontologia.**

## 7. Como Executar

### 7.1. Clonar o Repositório

<p align="justify">Clone o repositório do GitHub e acesse o diretório do projeto:</p>

```bash
git clone https://github.com/rodfloripa/Projeto106.git
cd Projeto106
```

### 7.2. Criar e Ativar o Ambiente Virtual

<p align="justify">Crie um ambiente virtual Python para isolar as dependências do projeto e ative-o:</p>

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 7.3. Instalar as Dependências

<p align="justify">Instale as bibliotecas necessárias utilizando o arquivo <code>requirements.txt</code>:</p>

```bash
pip install -r requirements.txt
```

### 7.4. Executar o Pipeline pelo Terminal

<p align="justify">Execute o script responsável pelo carregamento dos dados, validação SHACL e consultas SPARQL:</p>

```bash
python consulta.py
```

### 7.5. Iniciar a Interface Interativa

<p align="justify">Inicie a aplicação Streamlit para explorar visualmente o vocabulário e as relações semânticas:</p>

```bash
streamlit run app.py
```

## 8. Conclusão

<p align="justify">O projeto demonstra como combinar padrões abertos da Web Semântica em um pipeline reproduzível e auditável. A integração entre RDF, RDFS, SKOS e OWL permite representar dados, organizar hierarquias, desambiguar termos multilíngues e formalizar o conhecimento do domínio gastronômico.</p>

<p align="justify">A camada SHACL contribui para garantir a qualidade estrutural e semântica dos dados antes de seu consumo, enquanto SPARQL amplia as possibilidades de recuperação e exploração dos conceitos e relacionamentos. Por sua vez, Streamlit oferece uma interface interativa para inspeção e validação do conhecimento representado.</p>

<p align="justify">Dessa forma, a solução estabelece um fluxo completo que conecta organização terminológica, modelagem ontológica, validação automatizada, consultas semânticas e visualização interativa, demonstrando como a Web Semântica pode ser aplicada à construção de sistemas de conhecimento estruturado e reutilizável.</p>

**Ajuste importante:** mantive os exemplos didáticos separados da implementação do repositório. Assim, o README explica primeiro os fundamentos de cada tecnologia e depois apresenta como elas são utilizadas no pipeline.
