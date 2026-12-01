# Sari-Sari Store Inventory Tracker

**Course:** CPET 140 / CPT 111 – Computer Programming I
**Program file:** `Carrido_Garcellano_Bautista_FinalProject.py`
**Authors:** Earl Jean Addison D. Carrido; Calvin Joseph T. Garcellano; Mark Christian F. Bautista
**Date:** December 7, 2026

---

## 1. Project Overview

The Sari-Sari Store Inventory Tracker is a command-line Python application designed to help small store owners manage product names, prices, stock quantities, customer purchases, and session earnings. It allows users to add or restock products, view inventory, process customer purchases, edit product prices, remove products, and generate inventory and sales summaries.

Small sari-sari stores may experience difficulties in monitoring product quantities, recording customer purchases, tracking sales, and calculating earnings manually. To address these challenges, the Sari-Sari Store Inventory Tracker was developed to simplify store operations through a command-line application that organizes inventory records, processes customer transactions, and generates basic sales summaries.

The program uses terminal input and output through `input()` and `print()`. Product and sales information is stored in memory while the program runs; it is not saved to a file or database, so the information is cleared when the program exits.

**How to run:** Open a terminal in the folder containing the program and execute:

```
python Carrido_Garcellano_Bautista_FinalProject.py
```

## 2. Menu and Main Features

| Option | Action |
|--------|--------|
| 1 | Add a product or restock an existing product |
| 2 | View products, prices, quantities, and stock status |
| 3 | Buyer purchase / checkout |
| 4 | Edit a product price |
| 5 | Remove a product |
| 6 | View total inventory value |
| 7 | View total earnings |
| 8 | View sales summary by product |
| 9 | Exit |

When a product name already exists (names are matched without regard to capitalization), the program increases its stock quantity instead of creating a duplicate. A new product requires a price. In the inventory view, a product with 5 or fewer units is marked `LOW STOCK`; otherwise it is marked `IN STOCK`.

During checkout, the user selects one or more products and enters the quantities to purchase. The program checks available stock and calculates the order total, which cannot exceed PHP 1,000,000. Choosing `0` ends product selection:

- If the cart is empty, checkout is cancelled and no stock or earnings are changed.
- If the cart has items, the program proceeds to payment and requests cash until the amount entered is enough to cover the total.

After successful payment, the program prints a receipt, deducts the purchased quantities from inventory, updates each product's units sold, and returns the order total to `main()` to add to session earnings.

## 3. Function Descriptions

| Function | Purpose |
|----------|---------|
| `get_quantity(prompt)` | Repeatedly requests and returns a positive whole-number quantity. |
| `get_price(prompt)` | Repeatedly requests and returns a positive price not exceeding PHP 1,000,000. |
| `choose_product(inventory, cart)` | Displays products and their remaining available quantities; returns the selected product key, or an empty string when `0` is chosen. |
| `add_product(inventory)` | Adds a new product or increases the quantity of an existing product. Returns `True` if the operation succeeds and `False` if the name is invalid. |
| `view_inventory(inventory)` | Displays product quantities, prices, and stock status; returns the number of products displayed. |
| `checkout(inventory)` | Builds a cart, checks stock, collects sufficient payment, prints a receipt, updates stock and units sold, and returns the paid order total. Returns `0.0` if the inventory is empty or the cart is empty when selection ends. |
| `edit_product_price(inventory)` | Changes the selected product's price and returns whether the update was completed. |
| `remove_product(inventory)` | Removes the selected product and returns whether it was removed. |
| `view_inventory_value(inventory)` | Calculates, displays, and returns the value of the remaining stock. |
| `view_sales_summary(inventory)` | Displays units sold for products currently in inventory and returns the total units sold for those products. |
| `main()` | Runs the nine-option menu, updates session earnings after successful checkouts, and returns the total earnings when the user exits. |

## 4. Data Organization and Programming Concepts

Products are stored in an `inventory` dictionary. Each lowercase product name is used as a key and maps to a record containing its display name, quantity, price, and units sold. During checkout, a separate `cart` dictionary temporarily stores the quantities selected by the customer. Inventory is updated only after sufficient payment is entered.

The program demonstrates the required course concepts:

- **Variables and data types:** Strings store product names and menu input; integers store quantities and units sold; floats store prices, payment, change, and earnings; booleans control loops (`valid`, `running`, `shopping`, `cash_valid`); dictionaries organize product and cart records.
- **Type conversion:** `int()` converts validated quantity, menu, and product-number input, while `float()` converts validated price and payment input.
- **Operators:** Arithmetic operators calculate stock changes, item totals, order totals, inventory value, and change. Relational operators compare quantities, prices, menu choices, and payment amounts. The validation logic uses the logical operators `not`, `and`, and `or`.
- **Input and output:** `input()` collects user entries, while `print()` and f-strings display menus, product details, receipts, and totals.
- **Selection structures:** `if`, `elif`, and `else` statements handle menu choices, validation, stock availability, and checkout conditions.
- **Repetition structures:** `while` loops repeat the main menu, product-selection process, checkout process, payment prompt, and input-validation prompts. `for` loops display and process inventory and cart entries.
- **Functions:** Eleven user-defined functions divide the program into input validation, product selection, inventory management, checkout, and reporting tasks. Functions use parameters and return values to pass information and results.
- **Input validation:** The program checks that quantities are positive whole numbers; prices and cash payments are valid positive decimal amounts not exceeding PHP 1,000,000; order totals do not exceed PHP 1,000,000; product names are not blank and contain no control characters; and menu and product selections are within the permitted range. Invalid entries prompt the user again or return to the menu rather than being accepted.
- **Comments and documentation:** The source code includes a header comment, function docstrings, and inline comments explaining non-obvious operations.

## 5. Sample Run

The following abbreviated example illustrates adding a product, completing a purchase, viewing the updated inventory and earnings, and exiting. The main menu is omitted between steps. The user adds 10 units of Rice at PHP 25.50 each, purchases 2 units, and pays PHP 60.00.

```
**Figure 1. Running the Program and Adding Product or Restock**

```text
=== Sari-Sari Store Inventory Tracker ===
1. Add product or restock
2. View inventory
3. Buyer purchase / checkout
4. Edit product price
5. Remove product
6. View total inventory value
7. View total earnings
8. View sales summary
9. Exit
Choose an option (1-9): 1

Product name: Bubble Gum
Quantity to add: 5
Price per item (PHP): 3
Added Bubble Gum to the inventory.
```

**Figure 2. View Inventory**

```text
=== Sari-Sari Store Inventory Tracker ===
1. Add product or restock
2. View inventory
3. Buyer purchase / checkout
4. Edit product price
5. Remove product
6. View total inventory value
7. View total earnings
8. View sales summary
9. Exit
Choose an option (1-9): 2

--- Store Inventory ---
Bubble Gum: 5 available | PHP 3.00 each | LOW STOCK
```

**Figure 3. Buyer Purchase / Checkout**

```text
=== Sari-Sari Store Inventory Tracker ===
1. Add product or restock
2. View inventory
3. Buyer purchase / checkout
4. Edit product price
5. Remove product
6. View total inventory value
7. View total earnings
8. View sales summary
9. Exit
Choose an option (1-9): 3

Choose a product:
1. Bubble Gum (5 available)
0. Cancel
Product number: 1
Quantity to buy: 2
Running total: PHP 6.00

Choose a product:
1. Bubble Gum (3 available)
0. Cancel
Product number: 0
Cash payment (PHP 6.00 due): 10

--- Receipt ---
Bubble Gum x 2 @ PHP 3.00 = PHP 6.00
Total: PHP 6.00
Cash: PHP 10.00
Change: PHP 4.00
```

**Figure 4. Invalid Input Handling**

```text
=== Sari-Sari Store Inventory Tracker ===
1. Add product or restock
2. View inventory
3. Buyer purchase / checkout
4. Edit product price
5. Remove product
6. View total inventory value
7. View total earnings
8. View sales summary
9. Exit
Choose an option (1-9): 1

Product name: Dried Mango
Quantity to add: -5
Enter a whole number.
Quantity to add: comprog
Enter a whole number.
Quantity to add: 10
Price per item (PHP): 50
Added Dried Mango to the inventory.
```

**Figure 5. Update Product Price**

```text
=== Sari-Sari Store Inventory Tracker ===
1. Add product or restock
2. View inventory
3. Buyer purchase / checkout
4. Edit product price
5. Remove product
6. View total inventory value
7. View total earnings
8. View sales summary
9. Exit
Choose an option (1-9): 4

Choose a product:
1. Bubble Gum (3 available)
2. Dried Mango (10 available)
0. Cancel
Product number: 2
New price per item (PHP): 40
Dried Mango price updated to PHP 40.00.
```

**Figure 6. Removing Product**

```text
=== Sari-Sari Store Inventory Tracker ===
1. Add product or restock
2. View inventory
3. Buyer purchase / checkout
4. Edit product price
5. Remove product
6. View total inventory value
7. View total earnings
8. View sales summary
9. Exit
Choose an option (1-9): 5

Choose a product:
1. Bubble Gum (3 available)
2. Dried Mango (10 available)
0. Cancel
Product number: 1
Removed Bubble Gum from the inventory.
```

**Figure 7. Viewing Total Inventory Value**

```text
=== Sari-Sari Store Inventory Tracker ===
1. Add product or restock
2. View inventory
3. Buyer purchase / checkout
4. Edit product price
5. Remove product
6. View total inventory value
7. View total earnings
8. View sales summary
9. Exit
Choose an option (1-9): 6
Total inventory value: PHP 400.00
```

**Figure 8. Viewing Total Earnings**

```text
=== Sari-Sari Store Inventory Tracker ===
1. Add product or restock
2. View inventory
3. Buyer purchase / checkout
4. Edit product price
5. Remove product
6. View total inventory value
7. View total earnings
8. View sales summary
9. Exit
Choose an option (1-9): 7
Total earnings: PHP 6.00
```

**Figure 9. Viewing Sales Summary**

```text
=== Sari-Sari Store Inventory Tracker ===
1. Add product or restock
2. View inventory
3. Buyer purchase / checkout
4. Edit product price
5. Remove product
6. View total inventory value
7. View total earnings
8. View sales summary
9. Exit
Choose an option (1-9): 8

--- Sales Summary ---
Dried Mango: 5 unit(s) sold
Total units sold: 5
```

**Figure 10. Exit**

```text
=== Sari-Sari Store Inventory Tracker ===
1. Add product or restock
2. View inventory
3. Buyer purchase / checkout
4. Edit product price
5. Remove product
6. View total inventory value
7. View total earnings
8. View sales summary
9. Exit
Choose an option (1-9): 9
Session earnings: PHP 206.00
Thank you for using the inventory tracker!
```

In this run, choosing `0` the second time ends product selection and proceeds to payment, because the cart already contains Rice.

Invalid quantities, prices, and menu selections are rejected with an explanatory message. If the customer enters a quantity greater than the remaining stock, the program rejects that quantity. If the cash payment is insufficient, it asks for payment again. Pressing Ctrl+C stops the program and displays an exit message.

## 6. Originality Statement and AI Assistance Disclosure

We declare that we reviewed, tested, and understand the submitted program and documentation. Each group member is prepared to explain the program's functions, logic, and operation.

**AI assistance disclosure:** We used Claude, an AI assistant made by Anthropic, to review our code and to check this documentation against the program. Claude pointed out places where the documentation did not match the program's behavior, such as the stock status text in the sample run and the description of choosing `0` during checkout, and it revised the documentation to correct those mismatches and fill in missing details. We reviewed every change and confirmed it against the program. The program itself was written by our group, and we did not change the program's code based on the AI review.

**Signatures:**

| Name | Signature |
|------|-----------|
| Earl Jean Addison D. Carrido | ____________________ |
| Calvin Joseph T. Garcellano | ____________________ |
| Mark Christian F. Bautista | ____________________ |

**Date signed:** ____________________