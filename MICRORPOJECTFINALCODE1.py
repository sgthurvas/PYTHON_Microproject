books = []
available_books = set()

def add_book():
    book = input("Enter book name: ").strip()

    if book == "":
        print("Book name cannot be empty.")
        return

    if book in books:
        print("Book already exists.")
    else:
        books.append(book)
        available_books.add(book)
        print(f"{book} added successfully.")


def update_book():
    old_name = input("Enter book name to update: ").strip()

    if old_name not in books:
        print("Book not found.")
        return

    new_name = input("Enter new book name: ").strip()

    if new_name == "":
        print("New name cannot be empty.")
        return

    if new_name in books:
        print("Book with this name already exists.")
        return

    index = books.index(old_name)
    books[index] = new_name

    if old_name in available_books:
        available_books.remove(old_name)
        available_books.add(new_name)

    print("Book updated successfully.")


def issue_book():
    book = input("Enter book name to issue: ").strip()

    if book not in books:
        print("Book not found.")
        return

    if book not in available_books:
        print("Book is already issued.")
    else:
        available_books.remove(book)
        print(f"{book} has been issued.")


def return_book():
    book = input("Enter book name to return: ").strip()

    if book not in books:
        print("Book does not belong to this library.")
        return

    if book in available_books:
        print("Book is already available.")
    else:
        available_books.add(book)
        print(f"{book} has been returned.")


def display_books():
    if not books:
        print("No books in library.")
        return

    print("\nAll Books:")
    for book in books:
        status = "Available" if book in available_books else "Issued"
        print(f"- {book} ({status})")


# Main Program Loop
while True:
    print("\n--- Library Menu ---")
    print("1. Add Book")
    print("2. Update Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Display Books")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ").strip()

    if not choice.isdigit():
        print("Please enter a valid number.")
        continue

    choice = int(choice)

    if choice == 1:
        add_book()
    elif choice == 2:
        update_book()
    elif choice == 3:
        issue_book()
    elif choice == 4:
        return_book()
    elif choice == 5:
        display_books()
    elif choice == 6:
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Try again.")