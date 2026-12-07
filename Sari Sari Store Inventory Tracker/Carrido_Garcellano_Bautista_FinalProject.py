# Program Name : Sari-Sari Store Inventory Tracker
# Course       : CPET 140 / CPT 111 - Computer Programming I
# Purpose      : Manage store products, stock, purchases, and earnings.
# Authors      : Earl Jean Addison D. Carrido, Calvin Joseph T. Garcellano,
#                Mark Christian F. Bautista
# Date         : December 9, 2026
# How to run   : python Carrido_Garcellano_Bautista_FinalProject.py

LOW_STOCK_LIMIT = 5
MAX_PRICE = 1_000_000


# Input function: get a valid whole-number quantity.
def get_quantity(prompt):
    """Ask until the user enters a whole number greater than zero."""
    # Repeat the question whenever the answer is invalid.
    while True:
        answer = input(prompt).strip()
        # A quantity cannot contain letters or symbols.
        if not answer.isdecimal():
            print("Enter a whole number.")
        # Zero and negative values are not valid quantities.
        elif int(answer) <= 0:
            print("Quantity must be greater than zero.")
        else:
            return int(answer)


# Input function: get a valid peso amount.
def get_price(prompt):
    """Ask until the user enters a valid peso amount."""
    # Continue asking until the price is valid.
    while True:
        answer = input(prompt).strip()
        # Allow only one decimal point in the amount.
        digits = answer.replace(".", "", 1)

        if not digits.isdecimal() or answer.count(".") > 1:
            print("Enter a valid amount, such as 12.50.")
            continue

        price = float(answer)
        # Accept only positive prices within the allowed limit.
        if 0 < price <= MAX_PRICE:
            return price

        print(f"Enter an amount greater than zero and at most PHP {MAX_PRICE:,}.")


# Selection function: choose a product from the inventory.
def choose_product(inventory, cart):
    """Display products and return the selected product key."""
    # Use the dictionary keys to match menu numbers with products.
    product_keys = list(inventory)
    print("\nChoose a product:")

    # Show one numbered option for each product.
    for number, key in enumerate(product_keys, start=1):
        # Do not show cart items as available stock.
        available = inventory[key]["quantity"] - cart.get(key, 0)
        print(f"{number}. {inventory[key]['name']} ({available} available)")

    print("0. Cancel")

    # Repeat until the user chooses a menu number.
    while True:
        answer = input("Product number: ").strip()
        if not answer.isdecimal():
            print("Enter a whole number.")
            continue

        choice = int(answer)
        # Zero lets the user leave the product menu.
        if choice == 0:
            return ""
        # Convert a valid menu number into a product key.
        if 1 <= choice <= len(product_keys):
            return product_keys[choice - 1]

        print(f"Choose a number from 0 to {len(product_keys)}.")


# Inventory function: add or restock a product.
def add_product(inventory):
    """Add a new product or increase stock for an existing one."""
    # Names must not be blank or contain control characters.
    name = input("Product name: ").strip()
    if name == "" or not name.isprintable():
        print("Product name cannot be blank or contain control characters.")
        return

    quantity = get_quantity("Quantity to add: ")
    # Lowercase names make existing products easier to match.
    key = name.lower()

    if key in inventory:
        # Add the quantity to a product that is already in inventory.
        inventory[key]["quantity"] += quantity
        print(f"Added {quantity} to {inventory[key]['name']}'s stock.")
    else:
        # A new product needs a price and starts with zero sales.
        price = get_price("Price per item (PHP): ")
        inventory[key] = {
            "name": name,
            "quantity": quantity,
            "price": price,
            "units_sold": 0,
        }
        print(f"Added {name} to the inventory.")


# Report function: show all products and stock status.
def view_inventory(inventory):
    """Display every product, price, stock count, and stock status."""
    print("\n--- Store Inventory ---")
    # Stop if the inventory has no products.
    if not inventory:
        print("No products have been added.")
        return

    # Check each product and show its details.
    for product in inventory.values():
        # Products with five or fewer units are low on stock.
        status = "LOW STOCK" if product["quantity"] <= LOW_STOCK_LIMIT else "IN STOCK"
        print(
            f"{product['name']}: {product['quantity']} available | "
            f"PHP {product['price']:.2f} each | {status}"
        )


# Sales function: build a cart and complete payment.
def checkout(inventory):
    """Sell products, take payment, update stock, and return the total."""
    # Checkout needs at least one product.
    if not inventory:
        print("Add products before starting checkout.")
        return 0.0

    # The cart keeps selected items separate until payment is complete.
    cart = {}
    total = 0.0

    # Let the customer add products until they choose cancel.
    while True:
        selected_key = choose_product(inventory, cart)
        if selected_key == "":
            break

        product = inventory[selected_key]
        # Account for quantities already placed in the cart.
        available = product["quantity"] - cart.get(selected_key, 0)

        if available <= 0:
            print(f"No more {product['name']} is available.")
            continue

        quantity = get_quantity("Quantity to buy: ")
        # Do not allow more units than the store has available.
        if quantity > available:
            print(f"Only {available} {product['name']} available.")
            continue

        item_total = round(quantity * product["price"], 2)
        # Keep the order below the maximum allowed total.
        if total + item_total > MAX_PRICE:
            print(f"Order total cannot exceed PHP {MAX_PRICE:,}.")
            continue

        # Save the selected quantity in the temporary cart.
        cart[selected_key] = cart.get(selected_key, 0) + quantity
        total = round(total + item_total, 2)
        print(f"Running total: PHP {total:.2f}")

    # An empty cart means the customer cancelled the purchase.
    if not cart:
        print("Checkout cancelled. The cart is empty.")
        return 0.0

    # Keep asking until the payment covers the full order.
    while True:
        cash = get_price(f"Cash payment (PHP {total:.2f} due): ")
        if cash >= total:
            break
        print(f"Not enough cash. PHP {total - cash:.2f} more needed.")

    print("\n--- Receipt ---")
    # Update inventory only after enough cash has been received.
    for key, quantity in cart.items():
        product = inventory[key]
        item_total = round(quantity * product["price"], 2)
        print(
            f"{product['name']} x {quantity} @ PHP {product['price']:.2f} "
            f"= PHP {item_total:.2f}"
        )
        # Remove sold items and count each sold unit.
        product["quantity"] -= quantity
        product["units_sold"] += quantity

    # Calculate and print the customer's change.
    change = round(cash - total, 2)
    print(f"Total: PHP {total:.2f}")
    print(f"Cash: PHP {cash:.2f}")
    print(f"Change: PHP {change:.2f}")
    return total


# Inventory function: change a product's price.
def edit_product_price(inventory):
    """Let the user choose a product and change its price."""
    # There is nothing to edit when the inventory is empty.
    if not inventory:
        print("There are no products to edit.")
        return

    # A blank result means the user cancelled.
    selected_key = choose_product(inventory, {})
    if selected_key == "":
        print("Price edit cancelled.")
        return

    # Replace the old price with a valid new price.
    product = inventory[selected_key]
    product["price"] = get_price("New price per item (PHP): ")
    print(f"{product['name']} price updated to PHP {product['price']:.2f}.")


# Inventory function: delete a product.
def remove_product(inventory):
    """Let the user choose and remove a product."""
    # There is nothing to remove when the inventory is empty.
    if not inventory:
        print("There are no products to remove.")
        return

    # A blank result means the user cancelled.
    selected_key = choose_product(inventory, {})
    if selected_key == "":
        print("Product removal cancelled.")
        return

    # Save the display name before deleting the product record.
    name = inventory[selected_key]["name"]
    del inventory[selected_key]
    print(f"Removed {name} from the inventory.")


# Report function: calculate the total stock value.
def view_inventory_value(inventory):
    """Calculate and display the value of all remaining stock."""
    # Multiply each product's quantity by its price, then add the totals.
    total_value = sum(
        product["quantity"] * product["price"]
        for product in inventory.values()
    )
    print(f"Total inventory value: PHP {total_value:.2f}")


# Report function: show product sales and total units.
def view_sales_summary(inventory):
    """Display sales for each product and the total units sold."""
    print("\n--- Sales Summary ---")
    total_units_sold = 0

    # Show units sold and add them to the overall total.
    for product in inventory.values():
        print(f"{product['name']}: {product['units_sold']} unit(s) sold")
        total_units_sold += product["units_sold"]

    # Give a clear message when no sales have occurred.
    if total_units_sold == 0:
        print("No sales have been recorded yet.")
    else:
        print(f"Total units sold: {total_units_sold}")


# Main function: display the menu and run the program.
def main():
    """Run the main menu until the user chooses to exit."""
    # Inventory and earnings exist only while the program is running.
    inventory = {}
    earnings = 0.0

    # Keep returning to the menu after each action.
    while True:
        print("\n=== Sari-Sari Store Inventory Tracker ===")
        print("1. Add product or restock")
        print("2. View inventory")
        print("3. Buyer purchase / Checkout")
        print("4. Edit product price")
        print("5. Remove product")
        print("6. View total inventory value")
        print("7. View total earnings")
        print("8. View sales summary")
        print("9. Exit")

        choice = input("Choose an option (1-9): ").strip()
        # Accept only menu numbers and normalize numbers such as "01".
        if choice.isdecimal() and 1 <= int(choice) <= 9:
            choice = str(int(choice))
        else:
            choice = ""

        # Send each valid choice to the matching function.
        if choice == "1":
            add_product(inventory)
        elif choice == "2":
            view_inventory(inventory)
        elif choice == "3":
            # Add only a successful checkout to session earnings.
            earnings += checkout(inventory)
        elif choice == "4":
            edit_product_price(inventory)
        elif choice == "5":
            remove_product(inventory)
        elif choice == "6":
            view_inventory_value(inventory)
        elif choice == "7":
            print(f"Total earnings: PHP {earnings:.2f}")
        elif choice == "8":
            view_sales_summary(inventory)
        elif choice == "9":
            # Finish the session and return to the starting screen.
            print(f"Session earnings: PHP {earnings:.2f}")
            print("Thank you for using the inventory tracker!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 9.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram stopped. Thank you for using the inventory tracker.")
