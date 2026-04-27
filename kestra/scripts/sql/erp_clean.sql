CREATE OR REPLACE TABLE erp_clean AS
WITH base AS (
    SELECT
        product_id,
        onsale_web,
        price,
        stock_quantity,
        stock_status
    FROM read_csv_auto('{{input_csv}}', header=true)
),
filtered AS (
    SELECT *
    FROM base
    WHERE product_id IS NOT NULL
      AND price IS NOT NULL
),
deduped AS (
    SELECT *
    FROM (
        SELECT
            *,
            ROW_NUMBER() OVER (
                PARTITION BY product_id
                ORDER BY product_id
            ) AS rn
        FROM filtered
    )
    WHERE rn = 1
)
SELECT
    product_id,
    onsale_web,
    price,
    stock_quantity,
    stock_status
FROM deduped;