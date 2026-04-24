# Data Lake & ETL Pipeline · Engenharia de Dados

Pipeline de dados end-to-end com ingestão em MySQL, transformação em Python e análise no Power BI.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?style=flat&logo=mysql&logoColor=white)](https://mysql.com)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?style=flat&logo=pandas&logoColor=white)](https://pandas.pydata.org)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=flat&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com)
[![ETL Pipeline](https://img.shields.io/badge/ETL-Pipeline-6A1B9A?style=flat)]()
[![Data Lake](https://img.shields.io/badge/Data%20Lake-Architecture-1565C0?style=flat)]()
[![Tests](https://img.shields.io/badge/Tests-pytest-brightgreen?style=flat&logo=pytest)](https://pytest.org)

---

### O que é

Pipeline de engenharia de dados que simula um fluxo real de dados, desde a ingestão até a visualização analítica.

O sistema realiza:

- Extração de dados de banco relacional (MySQL)
- Transformação e enriquecimento com Python (Pandas)
- Organização em camadas de Data Lake (raw → processed)
- Exportação para consumo analítico (CSV)
- Visualização em dashboard no Power BI

**Diferencial:** não é apenas um script ETL — é uma arquitetura estruturada com separação de camadas, modelagem para BI e preparação de dados para análise real.


---

## Demo

| Etapa | O sistema faz |
|---|---|
| Extração | Executa query SQL no MySQL e gera dataset bruto |
| Transformação | Limpa, tipa e cria métricas como lucro estimado |
| Modelagem | Estrutura dimensões (tempo, categoria, país) |
| Output | Gera CSV pronto para BI |
| Visualização | Dashboard interativo com análise temporal e geográfica |


---

## Arquitetura

```
MySQL (Fonte de Dados)
│
▼
[Extract - Python]
│
▼
Raw Layer (CSV bruto)
│
▼
[Transform - Pandas]
│
▼
Processed Layer
│
▼
[Load]
│
▼
CSV final (dados tratados)
│
▼
Power BI Dashboard
```

---

## Pipeline ETL

### 🔹 Extract
- Conexão com MySQL via SQLAlchemy
- Execução de queries estruturadas
- Exportação para camada raw

### 🔹 Transform
- Limpeza de dados (`dropna`)
- Conversão de tipos (`to_numeric`, `datetime`)
- Feature engineering:
  - cálculo de lucro estimado
  - criação de hierarquia temporal (ano, mês)
  - tradução de meses para português
- Agregações com `groupby`

### 🔹 Load
- Exportação para CSV final
- Dados preparados para consumo no Power BI

---

## Modelagem de Dados

Modelo orientado a análise:

### Dimensões
- Tempo (ano, mês)
- Categoria
- País

### Métricas
- Lucro estimado
- Quantidade

---

## Dashboard

O dashboard no Power BI inclui:

- Análise temporal (drill-down por ano/mês)
- Análise geográfica por país
- Comparação por categoria
- KPIs principais (lucro total, volume)
- Filtros interativos

---

## Boas Práticas

- Separação em camadas (Data Lake)
- Pipeline modular (extract / transform / load)
- Padronização de dados
- Tratamento de valores financeiros
- Preparação para BI (dados agregados)
- Hierarquia temporal estruturada

---

## Stack & Decisões Técnicas

| Escolha | Alternativa | Motivo |
|---|---|---|
| Pandas | PySpark | Mais leve e suficiente para o volume |
| MySQL | PostgreSQL | Simples de configurar localmente |
| CSV | Parquet | Compatibilidade direta com Power BI |
| Pipeline manual | Airflow | Evitar complexidade em ambiente Windows |
| SQLAlchemy | Conexão direta | Abstração e padronização |

---

## Início Rápido

```bash
git clone https://github.com/Jonatas-Soares-Chaves/data-lake-etl-pipeline
cd data-lake-etl-pipeline

python -m etl.run_pipeline


