# SQL Fundamentals

# SELECT - Reading Data
# Basic structure: SELECT columns FROM table_name;

# SELECT * means "give me all columns":
# SELECT * FROM customers;
# SELECT name, email FROM customers;

# INSERT - Creating Data
# INSERT adds new rows:
# INSERT INTO customers (name, email) VALUES ('New Person', 'new@email.com');

# UPDATE - Modifying Data
# UPDATE changes existing rows. The WHERE clause is critical:
# UPDATE customers SET email = 'updated@email.com' WHERE id = 3;
# Note: forgetting the WHERE clause updates every row, for example
#       -- THIS CHANGES EVERY CUSTOMER'S EMAIL
#       UPDATE customers SET email = 'oops@email.com'

# DELETE - Removing Data
# DELETE removes rows. Same WHERE rule applies:
# DELETE FROM customers WHERE id = 3;

# Note: SQL is not case-sensitive for keywords, but it is typical to write keywords in UPPERCASE and table/column names in lowercase:

# SELECT name, email FROM customers WHERE id = 1;