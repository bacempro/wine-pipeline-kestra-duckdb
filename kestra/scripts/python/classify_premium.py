import pandas as pd

INPUT_FILE = "product_master.csv"
OUTPUT_FILE = "classified_wines.csv"

df = pd.read_csv(INPUT_FILE)

mean_price = df["price"].mean()
std_price = df["price"].std(ddof=0)

if std_price == 0 or pd.isna(std_price):
    df["z_score"] = 0.0
else:
    df["z_score"] = (df["price"] - mean_price) / std_price

df["is_premium"] = df["z_score"] > 2

df.to_csv(OUTPUT_FILE, index=False)

print(f"classified rows: {len(df)}")
print(f"premium rows: {int(df['is_premium'].sum())}")