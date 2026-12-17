"""İş mantığı katmanı: tüm iş kuralları burada."""

MAX_ACTIVE_LOANS = 3
LOAN_DAYS = 14
DAILY_FINE = 2.0


class LibraryService:
    def __init__(self, file_manager):
        self.fm = file_manager

    # ===== Kitap / Üye işlemleri (Rabia) =====
    def add_book(self): pass
    def list_books(self): pass
    def search_books(self): pass
    def add_member(self): pass
    def list_members(self): pass

    # ===== Ödünç / İade işlemleri (Yunus) =====
    def lend_book(self): pass
    def list_loans(self): pass
    def return_book(self): pass
