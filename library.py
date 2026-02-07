books = ["Python", "Java", "C", "C++"]

while True:
    print("\nLibrary Menu")
    print("1. View Books")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        print("Available Books:", books)

    elif choice == 2:
        book = input("Enter book name: ")
        if book in books:
            books.remove(book)
            print("Book issued")
        else:
            print("Book not available")

    elif choice == 3:
        book = input("Enter book name: ")
        books.append(book)
        print("Book returned")

    elif choice == 4:
        print("Exit")
        break

    else:
        print("Invalid choice")

