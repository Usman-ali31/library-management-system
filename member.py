from datetime import date

class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name

        self.issued_books = []

    def issue_book(self, book_id):
        record = {
            "book_id": book_id,
            "issue_date": str(date.today())
        }
        self.issued_books.append(record)

    def return_book(self, book_id):
        for record in self.issued_books:
            if record["book_id"] == book_id:
                self.issued_books.remove(record)
                return record
        return None

    def to_dict(self):
        return{
            "member_id": self.member_id,
            "name": self.name,
            "issued_books": self.issued_books
        }

    @staticmethod
    def from_dict(data):
        member = Member(data["member_id"], data["name"])
        member.issued_books = data["issued_books"]
        return member

    def __str__(self):
        return f"[{self.member_id}] {self.name} - Issued: {len(self.issued_books)} book(s)"


# if __name__ == "__main__":
#     m = Member("M001", "Usman Ali")
#     m.issue_book("B001")
#     print(m)
#     print(m.to_dict())