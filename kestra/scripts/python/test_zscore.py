import pandas as pd

INPUT_FILE = "classified_wines.csv"

EXPECTED_PREMIUM_COUNT = 30
TOLERANCE = 0.000001

df = pd.read_csv(INPUT_FILE)

recalculated_std = df["price"].std(ddof=0)

if recalculated_std == 0 or pd.isna(recalculated_std):
    expected_z = pd.Series([0.0] * len(df))
else:
    expected_z = (df["price"] - df["price"].mean()) / recalculated_std

premium = df[df["is_premium"] == True]
ordinary = df[df["is_premium"] == False]
overlap = set(premium["product_id"]).intersection(set(ordinary["product_id"]))

checks = {
    "bad_zscore_rows": int(((df["z_score"] - expected_z).abs() > TOLERANCE).sum()),
    "bad_premium_rule_rows": int((df["is_premium"] != (df["z_score"] > 2)).sum()),
    "premium_count": len(premium),
    "overlap_count": len(overlap),
    "partition_count": len(premium) + len(ordinary),
    "classified_count": len(df),
}

assert checks["bad_zscore_rows"] == 0, f"z-score formula coherence failed: {checks}"
assert checks["bad_premium_rule_rows"] == 0, f"premium rule failed: {checks}"
assert checks["premium_count"] == EXPECTED_PREMIUM_COUNT, f"premium count checkpoint failed: {checks}"
assert checks["overlap_count"] == 0, f"premium/ordinary overlap failed: {checks}"
assert checks["partition_count"] == checks["classified_count"], f"partition coverage failed: {checks}"

print("test_zscore passed", checks)