# Library Book Checkout Tracker

**Course:** CPET 140 / CPT 111 – Computer Programming I  
**Program file:** `Aquino_Mayao_Valdez_FinalProject.py`  
**Author(s):** Heaven Aquino, John Loyd Mayao, Lawrence Valdez  
**Date:** December 9, 2026  

---

## 1. Project Overview

The Library Book Checkout Tracker is a command-line Python application designed to help a small library manage its book catalog, copy availability, borrowers, and due dates. Users can add books or copies, view the catalog, check out and return books, and review active checkouts.

Libraries may find it difficult to monitor available copies, record who borrowed each book, and keep track of return dates manually. This program organizes those records and updates the available copy count whenever a book is checked out or returned. It uses terminal input and output through input() and print().

All book and checkout information is stored in memory while the program runs. It is not saved to a file or database, so the information is cleared when the program exits. Due dates must be valid calendar dates in YYYY-MM-DD format. Each checkout records the borrowed date (the computer's current date) and the due date. When a book is returned, the program compares its due date with today's date and reports whether the book was returned late or on time. A book due today is not considered late. The active checkouts list displays borrowed and due dates but does not mark overdue books.

**How to run:** Open a terminal in the folder containing the program and run:

```text
python Aquino_Mayao_Valdez_FinalProject.py
```

Choose menu option 6 to exit normally. Ctrl+C and Ctrl+Z are not handled by the program.

## 2. Menu and Main Features

| Option | Action |
|---|---|
| 1 | Add a book and Add copies of an existing title |
| 2 | View the catalog and copy counts |
| 3 | Check out an available book |
| 4 | Return a checked-out book and show whether it was returned late or on time |
| 5 | View active checkouts and borrowed and due dates |
| 6 | Exit |

When a title is already in the catalog, the program matches it without regard to capitalization and increases its total and available copy counts. New titles start with all copies available.

During checkout, the user selects an available title, enters the borrower's name, and supplies a due date. The program records the current date as the borrowed date, records the due date, and reduces the available count by one. If there are no available books, checkout cannot proceed. During a return, the user selects an active checkout; the selection display includes its borrowed and due dates. The program removes that checkout, restores one copy to the catalog's available count, and compares the due date with today's date. It then prints "Note: This book was returned late." if today is after the due date, or "Returned on time." otherwise. Entering 0 at a book or checkout selection cancels that operation.

## 3. Function Descriptions

| Function | Purpose |
|---|---|
| `get_positive_number(prompt)` | Repeats until a positive whole number is entered, then returns it. |
| `is_valid_date(date_text)` | Checks the date format, year, month, day, month length, and leap-year rule; returns True or False. |
| `is_overdue(due_date_text)` | Converts the due date into a date object and compares it with today's date using the `date` class from the `datetime` module; returns True if the due date is before today, otherwise False. |
| `get_due_date()` | Repeats until a valid date in YYYY-MM-DD format is entered, then returns the date string. |
| `choose_book(books, available_only)` | Displays catalog titles, optionally showing only titles with available copies; returns the selected title key or an empty string if cancelled or no eligible titles are available. |
| `add_book(books)` | Adds a title or increases the copies of an existing title; returns whether the addition succeeded. |
| `view_catalog(books)` | Displays each title's available, checked-out, and total copies; returns the number of titles displayed. |
| `check_out_book(books, loans)` | Validates a checkout, records the borrower, current borrowed date, and due date, reduces availability, and returns whether checkout succeeded. |
| `choose_loan(loans)` | Displays active checkouts with their borrowed and due dates and returns the selected loan's list index, or -1 if cancelled or no active checkouts exist. |
| `view_active_checkouts(loans)` | Displays active borrowers with borrowed and due dates; returns the number of checkouts displayed. |
| `return_book(books, loans)` | Removes the selected checkout, restores one available copy, uses `is_overdue()` to display whether the book was returned late or on time, and returns whether the return succeeded. |
| `main()` | Creates the in-memory catalog and checkout list, runs the menu, and calls the appropriate functions until the user exits. |

## 4. Data Organization and Programming Concepts

The books dictionary uses each lowercase book title as a key. Each value is another dictionary containing the display title, total number of copies, and number of available copies. Lowercase keys make titles such as Dune and dune refer to the same catalog entry.

The loans list stores one dictionary for each active checkout. A loan record contains the book key, display title, borrower's name, borrowed date, and due date. The borrowed date is the date the checkout is made, recorded in YYYY-MM-DD format. The book key connects each checkout to its catalog entry so a return can update the correct available-copy count. The stored due date is used at return time to decide whether the book is late. Both data structures exist only for the current program session.

The program demonstrates these introductory programming concepts:

- **Variables and data types:** Strings store titles, names, dates, and menu input; integers store copy counts and selection numbers; booleans control validation and menu loops. Dictionaries and a list organize the catalog and checkout records.
- **Type conversion and operators:** int() converts validated number input. Arithmetic operators update copy counts. Comparison and logical operators check menu choices, quantities, calendar-date conditions, and whether today's date is after a due date.
- **Input and output:** input() collects menu selections and book details. print() and formatted strings display the menu, catalog, checkout details, late or on-time return messages, and validation messages.
- **Selection and repetition:** if, elif, and else statements process choices, validation, and the late or on-time decision. while loops repeat the menu and invalid-input prompts. for loops display books and active checkouts.
- **Functions:** The program separates input validation, book selection, catalog management, checkout, return, overdue checking, and display work into functions that use parameters and return values.
- **Modules:** The `date` class from Python's built-in `datetime` module provides today's date and allows two dates to be compared.
- **Input validation:** The program rejects blank titles and borrower names, non-positive or non-integer copy quantities, invalid menu and selection numbers, and impossible or incorrectly formatted dates. The date checker accounts for leap years: years divisible by 400 are leap years, as are years divisible by 4 but not by 100.

## 5. Sample Run

The following sample run presents the terminal interactions shown in the screenshots. It demonstrates adding books, viewing the catalog, checking out books, handling invalid input, viewing active checkouts, returning a book, and exiting the program.

**Figure 1. Running the Program and Adding a Book**

```text
=== Library Book Checkout Tracker ===
1. Add book and Add copies
2. View catalog
3. Check out a book
4. Return a book
5. View active checkouts
6. Exit
Choose an option (1-6): 1
Book title: The Little Prince
Number of copies to add: 2
Added The Little Prince to the catalog.
```

**Figure 2. Viewing the Catalog**

```text
=== Library Book Checkout Tracker ===
1. Add book and Add copies
2. View catalog
3. Check out a book
4. Return a book
5. View active checkouts
6. Exit
Choose an option (1-6): 2

--- Library Catalog ---
The Little Prince: 2 available, 0 checked out, 2 total
```

**Figure 3. Checking Out a Book**

```text
=== Library Book Checkout Tracker ===
1. Add book and Add copies
2. View catalog
3. Check out a book
4. Return a book
5. View active checkouts
6. Exit
Choose an option (1-6): 3

Choose a book:
1. The Little Prince (2 of 2 available)
0. Cancel
Book number: 1
Borrower's name: Alex
Due date (YYYY-MM-DD): 2026-12-15
The Little Prince checked out to Alex. Borrowed: 2026-12-07 | Due: 2026-12-15.
```

**Figure 4. Invalid Input Handling and Checking Out Another Book**

```text
=== Library Book Checkout Tracker ===
1. Add book and Add copies
2. View catalog
3. Check out a book
4. Return a book
5. View active checkouts
6. Exit
Choose an option (1-6): abc
Invalid choice. Enter a number from 1 to 6.

=== Library Book Checkout Tracker ===
1. Add book and Add copies
2. View catalog
3. Check out a book
4. Return a book
5. View active checkouts
6. Exit
Choose an option (1-6): 1
Book title: The Little Prince
Number of copies to add: 1
Added 1 copy of The Little Prince.

=== Library Book Checkout Tracker ===
1. Add book and Add copies
2. View catalog
3. Check out a book
4. Return a book
5. View active checkouts
6. Exit
Choose an option (1-6): 1
Book title: Dune
Number of copies to add: -5
Enter a whole number.
Number of copies to add: 0
Enter a number greater than zero.
Number of copies to add: 1
Added Dune to the catalog.

=== Library Book Checkout Tracker ===
1. Add book and Add copies
2. View catalog
3. Check out a book
4. Return a book
5. View active checkouts
6. Exit
Choose an option (1-6): 3

Choose a book:
1. The Little Prince (2 of 3 available)
2. Dune (1 of 1 available)
0. Cancel
Book number: 2
Borrower's name: Sam
Due date (YYYY-MM-DD): 2026-02-30
Enter a valid calendar date in YYYY-MM-DD format.
Due date (YYYY-MM-DD): 2026-12-20
Dune checked out to Sam. Borrowed: 2026-12-07 | Due: 2026-12-20.
```

**Figure 5. Viewing Active Checkouts**

```text
=== Library Book Checkout Tracker ===
1. Add book and Add copies
2. View catalog
3. Check out a book
4. Return a book
5. View active checkouts
6. Exit
Choose an option (1-6): 5

--- Active Checkouts ---
1. The Little Prince | Borrower: Alex | Borrowed: 2026-12-07 | Due: 2026-12-15
2. Dune | Borrower: Sam | Borrowed: 2026-12-07 | Due: 2026-12-20
```

**Figure 6. Returning a Book (On Time)**

```text
=== Library Book Checkout Tracker ===
1. Add book and Add copies
2. View catalog
3. Check out a book
4. Return a book
5. View active checkouts
6. Exit
Choose an option (1-6): 4

Choose a checkout to return:
1. The Little Prince | Alex | Borrowed: 2026-12-07 | Due: 2026-12-15
2. Dune | Sam | Borrowed: 2026-12-07 | Due: 2026-12-20
0. Cancel
Checkout number: 1
The Little Prince returned by Alex.
Returned on time.
```

**Figure 7. Exiting the Program**

```text
=== Library Book Checkout Tracker ===
1. Add book and Add copies
2. View catalog
3. Check out a book
4. Return a book
5. View active checkouts
6. Exit
Choose an option (1-6): 6
Thank you for using the Library Book Checkout Tracker!
```

The sample run demonstrates that invalid menu entries, non-positive quantities, and impossible calendar dates are rejected. The program requests valid input before continuing. After Figure 3's checkout, Figure 4 shows adding one more copy of The Little Prince; this restocking operation increases its total to three copies and leaves two available before the next checkout. In Figure 6, the book is returned before its due date, so the program reports "Returned on time." If a book is returned after its due date, the program instead prints "Note: This book was returned late."

## 6. Originality Statement and AI Assistance Disclosure

We reviewed, tested, and understand the submitted program and documentation. Each group member is prepared to explain the program's functions, logic, and operation.

**AI assistance disclosure:** Our group selected the project, supplied the requirements and finalized the program, using a starter program and documentation generated with GitHub Copilot. We also used Claude, an AI assistant made by Anthropic, to review the code and documentation. Following that review, our group updated the code, including adding inline comments. Claude also suggested documentation revisions, helped format the documentation and prepared presentation materials, including a code explanation guide.

**Signatures:**

| Name | Signature |
|---|---|
| Heaven Aquino | ____________________ |
| John Loyd Mayao | ____________________ |
| Lawrence Valdez | ____________________ |

**Date signed:** ____________________