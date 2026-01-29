# End-to-End Sales Data Engineering Pipeline Project

## Overview
This project demonstrates a complete data pipeline using Python, PostgreSQL, and dbt.

## Tools Used
- Python
- Pandas
- PostgreSQL
- dbt-core
- GitHub
- VS Code

## Architecture
Raw CSV → Python Cleaning → PostgreSQL → dbt Staging → Fact → Aggregates

## Steps
1. Clean data using Python.
2. Load into PostgreSQL.
3. Transform with dbt.
4. Test data quality.
5. Publish to GitHub.

## Screenshots
![Architecture Diagram](screenshots/graph.png)

![Airflow DAG Run Screenshot](screenshots/Successful_DAG_RUN_graph.PNG)

![Stagging table Screenshot](screenshots/stagging_sales_table_result.PNG)

![Fact Table Screenshot](screenshots/fact_sales_table_query_result.PNG)

![Aggregate Table Screenshot](screenshots/Aggregate_sales_summary.PNG)


## 🏗️ Data Pipeline Architecture

The transformation logic follows a modular staging-to-analytics flow:

```mermaid
graph TD
    %% Source Data
    Raw[(raw_sales)]
    
    %% Transformations
    Staging[stg_sales]
    Fact[fct_sales]
    
    %% Final Output
    Gold((agg_sales_summary))

    %% Flow
    Raw -->|Column Casting| Staging
    Staging -->|Business Logic| Fact
    Fact -->|Aggregation| Gold

    %% Styling
    style Raw fill:#e1f5fe,stroke:#01579b
    style Staging fill:#fff3e0,stroke:#e65100
    style Fact fill:#f3e5f5,stroke:#4a148c
    style Gold fill:#e8f5e9,stroke:#1b5e20,stroke-width:4px