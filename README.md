

# Culinária Italiana – Pipeline de Ontologia

## 1. Objetivo

<p align="justify">Pipeline completo de engenharia do conhecimento e Web Semântica aplicado ao domínio da gastronomia italiana, integrando vocabulário controlado bilíngue (português e italiano), modelagem ontológica, validação automática de restrições, consultas semânticas e visualização interativa.</p>

## 2. Arquitetura e Tecnologias

<p align="justify">O projeto reúne seis padrões fundamentais da pilha de Web Semântica em um fluxo de processamento ponta a ponta:</p>

<p align="justify"><strong>1. RDF (Resource Description Framework):</strong> Representação dos dados em grafos de triplas (<code>sujeito</code>, <code>predicado</code>, <code>objeto</code>), utilizando o formato Turtle (<code>.ttl</code>).</p>

<p align="justify"><strong>2. SKOS (Simple Knowledge Organization System):</strong> Estruturação do tesauro e do vocabulário controlado bilíngue (<code>@pt</code> e <code>@it</code>), incluindo rótulos preferenciais (<code>skos:prefLabel</code>), sinônimos (<code>skos:altLabel</code>), hierarquia (<code>skos:broader</code>) e associações semânticas (<code>skos:related</code>).</p>

<p align="justify"><strong>3. RDFS & OWL (Web Ontology Language):</strong> Definição formal de classes (<code>ex:Alimento</code>, <code>ex:Prato</code>, <code>ex:Pizza</code> e <code>ex:Ingrediente</code>), hierarquias (<code>rdfs:subClassOf</code>) e propriedades de objeto com domínio e imagem (<code>ex:temIngrediente</code>).</p>

<p align="justify"><strong>4. SHACL (Shapes Constraint Language):</strong> Validação automatizada da integridade estrutural e semântica do grafo por meio da biblioteca <code>pyshacl</code>.</p>

<p align="justify"><strong>5. SPARQL:</strong> Extração e filtragem multilíngue de conceitos e relacionamentos sobre o grafo unificado, utilizando a biblioteca <code>rdflib</code>.</p>

<p align="justify"><strong>6. Streamlit:</strong> Interface web interativa para exploração do vocabulário, inspeção de relações semânticas, auditoria SHACL e execução de consultas SPARQL em tempo real.</p>

## 3. Estrutura do Repositório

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

## 4. Demonstração da Interface

<p align="justify">A interface desenvolvida em Streamlit apresenta métricas consolidadas do grafo, incluindo o total de triplas, a quantidade de conceitos mapeados e o status de conformidade SHACL. Também permite filtrar conceitos por idioma ou termo disponível e inspecionar suas propriedades semânticas.</p>

<p align="justify">Um exemplo é a busca pelo sinônimo <code>Macarrão</code>, que permite localizar diretamente o conceito <code>Massa</code>, identificado pelo URI <code>http://example.org/italian-food#Pasta</code>. A interface possibilita examinar seus relacionamentos por meio das propriedades <code>skos:altLabel</code>, <code>skos:broader</code> e <code>skos:related</code>.</p>




![Figura 1 – Interface do pipeline de ontologia](fig1.png)

**Figura 1 – Interface interativa em Streamlit para exploração do vocabulário e visualização das relações semânticas da ontologia.**

## 5. Como Executar

### 5.1. Clonar o Repositório

<p align="justify">Clone o repositório do GitHub e acesse o diretório do projeto:</p>

```bash
git clone https://github.com/rodfloripa/Projeto106.git
cd Projeto106
```

### 5.2. Criar e Ativar o Ambiente Virtual

<p align="justify">Crie um ambiente virtual Python para isolar as dependências do projeto e ative-o:</p>

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 5.3. Instalar as Dependências

<p align="justify">Instale as bibliotecas necessárias utilizando o arquivo <code>requirements.txt</code>:</p>

```bash
pip install -r requirements.txt
```

### 5.4. Executar o Pipeline pelo Terminal

<p align="justify">Execute o script responsável pelo carregamento dos dados, validação SHACL e consultas SPARQL:</p>

```bash
python consulta.py
```

### 5.5. Iniciar a Interface Interativa

<p align="justify">Inicie a aplicação Streamlit para explorar visualmente o vocabulário e as relações semânticas:</p>

```bash
streamlit run app.py
```

## 6. Conclusão

<p align="justify">O projeto demonstra como combinar padrões abertos da Web Semântica em um pipeline reproduzível e auditável. A integração entre SKOS e OWL permite desambiguar termos multilíngues e formalizar hierarquias do domínio sem perda semântica, enquanto a camada SHACL garante a qualidade estrutural e semântica dos dados antes de seu consumo analítico ou utilização em aplicações baseadas em grafos de conhecimento.</p>

<p align="justify">A integração com SPARQL amplia as possibilidades de recuperação e exploração dos conceitos e relacionamentos, enquanto o Streamlit oferece uma interface interativa para inspeção e validação do conhecimento representado. Dessa forma, a solução estabelece um fluxo completo que conecta organização terminológica, modelagem ontológica, validação automatizada e exploração semântica.</p>

