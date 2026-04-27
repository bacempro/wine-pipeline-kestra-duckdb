CREATE OR REPLACE TABLE erp_clean AS
SELECT *
FROM read_csv_auto('{{erp_clean_csv}}', header = true);

CREATE OR REPLACE TABLE liaison_clean AS
SELECT *
FROM read_csv_auto('{{liaison_clean_csv}}', header = true);

CREATE OR REPLACE TABLE web_deduplicated AS
SELECT *
FROM read_csv_auto('{{web_deduplicated_csv}}', header = true);

CREATE OR REPLACE TABLE product_master AS
SELECT
    e.product_id,
    l.id_web,
    w.sku,
    w.post_title,
    CAST(e.price AS DOUBLE) AS price,
    CAST(w.total_sales AS DOUBLE) AS total_sales,
    e.onsale_web,
    e.stock_quantity,
    e.stock_status,
    w.post_type,
    w.post_status,
    w.post_modified
FROM erp_clean e
INNER JOIN liaison_clean l
    ON e.product_id = l.product_id
INNER JOIN web_deduplicated w
    ON l.id_web = w.sku
ORDER BY e.product_id;