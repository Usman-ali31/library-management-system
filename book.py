class Book :
    def __init__(self ,book_id,title,author,total_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies
    def to_dict(self):
        return{
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "total_copies": self.total_copies,
            "available_copies": self.available_copies
        }
    @staticmethod
    def from_dict(data):
        book = Book(data["book_id"], data["title"], data["author"], data["total_copies"])
        book.available_copies = data["available_copies"]
        return book

    def __str__(self):
        return f"[{self.book_id}] {self.title} by {self.author} - Available: {self.available_copies}/{self.total_copies}"


# if __name__ == "__main__":
#     b = Book("B001", "Python Basics", "John Doe", 3)
# print(b)
# print(b.to_dict())