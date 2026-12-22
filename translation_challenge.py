"""
Exercise: The Translation Challenge
Module 3 | Lesson 9 | ~25 min

Objective:
  Solve four analytical questions using BOTH raw SQL (via sqlite3) AND
  pandas. Side-by-side comparison builds intuition for when to reach for
  each tool — and for the pd.read_sql() bridge between them.
"""

import sqlite3
import pandas as pd

# ── Shared dataset (provided — do not modify) ─────────────────────────────────
sales_data = [
    ("Widget A", "Electronics", 29.99, 150, "2025-Q1"),
    ("Widget B", "Electronics", 49.99,  89, "2025-Q1"),
    ("Gadget X", "Accessories", 15.99, 300, "2025-Q1"),
    ("Widget A", "Electronics", 29.99, 200, "2025-Q2"),
    ("Gadget Y", "Accessories", 22.99, 175, "2025-Q2"),
    ("Widget C", "Electronics", 79.99,  50, "2025-Q2"),
    ("Gadget X", "Accessories", 15.99, 280, "2025-Q2"),
    ("Widget B", "Electronics", 49.99, 120, "2025-Q3"),
]
# columns: product, category, unit_price, quantity, quarter

# ── SQLite setup ──────────────────────────────────────────────────────────────
conn = sqlite3.connect(":memory:")
conn.execute("""
    CREATE TABLE sales (
        product    TEXT,
        category   TEXT,
        unit_price REAL,
        quantity   INTEGER,
        quarter    TEXT
    )
""")
conn.executemany("INSERT INTO sales VALUES (?, ?, ?, ?, ?)", sales_data)
conn.commit()

# ── pandas setup ──────────────────────────────────────────────────────────────

df = pd.DataFrame(sales_data, columns=["product", "category", "unit_price", "quantity", "quarter"])
# TODO: add a computed "revenue" column (unit_price * quantity) — you'll need it below
# df["revenue"] = ...

df["revenue"] = df["unit_price"] * df["quantity"]

print("=" * 60)

# ── Question 1: Total revenue per product ─────────────────────────────────────

# SQL: SUM(unit_price * quantity), GROUP BY product
# Pandas: use the computed revenue column, then groupby + sum
print("Q1: Total revenue per product\n")

# TODO: write a SQL query that groups by product and sums (unit_price * quantity),
#       ordered by total revenue descending
# sql_q1 = "SELECT ..."
# print("  SQL result:")
# for row in conn.execute(sql_q1):
#     print(f"    {row[0]:<12} ${row[1]:>8,.2f}")

sql_q1 = conn.execute("""
    SELECT product, SUM(unit_price * quantity) as revenue
    FROM sales
    GROUP BY product
    ORDER BY revenue DESC
""")

print(" SQL result:")

for row in sql_q1:
    print(f"    {row[0]:<12} ${row[1]:>8,.2f}")

# TODO: use df.groupby("product") on the revenue column, sum, sort descending
# pandas_q1 = df.groupby(...)...
# print("\n  Pandas result:")
# for product, rev in pandas_q1.items():
#     print(f"    {product:<12} ${rev:>8,.2f}")

print("\n   Pandas result:")

pandas_q1 = df.groupby("product")["revenue"].sum().sort_values(ascending=False)

for product, rev in pandas_q1.items():
    print(f"    {product:<12} ${rev:>8,.2f}")

# ── Question 2: Quarter with highest total quantity ───────────────────────────
# SQL: SUM + GROUP BY + ORDER BY DESC + LIMIT 1
# Pandas: groupby + sum + idxmax()
print("\nQ2: Quarter with highest total quantity\n")

# TODO: GROUP BY quarter, SUM(quantity), ORDER BY DESC, LIMIT 1
# sql_q2 = "SELECT ..."
# row = conn.execute(sql_q2).fetchone()
# print(f"  SQL result:    {row[0]} with {row[1]} units")

sql_q2 = conn.execute("""
    SELECT quarter, SUM(quantity) as sum_quantity
    FROM sales
    ORDER BY sum_quantity DESC
    LIMIT 1
""")

row = sql_q2.fetchone()

print(f"    SQL result: {row[0]} with {row[1]} units")

# TODO: groupby quarter, sum quantity, find the max with idxmax()
# pandas_q2 = df.groupby(...)...
# best_quarter = pandas_q2.idxmax()
# print(f"  Pandas result: {best_quarter} with {pandas_q2[best_quarter]} units")

pandas_q2 = df.groupby("quarter")["quantity"].sum()
best_quarter = pandas_q2.idxmax()

print(f"    Pandas result: {best_quarter} with {pandas_q2[best_quarter]} units")

# ── Question 3: Average unit price per category ───────────────────────────────
# SQL: AVG + GROUP BY
# Pandas: groupby + mean
print("\nQ3: Average unit price per category\n")

# TODO: GROUP BY category, AVG(unit_price), ORDER BY DESC
# sql_q3 = "SELECT ..."
# print("  SQL result:")
# for row in conn.execute(sql_q3):
#     print(f"    {row[0]:<15} ${row[1]:.2f}")

sql_q3 = """
    SELECT category, AVG(unit_price) AS average_price
    FROM sales
    GROUP BY category
    ORDER BY average_price DESC
"""

print(" SQL result:")

for row in conn.execute(sql_q3):
    print(f"    {row[0]:<15} ${row[1]:.2f}")

# TODO: groupby category, mean unit_price, sort descending
# pandas_q3 = df.groupby(...)...
# print("\n  Pandas result:")
# for cat, price in pandas_q3.items():
#     print(f"    {cat:<15} ${price:.2f}")

pandas_q3 = df.groupby("category")["unit_price"].mean().sort_values(ascending=False)

print("\n Pandas result:")

for cat, price in pandas_q3.items():
    print(f"    {cat:<15} ${price:.2f}")

# ── Question 4: Products with total quantity > 200 across all quarters ────────
# SQL: HAVING clause filters AFTER grouping
# Pandas: groupby + sum, then boolean filter
print("\nQ4: Products with total quantity > 200 across all quarters\n")

# TODO: GROUP BY product, SUM(quantity), HAVING total_qty > 200
# sql_q4 = "SELECT ..."
# print("  SQL result:")
# for row in conn.execute(sql_q4):
#     print(f"    {row[0]:<12} {row[1]} units")

sql_q4 = conn.execute("""
    SELECT product, SUM(quantity) as total_qty
    FROM sales
    GROUP BY product
    HAVING total_qty > 200
""")

print(" SQL result:")

for row in sql_q4:
    print(f"    {row[0]:.<12} {row[1]} units")

# TODO: groupby product, sum quantity, filter where > 200
# pandas_q4 = df.groupby(...)...
# filtered = pandas_q4[pandas_q4 > 200]
# print("\n  Pandas result:")
# for product, qty in filtered.items():
#     print(f"    {product:<12} {qty} units")

pandas_q4 = df.groupby("product")["quantity"].sum()
filtered = pandas_q4[pandas_q4 > 200]

print("\n   Pandas result:")

for product, qty in filtered.items():
    print(f"    {product:<12} {qty} units")

# ── Bonus: pd.read_sql() — run a SQL query and get a DataFrame directly ───────
# This is the bridge between the two worlds: write SQL, get pandas output.
print("\nBONUS: pd.read_sql() — SQL query -> pandas DataFrame directly\n")

# TODO: use pd.read_sql() to run a query (e.g. revenue per product/quarter) and
#       get the result back as a DataFrame
# bonus_df = pd.read_sql("SELECT ...", conn)
# print(bonus_df.to_string(index=False))

query = """
    SELECT product, SUM(quantity) as sum_qty
    FROM sales
    GROUP BY product
"""

bonus_df = pd.read_sql(query, conn)

print(bonus_df.to_string(index=False))

conn.close()

# Expected output (sample):
# Q1: Total revenue per product
#   SQL result:
#     Widget A     $10,496.50
#     Widget B     $10,447.91
#     Gadget X     $9,274.20
#     Gadget Y     $4,023.25
#     Widget C     $3,999.50
#
# Q2: Quarter with highest total quantity
#   SQL result:    2025-Q2 with 705 units
#
# Q3: Average unit price per category
#   SQL result:
#     Electronics    $47.99
#     Accessories    $18.32
#
# Q4: Products with total quantity > 200 across all quarters
#   SQL result:
#     Gadget X     580 units
#     Widget A     350 units
#     Widget B     209 units