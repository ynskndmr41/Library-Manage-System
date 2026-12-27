"""İş mantığı katmanı: tüm iş kuralları burada."""

from models import Book, Member

MAX_ACTIVE_LOANS = 3
LOAN_DAYS = 14
DAILY_FINE = 2.0


class LibraryService:
    def __init__(self, file_manager):
        self.fm = file_manager

    def _check_text(self, *fields):
        for field in fields:
            if "|" in field:
                raise ValueError("Alanlarda | karakteri kullanılamaz.")

    # ===== Kitap / Üye işlemleri =====
    def add_book(self, title, author, isbn, category, copies):
        title = title.strip()
        if not title:
            raise ValueError("Kitap adı boş olamaz.")
        if copies < 1:
            raise ValueError("Nüsha sayısı en az 1 olmalı.")
        self._check_text(title, author, isbn, category)

        books = self.fm.load_books()
        book_id = self.fm.next_id(self.fm.read_lines(self.fm.BOOKS_FILE))
        book = Book(book_id, title, author, isbn, category, copies, copies)
        books.append(book)
        self.fm.save_books(books)
        return book

    def get_books(self):
        return self.fm.load_books()

    def search_books(self, keyword):
        keyword = keyword.strip().lower()
        result = []
        for book in self.fm.load_books():
            text = " ".join([book.title, book.author, book.category, book.isbn])
            if keyword in text.lower():
                result.append(book)
        return result

    def add_member(self, full_name, phone):
        full_name = full_name.strip()
        if not full_name:
            raise ValueError("Ad soyad boş olamaz.")
        self._check_text(full_name, phone)

        members = self.fm.load_members()
        member_id = self.fm.next_id(self.fm.read_lines(self.fm.MEMBERS_FILE))
        member = Member(member_id, full_name, phone)
        members.append(member)
        self.fm.save_members(members)
        return member

    def get_members(self):
        return self.fm.load_members()

    # ===== Ödünç / İade işlemleri =====
    def lend_book(self, member_id, book_id):
        pass

    def get_loans(self):
        pass

    def return_book(self, loan_id):
        pass