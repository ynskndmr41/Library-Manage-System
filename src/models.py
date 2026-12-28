class Book:
    def __init__(self, book_id: int, title: str, author: str, isbn: str):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed=False
    
    def_str_(self):
        status="Ödünç Verildi" if self.is_borrowed else "Mevcut"
        return f"[{self.book_id}] {self.title} -  {self.author} ({status})"

class Member:
    def __init__(self, member_id: int, name: str, email: str):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.borrowed_books=[]

    def borrow_book(self, book: Book):
        if not book.is_borrowed:
            book.is_borrowed = True
            self.borrowed_books.append(book)
            return True
        return False

    def return_book(self, book: Book):
        if book in self.borrowed_books:
            book.is_borrowed = False
            self.borrowed_books.remove(book)
            return True
        return False

    def __str__(self):
        return f"Üye [{self.member_id}]: {self.name} (Ödünç Kitap Sayisi: {len(self.borrowed_books))"