# 🎓 ETL de Universidades

Pipeline ETL (Extract, Transform, Load) em Python que coleta dados de universidades através da API [Hipolabs Universities](http://universities.hipolabs.com) e armazena em um banco de dados SQLite.

## 📋 Visão Geral

O projeto segue a arquitetura ETL com três etapas principais:

1. **Extract** — Consome a API pública de universidades, filtrando por país.
2. **Transform** — Os dados JSON são convertidos em listas de dicionários Python.
3. **Load** — Os dados são persistidos em tabelas SQLite.

## 🗂️ Estrutura do Projeto

```
BigDate/
├── src/
│   ├── __init__.py      # Exporta as classes Extract e Load
│   ├── extracty.py      # Classe de extração (API)
│   ├── load.py           # Classe de carga (SQLite)
│   └── main.py           # Script principal do pipeline
├── .venv/                # Ambiente virtual Python
└── README.md
```


## 🌐 API Utilizada

- **URL Base:** `http://universities.hipolabs.com/search?country={country}`
- **Documentação:** [github.com/Hipo/university-domains-list](https://github.com/Hipo/university-domains-list)

A API retorna uma lista de universidades com os seguintes campos:
- `name` — Nome da universidade
- `country` — País
- `state-province` — Estado/Província
- `web_pages` — Páginas web
- `domains` — Domínios

## 🗄️ Esquema do Banco de Dados

Cada tabela criada possui a seguinte estrutura:

| Coluna | Tipo | Descrição |
|---|---|---|
| `id` | INTEGER (PK) | Identificador auto-incrementável |
| `name` | TEXT | Nome da universidade |
| `country` | TEXT | País |
| `state_province` | TEXT | Estado ou província |
| `web_pages` | TEXT | URLs separadas por vírgula |
| `domains` | TEXT | Domínios separados por vírgula |

## 📄 Discente

- Vinicius Lima
