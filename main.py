from library import Library

lib = Library()

print("PROGRAM STARTED")

while True:
    print("\n=== LIBRARY SYSTEM ===")
    print("1. Add book")
    print("2. Show books")
    print("3. Exit")
    print("4. Delete book")
    print("5. Mark as read")

    choice = input("Choose: ")

    if choice == "1":
        title = input("Title: ")
        author = input("Author: ")
        lib.add_book(title, author)
        print("Added!")

    elif choice == "2":
        books = lib.show_books()
        if not books:
            print("No books")
        else:
            for i, b in enumerate(books):
                status = "READ" if b.read else "NOT READ"
                print(f"{i}. {b.title} by {b.author} [{status}]")

    elif choice == "3":
        break

    elif choice == "4":
        try:
            i = int(input("Index: "))
            lib.delete_book(i)
            print("Deleted!")
        except:
            print("Invalid index")

    elif choice == "5":
        try:
            i = int(input("Index: "))
            lib.mark_read(i)
            print("Marked as read!")
        except:
            print("Invalid index")

    else:
        print("Wrong input")