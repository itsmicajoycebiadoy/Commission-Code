# Program Name : Library Book Checkout Tracker
# Course       : CPET 140 / CPT 111 - Computer Programming I
# Purpose      : Track books, checkouts, returns, and due dates during a session.
# Author(s)    : Heaven Aquino, John Loyd Mayao, Lawrence Valdez
# Date         : December 7, 2026
# How to run   : python Aquino_Mayao_Valdez_FinalProject.py


def get_positive_number(prompt):
    """Ask for a positive whole number and return it."""
    valid = False
    number = 0

    while not valid:
        answer = input(prompt).strip()
        if answer.isdecimal() and int(answer) > 0:
            number = int(answer)
            valid = True
        elif answer.isdecimal():
            print("Enter a number greater than zero.")
        else:
            print("Enter a whole number.")

    return number


def is_valid_date(date_text):
    """Check a date entered in YYYY-MM-DD format."""
    parts = date_text.split("-")
    if len(parts) != 3 or len(parts[0]) != 4 or len(parts[1]) != 2 or len(parts[2]) != 2:
        return False

    if not parts[0].isdecimal() or not parts[1].isdecimal() or not parts[2].isdecimal():
        return False

    year = int(parts[0])
    month = int(parts[1])
    day = int(parts[2])

    if year < 1 or month < 1 or month > 12:
        return False

    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    # Leap years divide by 400, or by 4 but not by 100.
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        days_in_month[1] = 29

    return 1 <= day <= days_in_month[month - 1]


def get_due_date():
    """Ask for a valid due date in YYYY-MM-DD format."""
    valid = False
    due_date = ""

    while not valid:
        due_date = input("Due date (YYYY-MM-DD): ").strip()
        if is_valid_date(due_date):
            valid = True
        else:
            print("Enter a valid calendar date in YYYY-MM-DD format.")

    return due_date


def choose_book(books, available_only):
    """Display books and return the selected key, or an empty string to cancel."""
    book_keys = []
    for key in books:
        # During checkout, only show titles with copies still available.
        if not available_only or books[key]["available"] > 0:
            book_keys.append(key)

    if len(book_keys) == 0:
        if available_only:
            print("There are no books available to check out.")
        else:
            print("There are no books in the catalog.")
        return ""

    print("\nChoose a book:")
    number = 1
    for key in book_keys:
        book = books[key]
        print(
            f"{number}. {book['title']} "
            f"({book['available']} of {book['total']} available)"
        )
        number += 1
    print("0. Cancel")

    valid = False
    selected_key = ""
    while not valid:
        answer = input("Book number: ").strip()
        if answer.isdecimal():
            choice = int(answer)
            if choice == 0:
                valid = True
            elif 1 <= choice <= len(book_keys):
                selected_key = book_keys[choice - 1]
                valid = True
            else:
                print(f"Choose a number from 0 to {len(book_keys)}.")
        else:
            print("Enter a whole number.")

    return selected_key


def add_book(books):
    """Add a book to the catalog or add copies of an existing title."""
    title = input("Book title: ").strip()
    if title == "" or not title.isprintable():
        print("Book title cannot be blank or contain control characters.")
        return False

    quantity = get_positive_number("Number of copies to add: ")
    # Lowercase keys make titles such as "Dune" and "dune" match.
    key = title.lower()

    if key in books:
        books[key]["total"] += quantity
        books[key]["available"] += quantity
        if quantity == 1:
            print(f"Added 1 copy of {books[key]['title']}.")
        else:
            print(f"Added {quantity} copies of {books[key]['title']}.")
    else:
        books[key] = {
            "title": title,
            "total": quantity,
            "available": quantity,
        }
        print(f"Added {title} to the catalog.")

    return True


def view_catalog(books):
    """Display all catalog titles and their copy counts."""
    print("\n--- Library Catalog ---")
    if len(books) == 0:
        print("The catalog is empty.")
        return 0

    count = 0
    for key in books:
        book = books[key]
        print(
            f"{book['title']}: {book['available']} available, "
            f"{book['total'] - book['available']} checked out, "
            f"{book['total']} total"
        )
        count += 1

    return count


def check_out_book(books, loans):
    """Check out an available copy and record its borrower and due date."""
    if len(books) == 0:
        print("Add a book to the catalog before checking one out.")
        return False

    selected_key = choose_book(books, True)
    if selected_key == "":
        print("Checkout cancelled.")
        return False

    borrower = input("Borrower's name: ").strip()
    if borrower == "" or not borrower.isprintable():
        print("Borrower's name cannot be blank or contain control characters.")
        return False

    due_date = get_due_date()
    loans.append({
        "book_key": selected_key,
        "book_title": books[selected_key]["title"],
        "borrower": borrower,
        "due_date": due_date,
    })
    books[selected_key]["available"] -= 1
    print(
        f"{books[selected_key]['title']} checked out to {borrower}. "
        f"Due date: {due_date}."
    )
    return True


def choose_loan(loans):
    """Display active loans and return the chosen loan index, or -1 to cancel."""
    if len(loans) == 0:
        print("There are no books currently checked out.")
        return -1

    print("\nChoose a checkout to return:")
    number = 1
    for loan in loans:
        title = loan["book_title"]
        print(
            f"{number}. {title} | {loan['borrower']} | "
            f"Due: {loan['due_date']}"
        )
        number += 1
    print("0. Cancel")

    valid = False
    selected_index = -1
    while not valid:
        answer = input("Checkout number: ").strip()
        if answer.isdecimal():
            choice = int(answer)
            if choice == 0:
                valid = True
            elif 1 <= choice <= len(loans):
                selected_index = choice - 1
                valid = True
            else:
                print(f"Choose a number from 0 to {len(loans)}.")
        else:
            print("Enter a whole number.")

    return selected_index


def view_active_checkouts(loans):
    """Display all books that have not yet been returned."""
    print("\n--- Active Checkouts ---")
    if len(loans) == 0:
        print("There are no books currently checked out.")
        return 0

    number = 1
    for loan in loans:
        print(
            f"{number}. {loan['book_title']} | Borrower: {loan['borrower']} | "
            f"Due: {loan['due_date']}"
        )
        number += 1

    return len(loans)


def return_book(books, loans):
    """Return a selected book and restore one available copy."""
    loan_index = choose_loan(loans)
    if loan_index == -1:
        print("Return cancelled.")
        return False

    loan = loans[loan_index]
    books[loan["book_key"]]["available"] += 1
    print(f"{loan['book_title']} returned by {loan['borrower']}.")
    del loans[loan_index]
    return True


def main():
    """Run the library menu until the user exits."""
    books = {}
    loans = []
    running = True

    while running:
        print("\n=== Library Book Checkout Tracker ===")
        print("1. Add book and Add copies")
        print("2. View catalog")
        print("3. Check out a book")
        print("4. Return a book")
        print("5. View active checkouts")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()
        if choice.isdecimal() and 1 <= int(choice) <= 6:
            choice = str(int(choice))
        else:
            choice = ""

        if choice == "1":
            add_book(books)
        elif choice == "2":
            view_catalog(books)
        elif choice == "3":
            check_out_book(books, loans)
        elif choice == "4":
            return_book(books, loans)
        elif choice == "5":
            view_active_checkouts(loans)
        elif choice == "6":
            print("Thank you for using the Library Book Checkout Tracker!")
            running = False
        else:
            print("Invalid choice. Enter a number from 1 to 6.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped. Thank you for using the Library Book Checkout Tracker.")
