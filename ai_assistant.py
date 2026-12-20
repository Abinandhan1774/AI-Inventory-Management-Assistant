
# FREE OFFLINE AI INVENTORY ASSISTANT

def ask_inventory_ai(question, inventory, transactions):

    question = question.lower().strip()

    if not question:
        return "Please enter a question."

    if not inventory:
        return "Your inventory is empty. Please add products first."

    # Calculate inventory information
    total_products = len(inventory)

    total_quantity = sum(
        product[2] for product in inventory
    )

    total_value = sum(
        product[2] * product[3] for product in inventory
    )

    low_stock = [
        product for product in inventory
        if product[2] < product[4]
    ]

    # 1. Low stock report
    if any(word in question for word in [
        "low stock", "running low", "restock",
        "shortage", "below minimum"
    ]):

        if not low_stock:
            return "Great! All products have sufficient stock."

        answer = "LOW STOCK REPORT\n\n"

        for product in low_stock:
            answer += (
                f"Product: {product[1]}\n"
                f"Available Stock: {product[2]}\n"
                f"Minimum Stock: {product[4]}\n\n"
            )

        return answer + f"Total products needing restocking: {len(low_stock)}"

    # 2. Total inventory value
    if any(word in question for word in [
        "inventory value", "total value",
        "worth", "stock value"
    ]):

        return (
            f"Total Inventory Value: Rs. {total_value:,.2f}\n"
            f"Total Products: {total_products}\n"
            f"Total Stock Units: {total_quantity}"
        )

    # 3. Total stock
    if any(word in question for word in [
        "total stock", "total quantity",
        "how many units", "stock quantity"
    ]):

        return (
            f"Total Products: {total_products}\n"
            f"Total Stock Units: {total_quantity}"
        )

    # 4. Highest stock
    if any(word in question for word in [
        "highest stock", "most stock",
        "maximum stock", "largest stock"
    ]):

        product = max(inventory, key=lambda x: x[2])

        return (
            f"Product with Highest Stock: {product[1]}\n"
            f"Available Quantity: {product[2]}"
        )

    # 5. Lowest stock
    if any(word in question for word in [
        "lowest stock", "least stock",
        "minimum quantity"
    ]):

        product = min(inventory, key=lambda x: x[2])

        return (
            f"Product with Lowest Stock: {product[1]}\n"
            f"Available Quantity: {product[2]}"
        )

    # 6. Inventory list
    if any(word in question for word in [
        "show inventory", "list products",
        "all products", "display inventory"
    ]):

        answer = "CURRENT INVENTORY\n\n"

        for product in inventory:
            answer += (
                f"{product[1]}: {product[2]} units\n"
            )

        return answer

    # 7. Transaction history
    if any(word in question for word in [
        "transaction", "recent movement",
        "stock history", "stock movement"
    ]):

        if not transactions:
            return "No stock transactions have been recorded."

        answer = "RECENT STOCK TRANSACTIONS\n\n"

        for transaction in transactions[:10]:
            answer += (
                f"Product: {transaction[0]}\n"
                f"Type: {transaction[1]}\n"
                f"Quantity: {transaction[2]}\n"
                f"Date: {transaction[3]}\n\n"
            )

        return answer

    # 8. Search for a product by name
    for product in inventory:

        if product[1].lower() in question:

            return (
                f"PRODUCT DETAILS\n\n"
                f"Product: {product[1]}\n"
                f"Available Stock: {product[2]}\n"
                f"Price: Rs. {product[3]:,.2f}\n"
                f"Minimum Stock: {product[4]}\n"
                f"Stock Status: "
                f"{'LOW STOCK' if product[2] < product[4] else 'NORMAL'}"
            )

    return (
        "I could not understand that question.\n\n"
        "Try asking:\n"
        "1. Which products are running low?\n"
        "2. What is my total inventory value?\n"
        "3. Which product has the highest stock?\n"
        "4. Show all products.\n"
        "5. Show transaction history."
    )
