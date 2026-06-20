books = []

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        book_name = input("Enter book name: ")
        books.append(book_name)
        print("Book added successfully!")

    elif choice == "2":
        if len(books) == 0:
            print("No books available.")
        else:
            print("\nAvailable Books:")
            for i, book in enumerate(books, start=1):
                print(f"{i}. {book}")

    elif choice == "3":
        search_book = input("Enter book name to search: ")
        if search_book in books:
            print("Book found in the library.")
        else:
            print("Book not found.")

    elif choice == "4":
        delete_book = input("Enter book name to delete: ")
        if delete_book in books:
            books.remove(delete_book)
            print("Book deleted successfully!")
        else:
            print("Book not found.")

    elif choice == "5":
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 5.")