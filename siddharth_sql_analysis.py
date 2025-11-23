import sqlite3
import pandas as pd

print("Loading final processed Excel file...")
df = pd.read_excel("final_processed_data.xlsx")

# Convert DATE to Year column
df["YEAR"] = pd.to_datetime(df["DATE"], errors='coerce').dt.year

print("Connecting to SQLite database...")
conn = sqlite3.connect("trade_data.db")
cursor = conn.cursor()

print("Saving dataframe into SQL table...")
df.to_sql("trade_data", conn, if_exists="replace", index=False)

print("Running SQL queries...\n")

# ------------------ YoY Growth ------------------
print("📌 Year-over-Year Growth for Total Value")
query_yoy = """
SELECT 
    YEAR,
    SUM([TOTAL VALUE_INR]) AS total_value,
    LAG(SUM([TOTAL VALUE_INR])) OVER (ORDER BY YEAR) AS prev_year,
    ROUND(
        ( (SUM([TOTAL VALUE_INR]) - LAG(SUM([TOTAL VALUE_INR])) OVER (ORDER BY YEAR)) 
        / LAG(SUM([TOTAL VALUE_INR])) OVER (ORDER BY YEAR) ) * 100, 2
    ) AS YoY_growth_percent
FROM trade_data
GROUP BY YEAR;
"""

df_yoy = pd.read_sql_query(query_yoy, conn)
print(df_yoy)

# ------------------ Pareto Analysis ------------------
print("\n📌 Top 25 HSN Codes by Total Value")
query_pareto = """
SELECT 
    [HS CODE],
    SUM([TOTAL VALUE_INR]) AS total_value
FROM trade_data
GROUP BY [HS CODE]
ORDER BY total_value DESC
LIMIT 25;
"""
df_pareto = pd.read_sql_query(query_pareto, conn)
print(df_pareto)

# ------------------ Supplier Activity ------------------
print("\n📌 Active suppliers in 2025")
query_supplier = """
SELECT DISTINCT [IEC] 
FROM trade_data
WHERE YEAR = 2025;
"""

df_supplier = pd.read_sql_query(query_supplier, conn)
print(df_supplier)

conn.close()
print("\n✅ SQL Analysis Completed! Output printed above.")
