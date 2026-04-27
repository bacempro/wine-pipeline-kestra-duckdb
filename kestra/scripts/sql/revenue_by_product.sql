CREATE OR REPLACE TABLE product_master AS
SELECT *
FROM read_csv_auto('{{input_csv}}', header = true);

CREATE OR REPLACE TABLE revenue_base AS
SELECT
    product_id,
    id_web,
    sku,
    post_title,
    CAST(price AS DOUBLE) AS price,
    CAST(total_sales AS DOUBLE) AS total_sales
FROM (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY sku
            ORDER BY product_id
        ) AS rn
    FROM product_master
)
WHERE rn = 1;

CREATE OR REPLACE TABLE revenue_by_product AS
SELECT
    product_id,
    id_web,
    sku,
    post_title,
    price,
    total_sales,
    price * total_sales AS revenue
FROM revenue_base
ORDER BY revenue DESC, product_id;

CREATE OR REPLACE TABLE revenue_total AS
SELECT
    SUM(revenue) AS total_revenue
FROM revenue_by_product;