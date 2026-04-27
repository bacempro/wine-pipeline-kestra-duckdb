import pandas as pd

EXPECTED_MERGED_ROWS = 714

df = pd.read_csv("product_master.csv")

checks = {
    "merged_row_count": len(df),
    "duplicate_product_id": int(df["product_id"].duplicated().sum()),
    "missing_required_keys": int(
        df[["product_id", "id_web", "sku"]].isna().any(axis=1).sum()
    ),
    "missing_business_columns": int(
        df[["price", "total_sales", "post_title"]].isna().any(axis=1).sum()
    ),
}

assert checks["merged_row_count"] == EXPECTED_MERGED_ROWS, (
    f"product_master row count failed: {checks}"
)

assert checks["duplicate_product_id"] == 0, (
    f"product_master product_id uniqueness failed: {checks}"
)

assert checks["missing_required_keys"] == 0, (
    f"product_master required key null test failed: {checks}"
)

assert checks["missing_business_columns"] == 0, (
    f"product_master required business column null test failed: {checks}"
)

print("test_join passed", checks)