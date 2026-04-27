import argparse
from pathlib import Path
import duckdb

parser = argparse.ArgumentParser()
parser.add_argument("--db", required=True)
parser.add_argument("--sql-file", required=True)
parser.add_argument("--params", nargs="*", default=[])
args = parser.parse_args()

sql = Path(args.sql_file).read_text(encoding="utf-8")

for item in args.params:
    key, value = item.split("=", 1)
    sql = sql.replace("{{" + key + "}}", value)

con = duckdb.connect(args.db)
try:
    con.execute(sql)
finally:
    con.close()