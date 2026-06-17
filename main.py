import pandas as pd
import sqlite3

# Extract
df = pd.read_csv("data/sales.csv")

# Transform
df["total_sales"] = df["quantity"] * df["price"]

# Load to SQLite
conn = sqlite3.connect("database/sales.db")

df.to_sql(
    "sales",
    conn,
    if_exists="replace",
    index=False
)

# SQL Analysis
query = """
SELECT
    product,
    SUM(total_sales) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC
"""

report_df = pd.read_sql_query(query, conn)

# Save report
report_df.to_csv(
    "data/sales_report.csv",
    index=False
)

print("\nBatch Pipeline Complete!\n")
print(report_df)

conn.close()
