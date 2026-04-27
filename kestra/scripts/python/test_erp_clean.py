import pandas as pd

df = pd.read_csv("erp_clean.csv")

errors = []

duplicate_count = df.duplicated(subset=["product_id"]).sum()
if duplicate_count > 0:
    errors.append(f"duplicate product_id count: {duplicate_count}")

null_product_id = df["product_id"].isna().sum()
if null_product_id > 0:
    errors.append(f"null product_id count: {null_product_id}")

null_price = df["price"].isna().sum()
if null_price > 0:
    errors.append(f"null price count: {null_price}")

row_count = len(df)
if row_count != 825:
    errors.append(f"row count expected 825, got {row_count}")

if errors:
    print("test_erp_clean failed")
    for err in errors:
        print(err)
    raise Exception("test_erp_clean failed")

print("test_erp_clean passed")