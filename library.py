from datetime import date, datetime
from book import Book
from file_handler import save_books, load_books, save_members, load_members
from logger import log_info,log_error,log_warning
FINE_PER_DAY = 10
ALLOWED_DAYS = 14

class Library:
    def __init__(self):
        self.books = load_books()
        self.members = load_members()

    def add_book(self, book_id, title, author, total_copies):
        try:
            if book_id in self.books:
                print("Books ID already exists!")
                log_warning(f"Tried to add duplicate book_id:{book_id}")
                return
            new_book = Book(book_id, title, author, total_copies)
            self.books[book_id] = new_book
            save_books(self.books)
            print(f"Book '{title}' added successfully.")
            log_info(f"book added: {book_id} - {title} ")

        except Exception as e:
            print(f"Error adding books: {e}")
            log_error(f"Error in add_book: {e}")

    def display_books(self):
        if not self.books:
            print("No books available.")
            return
        for book in self.books.values():
            print(book)

    def add_member(self, member_id, name):
        from member import Member
        if member_id in self.members:
            print("Memeber ID already exists!")
            return
        self.members[member_id] = Member(member_id, name)
        save_members(self.members)
        print(f"Member '{name}' added successfully.")
        log_info(f"Member added: {member_id} - {name}")

    def issue_book(self, book_id, member_id):
        try:
            if book_id not in self.books:
                raise ValueError("Books no found.")
            if member_id not in self.members:
                raise ValueError("Member not found.")

            book = self.books[book_id]
            if book.available_copies <= 0:
                print("No copies available for this book.")
                log_warning(f"Issue failed - no copies avaailable: {book_id}")
                return

            member = self.members[member_id]
            member.issue_book(book_id)
            book.available_copies -= 1

            save_books(self.books)
            save_members(self.members)

            print(f"Book '{book.title}' issued to {member_id}")
            log_info(f"Book '{book_id}' issued to member {member_id}")

        except ValueError as ve:
            print(f"Error: {ve}")
            log_error(f"Issue error: {ve}")

        except Exception as e:
            print(f"Unexpected error: {e}")
            log_error(f"Unexpected issue error: {e}")

    def return_book(self, book_id, member_id):
        try:
            if book_id not in self.books or member_id not in self.members:
                raise ValueError("Invalid book or member id.")

            member = self.members[member_id]
            record = member.return_book(book_id)

            if record is None:
                print("This member has not issued this book.")
                return

            book = self.books[book_id]
            book.available_copies += 1

            fine = self.calculate_fine(record["issue_date"])
            if fine > 0:
                print(f"Book returned. Fine due: Rs. {fine}")
                log_info(f"Book {book_id} returned late by member {member_id}, fine: {fine}")

            else:
                print("Book returned. No fine.")
                log_info(f"Book {book_id} returned on time by member {member_id}")

            save_books(self.books)
            save_members(self.members)

        except ValueError as ve:
            print(f"Error: {ve}")
            log_error(f"Return error:  {ve}")

        except Exception as e:
            print(f"Unexpected error: {e}")
            log_error(f"Unexpected return error: {e}")


    def calculate_fine(self, issue_date_str):
        issue_date = datetime.strptime(issue_date_str, "%Y-%m-%d").date()
        days_passed = (date.today() - issue_date).days

        if days_passed > ALLOWED_DAYS:
            late_days = days_passed - ALLOWED_DAYS
            return late_days * FINE_PER_DAY
        return 0


    def search_book(self, keyword):
        keyword = keyword.lower()
        results = [
            book for book in self.books.values()
            if keyword in book.title.lower() or keyword in book.author.lower()
        ]

        if not results:
            print("No matching books found.")

        else:
            for book in results:
                print(book)
        return results
    