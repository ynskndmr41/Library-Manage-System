"""İş mantığı katmanı: tüm iş kuralları burada."""

from datetime import date, timedelta

from loan import Loan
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

    def _find_book(self, books, book_id):
        for book in books:
            if book.book_id == book_id:
                return book
        return None

    def _find_member(self, members, member_id):
        for member in members:
            if member.member_id == member_id:
                return member
        return None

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
    def lend_book(self, member_id, book_id, today=None):
        if today is None:
            today = date.today()

        members = self.fm.load_members()
        books = self.fm.load_books()
        loans = self.fm.load_loans()

        member = self._find_member(members, member_id)
        if member is None:
            raise ValueError("Üye bulunamadı.")
        book = self._find_book(books, book_id)
        if book is None:
            raise ValueError("Kitap bulunamadı.")
        if not book.is_available():
            raise ValueError("Bu kitabın mevcut nüshası yok.")
        
        active_loans = []
        for loan in loans:
            if loan.member_id == member_id and loan.status == "AKTIF":
                active_loans.append(loan)

        if len(active_loans) >= MAX_ACTIVE_LOANS:
            raise ValueError(f"Üyenin en fazla {MAX_ACTIVE_LOANS} aktif ödüncü olabilir.")
        for loan in active_loans:
            if loan.is_overdue(today):
                raise ValueError("Üyenin gecikmiş kitabı var, yeni kitap verilemez.")
            if loan.book_id == book_id:
                raise ValueError("Üye bu kitabın bir nüshasını zaten almış.")
        
        loan_id = self.fm.next_id(self.fm.read_lines(self.fm.LOANS_FILE))
        due_date = today + timedelta(days=LOAN_DAYS)
        new_loan = Loan(loan_id, member_id, book_id,
                        today.isoformat(), due_date.isoformat())
        loans.append(new_loan)
        book.available_copies -= 1

        self.fm.save_loans(loans)
        self.fm.save_books(books)
        return new_loan

    def get_loans(self):
        return self.fm.load_loans()

    def return_book(self, loan_id, today=None):
        if today is None:
            today = date.today()

        loans = self.fm.load_loans()
        books = self.fm.load_books()

        loan = None
        for item in loans:
            if item.loan_id == loan_id:
                loan = item
        if loan is None:
            raise ValueError("Ödünç kaydı bulunamadı.")
        if loan.status != "AKTIF":
            raise ValueError("Bu kitap zaten iade edilmiş.")

        fine = loan.calculate_fine(today, DAILY_FINE)
        loan.return_date = today.isoformat()
        loan.status = "IADE"
        loan.fine = fine

        book = self._find_book(books, loan.book_id)
        if book is not None:
            book.available_copies += 1

        self.fm.save_loans(loans)
        self.fm.save_books(books)
        return loan