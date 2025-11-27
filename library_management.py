class Book:
    def __init__(self, author, title, B_id, status=True):
        self.author = author
        self.title = title
        self.bookid = B_id
        self.status = status  # True = available
class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.return_book = []     # borrowed_books


class Library:
    def __init__(self, books, members):
        self.books = books        # list of Book objects
        self.members = members    # list of Member objects

     # BOOK METHODS
    def add_book(self, author, title, B_id):
        book_rec = Book(author, title, B_id)
        self.books.append(book_rec)

    def display_book(self, book_obj):
        print(f"Book Name: {book_obj.title}")
        print(f"Author: {book_obj.author}")
        print(f"Book id: {book_obj.bookid}")
        print(f"Available: {book_obj.status}")
        print()

    def search_book(self, book_id):
        for b in self.books:
            if b.bookid == book_id:
                return b
        return None

# ADDED MEMBER
    def add_member(self, member_id, name):
        new_mem = Member(member_id, name)
        self.members.append(new_mem)

    def display_member(self, member_obj):
        print(f"Member id: {member_obj.member_id}")
        print(f"Name: {member_obj.name}")
        print()

    def search_member(self, member_id):
        for m in self.members:
            if m.member_id == member_id:
                return m
        return None

# BORROW BOOK
    def borrow_book(self, member_id, book_id):
        mem = self.search_member(member_id)
        book = self.search_book(book_id)

    def return_book(self, member_id, book_id):
        pass


B_data = []
M_data = []

lib = Library(B_data, M_data)
def Book_main():
    print("1 for add book")
    print("2 for display book")
    print("3 for search book")
    print("4 for add member")
    print("5 for display member")
    print("6 for search member")
    print("7 for borrow book")
    print("8 for return book")
    print("9 for exit")

    command = int(input("enter your choice: "))
    if command == 1:
        Author = input("enter the author name: ")
        Title = input("enter the book title: ")
        Book_id = input("enter the book id: ")
        lib.add_book(Author, Title, Book_id)
        print("Book added successfully")
        Book_main()
    elif command == 2:
        if len(B_data) == 0:
            print("No books available.")
        else:
            for b in B_data:
                lib.display_book(b)
        Book_main()
    elif command == 3:
        Book_main()
    elif command == 4:
        mid = input("enter member id: ")
        name = input("enter member name: ")
        lib.add_member(mid, name)
        print("Member added successfully")
        Book_main()
    elif command == 5:
        Book_main()
    elif command == 6:
        mid = input("enter member id: ")
        result = lib.search_member(mid)
        if result:
            lib.display_member(result)
        else:
            print("Member not found.")
        Book_main()
    elif command == 7:
        Book_main()
    elif command == 8:
        
        Book_main()
    elif command == 9:
        print("exit hogya ")

    else:
        print("Invalid choice")
        Book_main()


if __name__ == "__main__":
    Book_main()
