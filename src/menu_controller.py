"""Kullanıcı arayüzü katmanı: menü, girdi alma, ekrana yazdırma."""


class MenuController:
    def __init__(self, service):
        self.service = service

    def run(self): pass
    def show_menu(self): pass

    # ===== Kitap / Üye ekranları (Rabia) =====
    def handle_add_book(self): pass
    def handle_list_books(self): pass
    def handle_search_books(self): pass
    def handle_add_member(self): pass
    def handle_list_members(self): pass

    # ===== Ödünç / İade ekranları (Yunus) =====
    def handle_lend_book(self): pass
    def handle_list_loans(self): pass
    def handle_return_book(self): pass
