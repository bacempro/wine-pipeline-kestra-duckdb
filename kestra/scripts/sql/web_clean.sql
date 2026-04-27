CREATE OR REPLACE TABLE web_raw AS
SELECT *
FROM read_csv_auto('{{input_csv}}', header = true);

CREATE OR REPLACE TABLE web_clean AS
SELECT *
FROM web_raw
WHERE sku IS NOT NULL
ORDER BY CAST(sku AS VARCHAR), CAST(post_modified AS TIMESTAMP);

CREATE OR REPLACE TABLE web_deduplicated AS
SELECT
    sku,
    post_title,
    COALESCE(CAST(total_sales AS DOUBLE), 0.0) AS total_sales,
    post_name,
    post_status,
    post_type,
    CAST(post_modified AS TIMESTAMP) AS post_modified
FROM (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY CAST(sku AS VARCHAR)
            ORDER BY CAST(post_modified AS TIMESTAMP) DESC
        ) AS rn
    FROM web_raw
    WHERE sku IS NOT NULL
      AND post_type = 'product'
)
WHERE rn = 1
ORDER BY CAST(sku AS VARCHAR);