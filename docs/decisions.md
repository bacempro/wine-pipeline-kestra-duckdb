# Decisions

## Locked runtime
- Kestra orchestrates the workflow
- DuckDB handles SQL transformations
- SQL is inline inside Kestra tasks
- Python is inline inside Kestra tasks
- One DuckDB file per workflow run
- Workflow must be rerunnable from raw source files

## Raw files
- ERP source: `data/raw/Fichier_erp.xlsx`
- Liaison source: `data/raw/fichier_liaison.xlsx`
- Web source: `data/raw/Fichier_web.xlsx`

## Cleaning rules already agreed
- ERP: deduplicate on `product_id`
- Liaison: deduplicate on `product_id`, keep rows with null `id_web`
- Web: keep `post_type = 'product'`, keep non-null `sku`, deduplicate on `sku`, keep latest by `post_modified`

## Merge logic already agreed
- ERP -> liaison on `product_id`
- liaison -> web on `id_web = sku`

## Revenue logic
- `revenue = price * total_sales`

## Z-score logic
- `z_score = (price - mean_price) / std_price`
- premium if `z_score > 2`

## Runtime path convention
- Host project data directory must be mounted into the Kestra container.
- Canonical in-container base path for this project: `/app/project10-bottleneck/data`
- Raw inputs are read from `/app/project10-bottleneck/data/raw`
- Generated outputs are written to `/app/project10-bottleneck/data/outputs`
- Local DuckDB runtime file is written to `/app/project10-bottleneck/data/runtime/bottleneck.duckdb`

## Workflow drafting rule
- Keep SQL transformations as dedicated Kestra tasks when plugin support allows it.
- Use Python tasks for Excel ingestion, z-score classification, and Excel export.
- If DuckDB JDBC plugin is unavailable in the local Kestra install, fallback to Python tasks executing DuckDB SQL is acceptable for the local implementation.

## File staging strategy in Kestra
- Raw Excel source files are staged into the execution filesystem using Kestra namespace files.
- The nominal pipeline runs inside a `WorkingDirectory` so child tasks share the same filesystem.
- All task file paths must be relative to the working directory:
  - `Fichier_erp.xlsx`
  - `fichier_liaison.xlsx`
  - `Fichier_web.xlsx`
  - `bottleneck.duckdb`
  - exported CSV/XLSX outputs
- Do not rely on host bind-mounted paths inside `containerImage` tasks.
