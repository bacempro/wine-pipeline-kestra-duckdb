# Wine pipeline — Kestra + DuckDB (orchestrated, test-driven)

A test-driven batch data pipeline that reconciles two source systems (an ERP export and a CMS/web export, joined through a liaison table), computes revenue per product, and flags **premium** wines via z-score — orchestrated and scheduled with **Kestra**, transformed in SQL with **DuckDB**.

The selling point: a **data-quality test task runs after every transformation** and fails the run loudly if the data drifts (exact row counts, no duplicates, no nulls, join coherence, expected revenue, expected number of premium wines).

![Architecture](docs/architecture.png)

## Stack

- **Orchestration:** Kestra (DAG, monthly `Schedule` trigger `0 9 15 * *`, per-task `retry`, failure handling)
- **SQL engine:** DuckDB (dedup via `ROW_NUMBER() OVER (...)`, typed casts, joins, aggregation)
- **Language:** Python (pandas for Excel I/O, z-score classification)
- **Backend:** Docker Compose — Kestra + Postgres (metadata DB)

## How it works

1. **Ingest** ERP / web / liaison Excel sources into a per-run DuckDB file.
2. **Clean** each source in SQL (ERP dedup on `product_id`; web filtered to `post_type='product'`, deduped on `sku`, latest by `post_modified`; liaison deduped).
3. **Reconcile** ERP → liaison → web into a product master.
4. **Revenue** = `price * total_sales`, per product and total.
5. **Premium classification** via z-score on price (`z > 2`).
6. **Export** Excel + CSV outputs.

A dedicated **test task after each stage** asserts the expected outcome before the pipeline continues. Engineering decisions (cleaning/merge/revenue/z-score rules, runtime conventions, Kestra staging strategy) are documented in [`docs/decisions.md`](docs/decisions.md).

## Repository structure

```
wine-pipeline-kestra-duckdb/
├─ docker-compose.yml              # Kestra + Postgres backend (params via .env)
├─ .env.example                    # copy to .env, set POSTGRES_PASSWORD
├─ requirements.txt                # deps for the standalone scripts
├─ data/
│  └─ raw/                         # OC source Excel files (sample data)
├─ docs/
│  ├─ architecture.png             # task-flow diagram
│  └─ decisions.md                 # locked engineering decisions
└─ kestra/
   ├─ bottleneck_workflow.yaml     # the Kestra flow (DAG, schedule, tests)
   └─ scripts/
      ├─ python/                   # ingestion, classification, per-stage tests
      └─ sql/                      # DuckDB transformations
```

## How to run

Prerequisites: Docker + Docker Compose.

```bash
# 1. Configure
cp .env.example .env        # then set POSTGRES_PASSWORD

# 2. Start Kestra + Postgres
docker compose up -d

# 3. Open the Kestra UI
#    http://localhost:8080

# 4. Import and run the flow
#    In the UI, create/import the flow from kestra/bottleneck_workflow.yaml, then execute it.
#    (The schedule trigger runs it automatically on the 15th of each month at 09:00.)
```

Outputs (revenue report `.xlsx`, premium wines `.csv`) are written to the pipeline's output directory inside the run; the DuckDB runtime file is regenerated each run (both are gitignored).

## Data

The ERP / web / liaison wine datasets are **OpenClassrooms-provided test data** — public/synthetic, no PII. The small raw `.xlsx` sources are kept in `data/raw/` so the pipeline runs out of the box.
