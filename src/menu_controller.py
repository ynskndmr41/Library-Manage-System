class MenuController:
    def __init__(self,service):
        self.service = service

    def show_menu(self):
        print("\n===== KÜTÜPHANE YÖNETİM SİSTEMİ =====")
        print("1. Kitap Ekle")
        print("2. Kitap Listele")
        print("3. Kitap Ara")
        print("4. Üye Ekle")
        print("5. Üye Listele")
        print("6. Ödünç Ver")
        print("7. Ödünçleri Listele")
        print("8. İade Al")
        print("9. Çıkış")

    def run(self):
        while True:
            self.show_menu()
            choice = input("Seçiminiz: ").strip()
            print()
            if choice == "1":
                self.add_book()
            elif choice == "2":
                self.list_books()
            elif choice == "3":
                self.search_book()
            elif choice == "4":
                self.add_member()
            elif choice == "5":
                self.list_members()
            elif choice == "6":
                self.lend_book()
            elif choice == "7":
                self.list_loans()
            elif choice == "8":
                self.return_book()
            elif choice == "9":
                print("Çıkış yapılıyor. İyi günler!")
                break
            else:
                print("Geçersiz seçim, lütfen 1-9 arasında bir sayı girin.")

    # ==== Kitap / Üye Kısımı (Rabia) ====
    def add_book(self):
        print("Bu özellik henüz yapılmadı.")

    def list_books(self):
        print("Bu özellik henüz yapılmadı.")

    def search_book(self):
        print("Bu özellik henüz yapılmadı.")

    def add_member(self):
        print("Bu özellik henüz yapılmadı.")

    def list_members(self):
        print("Bu özellik henüz yapılmadı.")

    # ===== Ödünç / İade (Yunus) =====
    def lend_book(self):
        print("--- Ödünç Ver ---")
        try:
            member_id = int(input("Üye ID: "))
            book_id = int(input("Kitap ID: "))
        except ValueError:
            print("Hata: ID sayı olmalıdır.")
            return
        
        try:
            loan = self.service.lend_book(member_id, book_id)
        except ValueError as e:
            print(f"Hata: {e}")
            return
        
        print(f"Kitap ödünç verildi. Teslim tarihi: {loan.due_date}")

    def list_loans(self):
        print("Bu özellik henüz yapılmadı.")

    def return_book(self):
        print("Bu özellik henüz yapılmadı.")