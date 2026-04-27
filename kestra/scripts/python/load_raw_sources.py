import os
import pandas as pd

required_files = [
    "Fichier_erp.xlsx",
    "fichier_liaison.xlsx",
    "Fichier_web.xlsx",
]
missing = [path for path in required_files if not os.path.exists(path)]
if missing:
    raise FileNotFoundError(f"Missing source file(s): {missing}")

erp = pd.read_excel("Fichier_erp.xlsx")
liaison = pd.read_excel("fichier_liaison.xlsx")
web = pd.read_excel("Fichier_web.xlsx")

erp.to_csv("erp_raw.csv", index=False)
liaison.to_csv("liaison_raw.csv", index=False)
web.to_csv("web_raw.csv", index=False)

print(f"erp_raw rows: {len(erp)}")
print(f"liaison_raw rows: {len(liaison)}")
print(f"web_raw rows: {len(web)}")