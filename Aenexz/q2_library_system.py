def add_book(catalog, book_id, title, author, year):
    if book_id not in catalog:
        catalog[book_id] = (title, author, year)
        print("Book added successfully.")
    else:
        print("Book already exists.")
def borrow_book(catalog, borrowed_books, book_id):
    if book_id in catalog:
        if book_id not in borrowed_books:
            borrowed_books.append(book_id)
            print("Book borrowed successfully.")
        else:
            print("Book is already borrowed.")
    else:
        print("Book does not exist.")
def return_book(borrowed_books, book_id):
    if book_id in borrowed_books:
        borrowed_books.remove(book_id)
        print("Book returned successfully.")
    else:
        print("Book was not borrowed.")
def register_member(members, member_id):
    members.add(member_id)
    print("Member registered successfully.")
def show_available(catalog, borrowed_books):
    print("\nAvailable Books:")
    found = False
    for book_id in catalog:
        if book_id not in borrowed_books:
            title, author, year = catalog[book_id]
            print(book_id, "-", title, "-", author, "-", year)
            found = True
    if not found:
        print("No books available.")
def main():
    catalog = {}
    borrowed_books = []
    members = set()
    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. Register Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Show Available Books")
        print("6. Show Members")
        print("7. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            book_id = int(input("Enter Book ID: "))
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")
            year = int(input("Enter Publication Year: "))
            add_book(catalog, book_id, title, author, year)
        elif choice == 2:
            member_id = int(input("Enter Member ID: "))
            if member_id in members:
                print("Member already exists.")
            else:
                register_member(members, member_id)
        elif choice == 3:
            book_id = int(input("Enter Book ID to borrow: "))
            borrow_book(catalog, borrowed_books, book_id)
        elif choice == 4:
            book_id = int(input("Enter Book ID to return: "))
            return_book(borrowed_books, book_id)
        elif choice == 5:
            show_available(catalog, borrowed_books)
        elif choice == 6:
            print("Registered Members:", members)
        elif choice == 7:
            print("Thank you for using the Library System!")
            break
        else:
            print("Invalid choice. Please try again.")
main()