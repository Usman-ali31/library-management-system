from auth import login
from library import Library

def show_menu():
    print("\n Library Management System")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Add Member")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Search Book")
    print("7. Exit")

def main():
    print("Welcome to Library Management System \n")

    logged_in = login()
    if not logged_in:
        return

    library = Library()

    while True:
        show_menu()
        choice = input("Enter Your choice: ")

        try:
            if choice == "1":

                book_id = input("Book ID: ")
                title = input("Title: ")
                author = input("Author: ")
                copies = int(input("Total Copies: "))
                library.add_book(book_id, title, author, copies)

            elif choice == "2":
                library.display_books()

            elif choice == "3":
                member_id = input("Member ID: ")
                name = input("Member Name: ")
                library.add_member(member_id, name)

            elif choice == "4":
                book_id = input("Book ID: ")
                member_id = input("Member ID: ")
                library.issue_book(book_id, member_id)
 
            elif choice == "5":
                book_id = input("Book ID: ")
                member_id = input("Member ID: ")
                library.return_book(book_id, member_id)
 
            elif choice == "6":
                keyword = input("Enter title/author keyword: ")
                library.search_book(keyword)
            elif choice == "7":
                print("Exiting... Goodbye!")
                break

            else:
                print("Invalid choice, try again.")

        except ValueError:
            print("Invalid input! Please enter correct data type")

        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main() 