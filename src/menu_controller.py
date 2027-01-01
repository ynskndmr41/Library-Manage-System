class MenuController:
    def __init__(self, service):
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

    # ===== Kitap / Üye (Furkan) =====


    def add_book(self):
        ad = input("Kitap adı: ")
        yazar = input("Yazar: ")
        isbn = input("ISBN: ")
        kategori = input("Kategori: ")

        try:
            adet = int(input("Kitap adedi: "))
        except ValueError:
            print("Hata: Kitap adedi sayı olmalıdır.")
            return

        try:
            self.service.add_book(ad, yazar, isbn, kategori, adet)
            print("Kitap başarıyla eklendi.")
        except ValueError as e:
            print(f"Hata: {e}")


    def list_books(self):
        kitaplar = self.service.get_books()

        if not kitaplar:
            print("Kayıtlı kitap yok.")
        else:
            for kitap in kitaplar:
                print("ID:", kitap.book_id)
                print("Kitap adı:", kitap.title)
                print("Yazar:", kitap.author)
                print("ISBN:", kitap.isbn)
                print("Kategori:", kitap.category)
                print("Toplam adet:", kitap.total_copies)
                print("Mevcut adet:", kitap.available_copies)
                print()

    def search_book(self):
        kelime = input("Aranacak kelime: ")
        kitaplar = self.service.search_books(kelime)

        if not kitaplar:
            print("Kitap bulunamadı.")
        else:
            for kitap in kitaplar:
                print("ID:", kitap.book_id)
                print("Kitap adı:", kitap.title)
                print("Yazar:", kitap.author)
                print("Kategori:", kitap.category)
                print("Mevcut adet:", kitap.available_copies)
                print()

    def add_member(self):
        ad_soyad = input("Ad soyad: ")
        telefon = input("Telefon: ")

        try:
            self.service.add_member(ad_soyad, telefon)
            print("Üye başarıyla eklendi.")
        except ValueError as e:
            print(f"Hata: {e}")

    def list_members(self):
        uyeler = self.service.get_members()

        if not uyeler:
            print("Kayıtlı üye yok.")
        else:
            for uye in uyeler:
                print("ID:", uye.member_id)
                print("Ad soyad:", uye.full_name)
                print("Telefon:", uye.phone)
                print()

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

        print(f"Kitap ödünç verildi. Ödünç ID: {loan.loan_id}, teslim tarihi: {loan.due_date}")


    def list_loans(self):
        oduncler = self.service.get_loans()

        if not oduncler:
            print("Ödünç kaydı bulunamadı.")
        else:
            for odunc in oduncler:
                print("Ödünç ID:", odunc.loan_id)
                print("Üye ID:", odunc.member_id)
                print("Kitap ID:", odunc.book_id)
                print("Verilme tarihi:", odunc.loan_date)
                print("Teslim tarihi:", odunc.due_date)
                print("Durum:", odunc.status)
                print("Ceza:", odunc.fine, "TL")
                print()

    def return_book(self):
        print("--- İade Al ---")
        try:
            loan_id = int(input("Ödünç ID: "))
        except ValueError:
            print("Hata: ID sayı olmalıdır.")
            return

        try:
            loan = self.service.return_book(loan_id)
        except ValueError as e:
            print(f"Hata: {e}")
            return

        print("Kitap iade alındı.")
        if loan.fine > 0:
            print(f"Gecikme cezası: {loan.fine:.2f} TL")
        else:
            print("Gecikme yok, ceza yok.")