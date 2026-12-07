# Program Name : Library Book Checkout Tracker
# Course       : CPET 140 / CPT 111 - Computer Programming I
# Purpose      : Track books, borrowers, borrowed dates, returns, and due dates.
# Author(s)    : Heaven Aquino, John Loyd Mayao, Lawrence Valdez
# Date         : December 7, 2026
# How to run   : python Aquino_Mayao_Valdez_FinalProject.py

# Import date to compare a due date with today's date.
from datetime import date


def get_positive_number(prompt):
    """Ask for a positive whole number and return it."""
    # Feature: check quantity and copy-number input.
    # Keep asking until the user enters a number greater than zero.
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

    # Send the valid number back to the function that called this one.
    return number


def is_valid_date(date_text):
    """Check a date entered in YYYY-MM-DD format."""
    # Feature: validate the due date before a checkout is saved.
    # A valid date must have exactly three parts: year, month, and day.
    parts = date_text.split("-")
    if len(parts) != 3 or len(parts[0]) != 4 or len(parts[1]) != 2 or len(parts[2]) != 2:
        return False

    # Only digits are accepted in each date part.
    if not parts[0].isdecimal() or not parts[1].isdecimal() or not parts[2].isdecimal():
        return False

    year = int(parts[0])
    month = int(parts[1])
    day = int(parts[2])

    # Years must be positive and months must be between 1 and 12.
    if year < 1 or month < 1 or month > 12:
        return False

    # Store the number of days in each month before checking the day.
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    # Leap years divide by 400, or by 4 but not by 100.
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        days_in_month[1] = 29

    # The entered day must exist in the selected month.
    return 1 <= day <= days_in_month[month - 1]


def is_overdue(due_date_text):
    """Check whether a due date is before today."""
    date_parts = due_date_text.split("-")
    year = int(date_parts[0])
    month = int(date_parts[1])
    day = int(date_parts[2])

    due_date = date(year, month, day)
    today = date.today()
    return due_date < today


def get_due_date():
    """Ask for a valid due date in YYYY-MM-DD format."""
    # Feature: collect a valid due date from the user.
    # Repeat until the user enters a real calendar date.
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
    # Feature: let the user choose a numbered book from a list.
    # Build a list of the books that can be shown to the user.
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

    # Number each available choice for easy selection.
    print("\nChoose a book:")
    number = 1
    for key in book_keys:
        book = books[key]
        title = book["title"]
        available = book["available"]
        total = book["total"]
        print(f"{number}. {title} ({available} of {total} available)")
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
    # Feature: add a new title or add copies to an existing title.
    # Read and validate the book title from the user.
    title = input("Book title: ").strip()
    if title == "":
        print("Book title cannot be blank.")
        return False

    quantity = get_positive_number("Number of copies to add: ")
    # Lowercase keys make titles such as "Dune" and "dune" match.
    key = title.lower()

    # Increase the counts if this title is already in the catalog.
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
    # Feature: show the full book catalog and copy totals.
    # Show a heading so the output is easy to identify.
    print("\n--- Library Catalog ---")
    if len(books) == 0:
        print("The catalog is empty.")
        return 0

    count = 0
    # Print the available, checked-out, and total counts for every book.
    for key in books:
        book = books[key]
        title = book["title"]
        available = book["available"]
        checked_out = book["total"] - available
        total = book["total"]
        print(f"{title}: {available} available, {checked_out} checked out, {total} total")
        count += 1

    return count


def check_out_book(books, loans):
    """Check out an available copy and record its borrower and dates."""
    # Feature: give a copy to a borrower and reduce the available count.
    # Do not allow a checkout until at least one book exists.
    if len(books) == 0:
        print("Add a book to the catalog before checking one out.")
        return False

    selected_key = choose_book(books, True)
    if selected_key == "":
        print("Checkout cancelled.")
        return False

    # Save the borrower and checkout dates along with the selected book.
    borrower = input("Borrower's name: ").strip()
    if borrower == "":
        print("Borrower's name cannot be blank.")
        return False

    due_date = get_due_date()
    title = books[selected_key]["title"]
    borrowed_date = date.today().isoformat()
    loans.append({
        "book_key": selected_key,
        "book_title": title,
        "borrower": borrower,
        "borrowed_date": borrowed_date,
        "due_date": due_date,
    })
    books[selected_key]["available"] -= 1
    print(
        f"{title} checked out to {borrower}. "
        f"Borrowed: {borrowed_date} | Due: {due_date}."
    )
    return True


def choose_loan(loans):
    """Display active loans and return the chosen loan index, or -1 to cancel."""
    # Feature: let the user choose which checkout to return.
    # If no books are checked out, there is nothing to select.
    if len(loans) == 0:
        print("There are no books currently checked out.")
        return -1

    print("\nChoose a checkout to return:")
    # Display every active checkout with its borrower and due date.
    number = 1
    for loan in loans:
        title = loan["book_title"]
        borrower = loan["borrower"]
        borrowed_date = loan["borrowed_date"]
        due_date = loan["due_date"]
        print(f"{number}. {title} | {borrower} | Borrowed: {borrowed_date} | Due: {due_date}")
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
    # Feature: list every active checkout and due date.
    # Show a heading for the list of active checkouts.
    print("\n--- Active Checkouts ---")
    if len(loans) == 0:
        print("There are no books currently checked out.")
        return 0

    number = 1
    # Print each checkout with a number the user can recognize.
    for loan in loans:
        print(
            f"{number}. {loan['book_title']} | "
            f"Borrower: {loan['borrower']} | "
            f"Borrowed: {loan['borrowed_date']} | "
            f"Due: {loan['due_date']}"
        )
        number += 1

    return len(loans)


def return_book(books, loans):
    """Return a selected book and restore one available copy."""
    # Feature: return a borrowed book and add one copy back to the catalog.
    # Let the user choose which checked-out book is being returned.
    loan_index = choose_loan(loans)
    if loan_index == -1:
        print("Return cancelled.")
        return False

    loan = loans[loan_index]
    # Add the returned copy back to the catalog and remove the active loan.
    books[loan["book_key"]]["available"] += 1
    print(f"{loan['book_title']} returned by {loan['borrower']}.")
    if is_overdue(loan["due_date"]):
        print("Note: This book was returned late.")
    else:
        print("Returned on time.")
    del loans[loan_index]
    return True


def main():
    """Run the library menu until the user exits."""
    # Main feature: keep the program running and connect all menu choices.
    # Create empty storage for the catalog and active checkouts.
    books = {}
    loans = []
    running = True

    # Keep showing menu choices until the user selects Exit.
    while running:
        # Feature menu: display all operations the user can select.
        print("\n=== Library Book Checkout Tracker ===")
        print("1. Add book and Add copies")
        print("2. View catalog")
        print("3. Check out a book")
        print("4. Return a book")
        print("5. View active checkouts")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        # Run only the function for the menu choice entered by the user.
        if choice == "1":
            # Menu feature: add a book or more copies.
            add_book(books)
        elif choice == "2":
            # Menu feature: view catalog totals.
            view_catalog(books)
        elif choice == "3":
            # Menu feature: check out an available copy.
            check_out_book(books, loans)
        elif choice == "4":
            # Menu feature: return a borrowed copy.
            return_book(books, loans)
        elif choice == "5":
            # Menu feature: view active borrowers and due dates.
            view_active_checkouts(loans)
        elif choice == "6":
            # Menu feature: end the program.
            print("Thank you for using the Library Book Checkout Tracker!")
            running = False
        else:
            print("Invalid choice. Enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
