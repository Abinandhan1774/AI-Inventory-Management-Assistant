
import sqlite3

DATABASE_NAME = "inventory.db"


# Connect to database
def connect_db():

    return sqlite3.connect(DATABASE_NAME)


# Create products and transaction history tables
def create_table():

    connection = connect_db()
    cursor = connection.cursor()

    # Products table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            minimum_stock INTEGER NOT NULL
        )
    """)

    # Stock transaction history table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock_transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT NOT NULL,
            transaction_type TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# Add product to database
def add_product_db(name, quantity, price, minimum_stock):

    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO products (name, quantity, price, minimum_stock)
            VALUES (?, ?, ?, ?)
        """, (name, quantity, price, minimum_stock))

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


# Get all products
def get_all_products():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, name, quantity, price, minimum_stock
        FROM products
        ORDER BY id
    """)

    products = cursor.fetchall()

    connection.close()

    return products


# Update product quantity
def update_product_stock(name, new_quantity):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE products
        SET quantity = ?
        WHERE name = ?
    """, (new_quantity, name))

    connection.commit()

    updated = cursor.rowcount > 0

    connection.close()

    return updated


# Save stock transaction history
def add_stock_transaction(product_name, transaction_type, quantity):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO stock_transactions
        (product_name, transaction_type, quantity)
        VALUES (?, ?, ?)
    """, (product_name, transaction_type, quantity))

    connection.commit()
    connection.close()


# Get all stock transactions
def get_stock_transactions():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT product_name, transaction_type, quantity, transaction_date
        FROM stock_transactions
        ORDER BY id DESC
    """)

    transactions = cursor.fetchall()

    connection.close()

    return transactions


# Run database setup
if __name__ == "__main__":

    create_table()

    print("Inventory database is ready!")
