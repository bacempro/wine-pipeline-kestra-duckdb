import pandas as pd

EXPECTED_ROWS = 825

liaison_clean = pd.read_csv("liaison_clean.csv")

checks = {
    "row_count": len(liaison_clean),
    "duplicate_product_id": liaison_clean["product_id"].duplicated().sum(),
    "missing_product_id": liaison_clean["product_id"].isna().sum(),
}

assert checks["row_count"] == EXPECTED_ROWS, f"liaison_clean row count failed: {checks}"
assert checks["duplicate_product_id"] == 0, f"liaison_clean duplicate product_id failed: {checks}"
assert checks["missing_product_id"] == 0, f"liaison_clean missing product_id failed: {checks}"

print("test_liaison_clean passed", checks)