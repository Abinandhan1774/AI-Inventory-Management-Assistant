
# AI INVENTORY MANAGEMENT ASSISTANT
# Professional Inventory Management System

import database


# Initial products
INITIAL_PRODUCTS = [
    ("Cement", 100, 450, 20),
    ("Steel", 50, 800, 15),
    ("Bricks", 200, 10, 50),
    ("Paint", 10, 350, 20)
]


# Load inventory from database
def load_inventory():

    records = database.get_all_products()

    return [
        {
            "id": row[0],
            "name": row[1],
            "quantity": row[2],
            "price": row[3],
            "minimum_stock": row[4]
        }
        for row in records
    ]


# Initialize application
def initialize_application():

    database.create_table()

    if not database.get_all_products():

        for product in INITIAL_PRODUCTS:
            database.add_product_db(*product)

    return load_inventory()


# Find product
def find_product(name):

    for product in load_inventory():

        if product["name"].lower() == name.lower():
            return product

    return None


# 1. Display Inventory
def display_inventory():

    inventory = load_inventory()

    print("\n========== WAREHOUSE INVENTORY ==========")

    if not inventory:
        print("No products available!")
        return

    total_value = 0

    for product in inventory:

        value = product["quantity"] * product["price"]
        total_value += value

        print("\nProduct:", product["name"])
        print("Quantity:", product["quantity"])
        print("Price:", product["price"])
        print("Minimum Stock:", product["minimum_stock"])
        print("Stock Value:", round(value, 2))
        print("----------------------------------------")

    print("Total Inventory Value:", round(total_value, 2))


# 2. Add New Product
def add_product():

    print("\n========== ADD NEW PRODUCT ==========")

    name = input("Enter Product Name: ").strip()

    if not name:
        print("Product name cannot be empty!")
        return

    if find_product(name):
        print("Product already exists!")
        return

    try:
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))
        minimum_stock = int(input("Enter Minimum Stock: "))

        if quantity < 0 or price < 0 or minimum_stock < 0:
            print("Values cannot be negative!")
            return

    except ValueError:
        print("Please enter valid numbers!")
        return

    saved = database.add_product_db(
        name, quantity, price, minimum_stock
    )

    if saved:

        if quantity > 0:
            database.add_stock_transaction(
                name, "Initial Stock", quantity
            )

        print("Product Added Successfully!")

    else:
        print("Unable to add product!")


# 3. Receive Stock
def update_stock():

    print("\n========== RECEIVE STOCK ==========")

    name = input("Enter Product Name: ").strip()

    product = find_product(name)

    if not product:
        print("Product Not Found!")
        return

    try:
        received = int(input("Enter Received Quantity: "))

        if received <= 0:
            print("Quantity must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    new_quantity = product["quantity"] + received

    updated = database.update_product_stock(
        product["name"], new_quantity
    )

    if updated:

        database.add_stock_transaction(
            product["name"], "Received", received
        )

        print("Stock Received Successfully!")
        print("Product:", product["name"])
        print("Received:", received)
        print("New Quantity:", new_quantity)

    else:
        print("Stock update failed!")


# 4. Dispatch Stock
def dispatch_stock():

    print("\n========== DISPATCH STOCK ==========")

    name = input("Enter Product Name: ").strip()

    product = find_product(name)

    if not product:
        print("Product Not Found!")
        return

    try:
        dispatched = int(input("Enter Dispatch Quantity: "))

        if dispatched <= 0:
            print("Quantity must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    if dispatched > product["quantity"]:
        print("Insufficient Stock!")
        return

    new_quantity = product["quantity"] - dispatched

    updated = database.update_product_stock(
        product["name"], new_quantity
    )

    if updated:

        database.add_stock_transaction(
            product["name"], "Dispatched", dispatched
        )

        print("Stock Dispatched Successfully!")
        print("Product:", product["name"])
        print("Dispatched:", dispatched)
        print("Remaining Stock:", new_quantity)

    else:
        print("Stock update failed!")


# 5. Search Product
def check_product_stock():

    print("\n========== SEARCH PRODUCT ==========")

    name = input("Enter Product Name: ").strip()

    product = find_product(name)

    if product:

        print("\nProduct:", product["name"])
        print("Available Stock:", product["quantity"])
        print("Price:", product["price"])
        print("Minimum Stock:", product["minimum_stock"])

        if product["quantity"] < product["minimum_stock"]:
            print("Alert: Low Stock!")

        else:
            print("Stock Status: Normal")

    else:
        print("Product Not Found!")


# 6. Low Stock Report
def check_low_stock():

    inventory = load_inventory()

    print("\n========== LOW STOCK REPORT ==========")

    found = False

    for product in inventory:

        if product["quantity"] < product["minimum_stock"]:

            print("\nProduct:", product["name"])
            print("Available:", product["quantity"])
            print("Minimum Required:", product["minimum_stock"])
            print("--------------------------------")

            found = True

    if not found:
        print("No Low Stock Products!")


# 7. Calculate Total Stock
def calculate_total_stock():

    inventory = load_inventory()

    total_quantity = sum(
        product["quantity"] for product in inventory
    )

    total_value = sum(
        product["quantity"] * product["price"]
        for product in inventory
    )

    print("\n========== STOCK SUMMARY ==========")
    print("Total Products:", len(inventory))
    print("Total Stock Quantity:", total_quantity)
    print("Total Inventory Value:", round(total_value, 2))


# 8. View Stock Transaction History
def view_transaction_history():

    print("\n========== STOCK TRANSACTION HISTORY ==========")

    transactions = database.get_stock_transactions()

    if not transactions:
        print("No transaction history available!")
        return

    for transaction in transactions:

        product_name = transaction[0]
        transaction_type = transaction[1]
        quantity = transaction[2]
        transaction_date = transaction[3]

        print("\nProduct:", product_name)
        print("Transaction:", transaction_type)
        print("Quantity:", quantity)
        print("Date:", transaction_date)
        print("----------------------------------------")


# Main Menu
def main_menu():

    while True:

        print("\n==========================================")
        print("     AI INVENTORY MANAGEMENT ASSISTANT")
        print("==========================================")

        print("1. Display Inventory")
        print("2. Add New Product")
        print("3. Receive Stock")
        print("4. Dispatch Stock")
        print("5. Search Product")
        print("6. Low Stock Report")
        print("7. Calculate Total Stock")
        print("8. View Transaction History")
        print("9. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            display_inventory()

        elif choice == "2":
            add_product()

        elif choice == "3":
            update_stock()

        elif choice == "4":
            dispatch_stock()

        elif choice == "5":
            check_product_stock()

        elif choice == "6":
            check_low_stock()

        elif choice == "7":
            calculate_total_stock()

        elif choice == "8":
            view_transaction_history()

        elif choice == "9":
            print("Thank you for using AI Inventory Management Assistant!")
            break

        else:
            print("Invalid choice! Please select 1 to 9.")


# Application Starting Point
if __name__ == "__main__":

    inventory = initialize_application()

    print("\nDatabase Connected Successfully!")
    print("Inventory Management System Ready!")

    main_menu()
