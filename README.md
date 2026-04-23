# Project 10 - BottleNeck

## Purpose
Automate the BottleNeck data pipeline with Kestra:
- clean ERP, liaison, and web data
- reconcile datasets
- compute revenue by product and total revenue
- classify premium vs ordinary wines using z-score
- export Excel and CSV outputs
- schedule monthly execution
- include failure handling and later test tasks

## Runtime choices
- Orchestrator: Kestra
- SQL engine: DuckDB
- SQL location: inline in Kestra tasks
- Python location: inline in Kestra tasks
- Intermediate storage: one local DuckDB file per workflow run

## Main folders
- `data/raw/`: source Excel files
- `data/outputs/`: final exports
- `data/runtime/`: local debug/runtime artifacts
- `docs/architecture/`: diagrams
- `docs/screenshots/`: Kestra/Docker screenshots
- `docs/progress/`: progress memory files
- `kestra/`: workflow YAML