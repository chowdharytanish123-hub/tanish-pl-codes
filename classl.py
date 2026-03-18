class Library:
    def __init__(self, book_name, author, availability_status = True):
        self.book_name = book_name
        self.author = author
        self.available = True

    def check_out(self):
        if self.available:
            self.available = False
            print(f"'{self.book_name}' has been checked out.")
        else:
            print(f"'{self.book_name}' is already checked out.")

    def return_book(self):
        if not self.available:
            self.available = True
            print(f"'{self.book_name}' has been returned.")
        else:
            print(f"'{self.book_name}' was not checked out.")

    def display_status(self):
        status = "Available" if self.available else "Not Available"
        print(f"Book: {self.book_name}")
        print(f"Author: {self.author}")
        print(f"Status: {status}")
      
# Code Execution
book1 = Library("Python Programming", "Guido van Rossum")
book2 = Library("Data Structures", "Mark Allen Weiss")

book1.display_status()
book1.check_out()
book1.return_book()

book2.display_status()
book2.check_out()
book2.return_book()