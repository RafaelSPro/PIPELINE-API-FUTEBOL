# Projeto Pipeline API Futebol

# Pipeline API Futebol

Projeto de Engenharia de Dados desenvolvido para extrair, armazenar, transformar e validar dados do Campeonato Brasileiro Série A 2026, utilizando a API Football-Data.org.

O objetivo é construir um pipeline de dados utilizando inicialmente um ambiente local, com possibilidade de integração futura com o Google Cloud Platform (GCP).

## Objetivos do projeto

- Consumir dados de uma API esportiva.
- Armazenar os dados brutos em formato JSON.
- Realizar transformações e limpeza utilizando Python e Pandas.
- Armazenar os dados tratados em formato Parquet.
- Implementar validações de qualidade dos dados.
- Desenvolver testes automatizados com Pytest.
- Evoluir o projeto para orquestração com Apache Airflow e Docker.
- Preparar a arquitetura para futura integração com serviços do Google Cloud.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento do pipeline |
| Requests | Requisições HTTP à API |
| Pandas | Manipulação e transformação dos dados |
| PyArrow | Armazenamento em Parquet |
| Pytest | Testes automatizados |
| Git e GitHub | Versionamento do projeto |
| WSL2 / Ubuntu | Ambiente de desenvolvimento |

## Fonte dos dados

**API:** [Football-Data.org](https://www.football-data.org/)

**Competição:** Campeonato Brasileiro Série A (BSA).

**Temporada:** 2026.

Endpoints utilizados:
- `/v4/competitions/BSA/matches`
- `/v4/competitions/BSA/teams`

A autenticação é realizada por meio de uma chave de API armazenada em variável de ambiente, utilizando arquivo `.env`.

## Arquitetura do pipeline

O projeto utiliza a arquitetura Medallion, dividida em camadas:

### Bronze — Dados brutos

Extração dos dados da API e armazenamento das respostas originais em arquivos JSON.

### Silver — Dados tratados

Transformação dos dados utilizando Pandas, seleção de campos relevantes, padronização dos nomes das colunas e conversão dos tipos de dados.

Os dados tratados são armazenados em arquivos Parquet.

### Gold — Dados analíticos

Etapa planejada para construção de tabelas analíticas, como classificação do campeonato e indicadores de desempenho dos times.

## Estrutura do projeto

```text
pipeline-api-futebol/
│
├── config/
│   └── config.py
│
├── data/
│   ├── bronze/
│   │   ├── partidas/
│   │   └── times/
│   │
│   └── prata/
│       ├── partidas/
│       └── times/
│
├── dag/
│
├── notebooks/
│
├── src/
│   ├── extracao.py
│   ├── transformacao.py
│   └── validacao.py
│
├── tests/
│   └── test_transformacao.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Testes e validações

O projeto utiliza Pytest para verificar o funcionamento das transformações e a integridade dos dados.

Entre as verificações implementadas estão:

- Quantidade de registros.
- Identificadores únicos.
- Ausência de valores nulos.
- Quantidade e nomes das colunas.
- Tipos de dados.

Para executar os testes:

```bash
python -m pytest
```

## Configuração do ambiente

1. Clone o repositório.
2. Crie e ative um ambiente virtual Python.
3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Crie um arquivo `.env` na raiz do projeto e configure sua chave:

```env
FUTEBOL_DATA_KEY=sua_chave_api
```

**Importante:** não compartilhe sua chave de API nem envie o arquivo `.env` para o GitHub.

## Status do projeto

- [x] Extração dos dados da API.
- [x] Armazenamento dos dados brutos (Bronze).
- [x] Transformação dos dados de partidas (Silver).
- [x] Transformação dos dados de times (Silver).
- [x] Armazenamento em Parquet.
- [x] Implementação de validações.
- [x] Criação de testes automatizados.
- [ ] Orquestração com Apache Airflow.
- [ ] Containerização com Docker.
- [ ] Construção da camada Gold.
- [ ] Integração com Google Cloud Platform.
- [ ] Desenvolvimento de análises e indicadores.

---

Projeto desenvolvido para fins de aprendizado e construção de portfólio na área de Engenharia de Dados.
