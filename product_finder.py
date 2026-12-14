import sqlite3

connection = sqlite3.connect(":memory:")
connection.row_factory = sqlite3.Row

connection.executescript("""
    CREATE TABLE products (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        price REAL NOT NULL,
        stock INTEGER NOT NULL DEFAULT 0,
        on_sale INTEGER NOT NULL DEFAULT 0 -- 1 = on sale, 0 = regular price
        );

    INSERT INTO products VALUES
        (1,  'Wireless Headphones',    'Electronics', 79.99,  45,  1),
        (2,  'Mechanical Keyboard',    'Electronics', 129.99, 12,  0),
        (3,  'USB-C Hub',              'Electronics', 39.99,  0,   1),
        (4,  'Running Shoes',          'Apparel',     89.99,  30,  0),
        (5,  'Yoga Mat',               'Sports',      34.99,  75,  1),
        (6,  'Stainless Water Bottle', 'Sports',      24.99,  100, 0),
        (7,  'Leather Wallet',         'Accessories', 49.99,  20,  0),
        (8,  'Sunglasses',             'Accessories', 69.99,  0,   1),
        (9,  'Python Programming Book','Books',       44.99,  8,   0),
        (10, 'SQL for Beginners',      'Books',       29.99,  15,  1),
        (11, 'Standing Desk',          'Furniture',   299.99, 5,   0),
        (12, 'Ergonomic Chair',        'Furniture',   449.99, 3,   1),
        (13, 'Bluetooth Speaker',      'Electronics', 59.99,  22,  0),
        (14, 'Smartwatch',             'Electronics', 199.99, 0,   0),
        (15, 'Notebook Set',           'Stationery',  12.99,  200, 1);
""")
connection.commit()

# 1. Products that are out of stock (stock = 0)
print("1. Out of stock products:\n")

query_stock = connection.execute("""
    SELECT name, stock, category
    FROM products 
    WHERE stock = 0
""")

connection.commit()

for row in query_stock:
    print(f"   {row['name']} ({row['category']})")

# 2. Electronics under $100, ordered by price ascending
print("\n2. Electronics under $100 (cheapest first):\n")

query_under_100 = connection.execute("""
    SELECT name, category, price
    FROM products
    WHERE price < 100 AND category = 'Electronics'
    ORDER BY price ASC
""")

connection.commit()

for row in query_under_100:
    print(f"    {row['name']}: ${row['price']:.2f}")

# 3. The 3 most expensive products overall
print("\n3. Top 3 most expensive products:\n")

query_top_three_expensive = connection.execute("""
    SELECT name, price
    FROM products
    ORDER BY price DESC
    LIMIT 3
""")

connection.commit()

for row in query_top_three_expensive:
    print(f"    {row['name']}: ${row['price']}")

# 4. Products currently on sale (on_sale = 1) with stock > 0
print("\n4. On-sale products that are in stock:\n")

query_on_sale_and_stock = connection.execute("""
    SELECT name, price, on_sale, stock
    FROM products
    WHERE on_sale = 1 AND stock > 0
""")

connection.commit()

for row in query_on_sale_and_stock:
    print(f"    {row['name']}: ${row['price']:.2f} ({row['stock']})")

# 5. Products whose name contains the word "book" (case-insensitive)
print("\n5. Products matching 'book':\n")

query_book = connection.execute("""
    SELECT name
    FROM products
    WHERE name LIKE '%book%'
""")

for row in query_book:
    print(f"    {row['name']}")