import json
import os

BOOKS_FILE = "data/books.json"
MEMBERS_FILE = "data/members.json"

def ensure_data_folder():
    if not os.path.exists("data"):
        os.makedirs("data")


def save_books(books_dict):
    ensure_data_folder()
    data = {book_id: book.to_dict() for book_id, book in books_dict.items()}
    try:
        with open(BOOKS_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except IOError as e:
        print(f"Error saving books: {e}")

def load_books():
    from book import Book

    ensure_data_folder()
    if not os.path.exists(BOOKS_FILE):
        return{}

    try:
        with open (BOOKS_FILE, "r") as f:
            raw_data = json.load(f)
        return{book_id: Book.from_dict(info) for book_id, info in raw_data.items()}
    except (IOError, json.JSONDecodeError) as e:
        print(f"Error loading books: {e}")
        return{}

def save_members(members_dict):
    ensure_data_folder()
    data = {mid: member.to_dict() for mid, member in members_dict.items()}
    try:
        with open(MEMBERS_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except IOError as e:
        print(f"Error saving members: {e}")

def load_members():
    from member import Member

    ensure_data_folder()
    if not os.path.exists(MEMBERS_FILE):
        return{}

    try:
        with open(MEMBERS_FILE, "r") as f:
            raw_data = json.load(f)
        return{mid: Member.from_dict(info) for mid, info in raw_data.items()}

    except (IOError, json.JSONDecodeError) as e:
        print(f"Error loading members: {e}")
        return{}