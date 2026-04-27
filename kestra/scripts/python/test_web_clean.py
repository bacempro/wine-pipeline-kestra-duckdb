import pandas as pd

EXPECTED_CLEAN_ROWS = 1428
EXPECTED_DEDUP_ROWS = 714

web_clean = pd.read_csv("web_clean.csv")
web_deduplicated = pd.read_csv("web_deduplicated.csv")

checks = {
    "clean_row_count": len(web_clean),
    "deduplicated_row_count": len(web_deduplicated),
    "clean_missing_sku": web_clean["sku"].isna().sum(),
    "deduplicated_missing_sku": web_deduplicated["sku"].isna().sum(),
    "deduplicated_duplicate_sku": web_deduplicated["sku"].duplicated().sum(),
    "deduplicated_non_product_rows": (web_deduplicated["post_type"] != "product").sum(),
}

assert checks["clean_row_count"] == EXPECTED_CLEAN_ROWS, f"web_clean row count failed: {checks}"
assert checks["deduplicated_row_count"] == EXPECTED_DEDUP_ROWS, f"web_deduplicated row count failed: {checks}"
assert checks["clean_missing_sku"] == 0, f"web_clean missing sku failed: {checks}"
assert checks["deduplicated_missing_sku"] == 0, f"web_deduplicated missing sku failed: {checks}"
assert checks["deduplicated_duplicate_sku"] == 0, f"web_deduplicated duplicate sku failed: {checks}"
assert checks["deduplicated_non_product_rows"] == 0, f"web_deduplicated post_type failed: {checks}"

print("test_web_clean passed", checks)