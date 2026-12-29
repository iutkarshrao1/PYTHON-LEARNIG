
books = {}

def add_book():
    book_id = input("Book ID: ")
    if book_id in books:
        print("Book already exists!")
        return

    name = input("Book Name: ")
    author = input("Author: ")

    books[book_id] = {
        "name": name,
        "author": author,
        "issued": False
    }
    print("Book added!")

def view_books():
    for book_id, book in books.items():
        status = "Issued" if book["issued"] else "Available"
        print(book_id, book, status)

def issue_book():
    book_id = input("Book ID: ")
    if book_id in books:
        if not books[book_id]["issued"]:
            books[book_id]["issued"] = True
            print("Book issued!")
        else:
            print("Already issued!")
    else:
        print("Book not found!")

def return_book():
    book_id = input("Book ID: ")
    if book_id in books and books[book_id]["issued"]:
        books[book_id]["issued"] = False
        print("Book returned!")
    else:
        print("Book not found or not issued!")

while True:
    print("\n--- LIBRARY SYSTEM ---")
    print("1. Add Book")
    print("2. View Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        issue_book()
    elif choice == "4":
        return_book()
    elif choice == "5":
        break
    else:
        print("Invalid choice!")
