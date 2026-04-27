import pandas as pd

EXPECTED_TOTAL_REVENUE = 70568.60
TOLERANCE = 0.01
FORMULA_TOLERANCE = 0.000001

revenue_by_product = pd.read_csv("revenue_by_product.csv")
revenue_total = pd.read_csv("revenue_total.csv")

required_product_columns = {
    "product_id",
    "id_web",
    "sku",
    "post_title",
    "price",
    "total_sales",
    "revenue",
}

missing_columns = required_product_columns - set(revenue_by_product.columns)
if missing_columns:
    raise AssertionError(f"revenue_by_product missing columns: {sorted(missing_columns)}")

if "total_revenue" not in revenue_total.columns:
    raise AssertionError("revenue_total missing column: total_revenue")

bad_formula_rows = int(
    (
        (
            revenue_by_product["revenue"]
            - (revenue_by_product["price"] * revenue_by_product["total_sales"])
        ).abs()
        > FORMULA_TOLERANCE
    ).sum()
)

sum_per_product = float(revenue_by_product["revenue"].sum())
stored_total = float(revenue_total["total_revenue"].iloc[0])

checks = {
    "row_count": len(revenue_by_product),
    "bad_formula_rows": bad_formula_rows,
    "sum_per_product": sum_per_product,
    "stored_total": stored_total,
    "sum_vs_stored_delta": abs(sum_per_product - stored_total),
    "expected_total_delta": abs(stored_total - EXPECTED_TOTAL_REVENUE),
}

assert checks["row_count"] > 0, f"revenue_by_product is empty: {checks}"
assert checks["bad_formula_rows"] == 0, f"revenue formula coherence failed: {checks}"
assert checks["sum_vs_stored_delta"] <= TOLERANCE, f"total revenue sum coherence failed: {checks}"
assert checks["expected_total_delta"] <= TOLERANCE, f"total revenue expected-value checkpoint failed: {checks}"

print("test_revenue passed", checks)