
# AI Inventory Management Assistant

# Initial Inventory Data

inventory = [
    {
        "name": "Cement",
        "quantity": 100,
        "price": 450,
        "minimum_stock": 20
    },
    {
        "name": "Steel",
        "quantity": 50,
        "price": 800,
        "minimum_stock": 15
    },
    {
        "name": "Bricks",
        "quantity": 200,
        "price": 10,
        "minimum_stock": 50
    },
    {
        "name": "Paint",
        "quantity": 10,
        "price": 350,
        "minimum_stock": 20
    }
]


# 1. Display Inventory

def display_inventory():

    print("\n===== WAREHOUSE INVENTORY =====")

    for product in inventory:
        print("Product:", product["name"])
        print("Quantity:", product["quantity"])
        print("Price:", product["price"])
        print("Minimum Stock:", product["minimum_stock"])
        print("------------------------")


# 2. Calculate Total Stock

def calculate_total_stock():

    total = 0

    for product in inventory:
        total += product["quantity"]

    print("Total Inventory Stock:", total)


# 3. Search Product

def check_product_stock(product_name):

    for product in inventory:

        if product["name"].lower() == product_name.lower():

            print("\nProduct:", product["name"])
            print("Available Stock:", product["quantity"])
            print("Price:", product["price"])
            print("Minimum Stock:", product["minimum_stock"])
            return

    print("Product Not Found!")


# 4. Low Stock Report

def check_low_stock():

    print("\n===== LOW STOCK REPORT =====")

    found = False

    for product in inventory:

        if product["quantity"] < product["minimum_stock"]:

            print("Product:", product["name"])
            print("Available:", product["quantity"])
            print("Minimum Required:", product["minimum_stock"])
            print("------------------------")

            found = True

    if not found:
        print("No low-stock products!")


# 5. Add New Product

def add_product():

    print("\n===== ADD NEW PRODUCT =====")

    name = input("Enter Product Name: ").strip()

    if not name:
        print("Product name cannot be empty!")
        return

    for product in inventory:

        if product["name"].lower() == name.lower():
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

    new_product = {
        "name": name,
        "quantity": quantity,
        "price": price,
        "minimum_stock": minimum_stock
    }

    inventory.append(new_product)

    print("Product Added Successfully!")


# 6. Receive Stock

def update_stock():

    print("\n===== RECEIVE STOCK =====")

    name = input("Enter Product Name: ").strip()

    for product in inventory:

        if product["name"].lower() == name.lower():

            try:
                received = int(input("Enter Received Quantity: "))

                if received <= 0:
                    print("Enter a quantity greater than zero!")
                    return

            except ValueError:
                print("Please enter a valid number!")
                return

            product["quantity"] += received

            print("Stock Updated Successfully!")
            print("Product:", product["name"])
            print("New Quantity:", product["quantity"])
            return

    print("Product Not Found!")


# 7. Dispatch Stock

def dispatch_stock():

    print("\n===== DISPATCH STOCK =====")

    name = input("Enter Product Name: ").strip()

    for product in inventory:

        if product["name"].lower() == name.lower():

            try:
                dispatched = int(input("Enter Dispatch Quantity: "))

                if dispatched <= 0:
                    print("Enter a quantity greater than zero!")
                    return

            except ValueError:
                print("Please enter a valid number!")
                return

            if dispatched > product["quantity"]:
                print("Insufficient Stock!")
                return

            product["quantity"] -= dispatched

            print("Stock Dispatched Successfully!")
            print("Product:", product["name"])
            print("Remaining Stock:", product["quantity"])
            return

    print("Product Not Found!")


# Main Application Menu

def main_menu():

    while True:

        print("\n==========================================")
        print("   AI INVENTORY MANAGEMENT ASSISTANT")
        print("==========================================")

        print("1. Display Inventory")
        print("2. Add New Product")
        print("3. Receive Stock")
        print("4. Dispatch Stock")
        print("5. Search Product")
        print("6. Low Stock Report")
        print("7. Calculate Total Stock")
        print("8. Exit")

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
            name = input("Enter Product Name: ").strip()
            check_product_stock(name)

        elif choice == "6":
            check_low_stock()

        elif choice == "7":
            calculate_total_stock()

        elif choice == "8":
            print("Thank you for using AI Inventory Management Assistant!")
            break

        else:
            print("Invalid choice! Please select 1 to 8.")


# Application Starting Point

if __name__ == "__main__":
    main_menu()
