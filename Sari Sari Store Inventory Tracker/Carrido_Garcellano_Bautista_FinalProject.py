# Program Name : Sari-Sari Store Inventory Tracker
# Course       : CPET 140 / CPT 111 - Computer Programming I
# Purpose      : Manage store products, stock, purchases, and earnings.
# Authors      : Earl Jean Addison D. Carrido, Calvin Joseph T. Garcellano,
#                Mark Christian F. Bautista
# Date         : December 7, 2026
# How to run   : python Carrido_Garcellano_Bautista_FinalProject.py

LOW_STOCK_LIMIT = 5
MAX_PRICE = 1_000_000


# Keep asking until the user enters a whole number greater than zero.
def get_quantity(prompt):
    """Ask for a positive whole number and return it."""
    valid = False
    quantity = 0

    # Repeat until the user gives a valid positive quantity.
    while not valid:
        answer = input(prompt).strip()
        # Reject zero, negative numbers, decimals, and text.
        if not answer.isdecimal() or int(answer) <= 0:
            if answer.isdecimal():
                print("Quantity must be greater than zero.")
            else:
                print("Enter a whole number.")
        else:
            # Save the valid quantity and stop asking.
            quantity = int(answer)
            valid = True

    return quantity


# Keep asking until the user enters a valid peso amount within the allowed limit.
def get_price(prompt):
    """Ask for a positive price and return it."""
    valid = False
    price = 0.0

    # Repeat until the user gives a valid peso amount.
    while not valid:
        answer = input(prompt).strip()
        # Remove one decimal point so the remaining digits can be checked.
        digits = answer.replace(".", "", 1)
        if digits.isdecimal() and answer.count(".") <= 1:
            price = float(answer)
            # Confirm that the amount is greater than zero and within the limit.
            if 0 < price <= MAX_PRICE:
                valid = True
            else:
                print(f"Enter an amount greater than zero and at most PHP {MAX_PRICE:,}.")
        else:
            print("Enter a valid amount, such as 12.50.")

    return price


# Build a numbered product menu and let the user choose one item.
def choose_product(inventory, cart):
    """Show products and return a selected key, or an empty string to cancel."""
    product_keys = list(inventory.keys())
    print("\nChoose a product:")
    number = 1
    # Number each product for a simple selection menu.
    for key in product_keys:
        available = inventory[key]["quantity"]
        # Do not count items already added to the shopping cart as available.
        if key in cart:
            available -= cart[key]
        print(f"{number}. {inventory[key]['name']} ({available} available)")
        number += 1
    print("0. Cancel")

    valid = False
    selected_key = ""
    # Repeat until the user chooses a valid menu number.
    while not valid:
        answer = input("Product number: ").strip()
        if answer.isdecimal():
            choice = int(answer)
            if choice == 0:
                valid = True
            elif 1 <= choice <= len(product_keys):
                # Convert the menu number to the matching product name.
                selected_key = product_keys[choice - 1]
                valid = True
            else:
                print(f"Choose a number from 0 to {len(product_keys)}.")
        else:
            print("Enter a whole number.")

    return selected_key


# Add a new product, or increase the stock if the product already exists.
def add_product(inventory):
    """Add a product or restock it; return whether the operation succeeded."""
    # Read and validate the product name.
    name = input("Product name: ").strip()
    if name == "" or not name.isprintable():
        print("Product name cannot be blank or contain control characters.")
        return False

    # Ask how many items to add.
    quantity = get_quantity("Quantity to add: ")
    # Use lowercase product names as unique dictionary keys.
    key = name.lower()

    if key in inventory:
        # Restock an existing product.
        inventory[key]["quantity"] += quantity
        print(f"Added {quantity} to {inventory[key]['name']}'s stock.")
    else:
        # Ask for a price and create a new product record.
        price = get_price("Price per item (PHP): ")
        inventory[key] = {
            "name": name,
            "quantity": quantity,
            "price": price,
            "units_sold": 0,
        }
        print(f"Added {name} to the inventory.")

    return True


# Show every product, its stock, price, and whether it is running low.
def view_inventory(inventory):
    """Display products and return the number of products shown."""
    print("\n--- Store Inventory ---")
    # Stop early when no products exist.
    if len(inventory) == 0:
        print("No products have been added.")
        return 0

    count = 0
    # Print one line for each product and calculate its stock status.
    for key in inventory:
        product = inventory[key]
        # Mark stock as low when it reaches the set limit or below.
        if product["quantity"] <= LOW_STOCK_LIMIT:
            status = "LOW STOCK"
        else:
            status = "IN STOCK"
        print(
            f"{product['name']}: {product['quantity']} available | "
            f"PHP {product['price']:.2f} each | {status}"
        )
        count += 1

    return count


# Handle the shopping cart, collect payment, and update stock after payment.
def checkout(inventory):
    """Sell one or more products and return the paid order total."""
    # A sale cannot start if the store has no products.
    if len(inventory) == 0:
        print("Add products before starting checkout.")
        return 0.0

    # Keep selected items in a temporary cart until payment is complete.
    cart = {}
    total = 0.0
    shopping = True

    # Let the customer add one or more products to the cart.
    while shopping:
        selected_key = choose_product(inventory, cart)
        if selected_key == "":
            shopping = False
        else:
            product = inventory[selected_key]
            available = product["quantity"]
            # Account for items already placed in this cart.
            if selected_key in cart:
                available -= cart[selected_key]

            if available <= 0:
                print(f"No more {product['name']} is available.")
            else:
                quantity = get_quantity("Quantity to buy: ")
                if quantity > available:
                    print(f"Only {available} {product['name']} available.")
                else:
                    # Calculate the price for this item quantity.
                    item_total = round(quantity * product["price"], 2)
                    if total + item_total > MAX_PRICE:
                        print(f"Order total cannot exceed PHP {MAX_PRICE:,}.")
                    else:
                        # Add the item to the cart without changing real stock yet.
                        if selected_key in cart:
                            cart[selected_key] += quantity
                        else:
                            cart[selected_key] = quantity
                        total = round(total + item_total, 2)
                        print(f"Running total: PHP {total:.2f}")

    # Do not process checkout if the customer added nothing.
    if len(cart) == 0:
        print("Checkout cancelled. The cart is empty.")
        return 0.0

    cash_valid = False
    cash = 0.0
    # Do not complete the sale unless the customer's payment is enough.
    while not cash_valid:
        cash = get_price(f"Cash payment (PHP {total:.2f} due): ")
        if cash >= total:
            cash_valid = True
        else:
            print(f"Not enough cash. PHP {total - cash:.2f} more needed.")

    print("\n--- Receipt ---")
    # Update stock and sales only after the customer's payment is enough.
    for key in cart:
        product = inventory[key]
        quantity = cart[key]
        item_total = round(quantity * product["price"], 2)
        print(
            f"{product['name']} x {quantity} @ PHP {product['price']:.2f} "
            f"= PHP {item_total:.2f}"
        )
        # Remove sold items from stock and count them as sales.
        product["quantity"] -= quantity
        product["units_sold"] += quantity

    # Return the remaining cash as change.
    change = round(cash - total, 2)
    print(f"Total: PHP {total:.2f}")
    print(f"Cash: PHP {cash:.2f}")
    print(f"Change: PHP {change:.2f}")
    return total


# Let the user select a product and enter a new selling price.
def edit_product_price(inventory):
    """Change a product's price and return whether it was updated."""
    # Stop if there is no product to edit.
    if len(inventory) == 0:
        print("There are no products to edit.")
        return False

    # Let the user select the product whose price should change.
    selected_key = choose_product(inventory, {})
    if selected_key == "":
        print("Price edit cancelled.")
        return False

    product = inventory[selected_key]
    # Replace the old price with the new valid amount.
    product["price"] = get_price("New price per item (PHP): ")
    print(f"{product['name']} price updated to PHP {product['price']:.2f}.")
    return True


# Let the user select and delete one product from the inventory.
def remove_product(inventory):
    """Remove a product and return whether it was removed."""
    # Stop if the inventory is already empty.
    if len(inventory) == 0:
        print("There are no products to remove.")
        return False

    # Let the user select the product to remove.
    selected_key = choose_product(inventory, {})
    if selected_key == "":
        print("Product removal cancelled.")
        return False

    # Save the name for the message, then delete the inventory record.
    product_name = inventory[selected_key]["name"]
    del inventory[selected_key]
    print(f"Removed {product_name} from the inventory.")
    return True


# Multiply each product's stock by its price to find the store's total stock value.
def view_inventory_value(inventory):
    """Display and return the total value of current stock."""
    total_value = 0.0
    # Add the value of each product: quantity multiplied by price.
    for key in inventory:
        total_value += inventory[key]["quantity"] * inventory[key]["price"]

    # Display the combined value of all items in stock.
    print(f"Total inventory value: PHP {total_value:.2f}")
    return total_value


# Count how many units of each product have been sold during this session.
def view_sales_summary(inventory):
    """Display sales by product and return the total units sold."""
    print("\n--- Sales Summary ---")
    total_units_sold = 0
    # Show the units sold for every product.
    for key in inventory:
        product = inventory[key]
        print(f"{product['name']}: {product['units_sold']} unit(s) sold")
        total_units_sold += product["units_sold"]

    # Explain when the store has not made any sales.
    if total_units_sold == 0:
        print("No sales have been recorded yet.")
    else:
        print(f"Total units sold: {total_units_sold}")

    return total_units_sold


# Display the main menu and run the feature selected by the user.
def main():
    """Run the menu until the user exits and return total earnings."""
    # Start with an empty inventory and no earnings.
    inventory = {}
    earnings = 0.0
    running = True

    # Keep showing the menu until the user chooses Exit.
    while running:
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
        # Accept digit-only choices and normalize entries such as "01".
        if choice.isdecimal() and 1 <= int(choice) <= 9:
            choice = str(int(choice))
        else:
            choice = ""

        # Send the valid menu choice to the matching store feature.
        if choice == "1":
            add_product(inventory)
        elif choice == "2":
            view_inventory(inventory)
        elif choice == "3":
            # Add the successful sale amount to today's earnings.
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
            # Exit the menu and show earnings for the current session.
            print(f"Session earnings: PHP {earnings:.2f}")
            print("Thank you for using the inventory tracker!")
            running = False
        else:
            print("Invalid choice. Enter a number from 1 to 9.")

    return earnings


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram stopped. Thank you for using the inventory tracker.")
