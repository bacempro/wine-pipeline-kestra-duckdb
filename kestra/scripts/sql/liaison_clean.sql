CREATE OR REPLACE TABLE liaison_raw AS
SELECT *
FROM read_csv_auto('{{input_csv}}', header = true);

CREATE OR REPLACE TABLE liaison_clean AS
SELECT
    product_id,
    id_web
FROM (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY product_id
            ORDER BY product_id
        ) AS rn
    FROM liaison_raw
    WHERE product_id IS NOT NULL
)
WHERE rn = 1
ORDER BY product_id;