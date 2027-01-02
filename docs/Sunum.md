# Kütüphane Yönetim Sistemi - Proje Sunumu

---

## Slayt 1: Kapak
* **Proje Adı:** Kütüphane Yönetim Sistemi (Library Management System)
* **Ders:** Karabük Üniversitesi - Yazılım İnşası Dersi Projesi
* **Ekip Üyeleri:**
  * Yunus Emre Kandemir
  * Rabia Sabuncu
  * Furkan Köroğlu

---

## Slayt 2: Projenin Amacı ve Çözdüğü Problem
* **Problem:** Küçük ve orta ölçekli kütüphanelerde kitap, üye ve ödünç takibinin manuel yapılması; kayıp kitaplar, gecikme cezası hesaplama hataları ve kural ihlallerine yol açmaktadır.
* **Çözüm:** Harici bir veritabanı kurulumu gerektirmeyen, Python standart kütüphaneleriyle çalışan, hızlı ve güvenilir bir konsol (CLI) tabanlı kütüphane yönetim uygulaması geliştirmek.
* **Temel Özellikler:**
  * Kitap ve üye kayıt/arama/listeleme işlemleri
  * Otomatik tarih ve gecikme cezası hesaplama
  * `|` (pipe) ayraçlı düz metin (UTF-8) dosyalarıyla kalıcı veri saklama

---

## Slayt 3: Katmanlı Mimari Yapı
Proje, sorumlulukların ayrılması (Separation of Concerns) ilkesine göre **4 temel katmandan** oluşur:
* **Sunum / Arayüz Katmanı (`MenuController`):** Kullanıcıdan girdi alır, ana menüyü (1-9) yönetir ve sonuç/hata mesajlarını ekrana basar.
* **İş Mantığı Katmanı (`LibraryService`):** Tüm iş kurallarını denetler, doğrulamaları yapar ve ödünç/iade süreçlerini yürütür.
* **Veri Erişim Katmanı (`FileManager`):** `books.txt`, `members.txt` ve `loans.txt` dosyalarına okuma/yazma işlemlerini gerçekleştirir.
* **Varlık Katmanı (`Models`):** `Book`, `Member` ve `Loan` veri modellerini tanımlar.

---

## Slayt 4: Veri Yapısı ve Kalıcılık (`FileManager`)
* Veriler `data/` klasörü altında 3 ayrı metin dosyasında tutulur:
  * `books.txt`: `ID | Kitap Adı | Yazar | ISBN | Kategori | Toplam Adet | Mevcut Adet`
  * `members.txt`: `ID | Ad Soyad | Telefon`
  * `loans.txt`: `Ödünç ID | Üye ID | Kitap ID | Veriliş Tarihi | Son Teslim Tarihi | İade Tarihi | Durum`
* **Veri Bütünlüğü:** Dosya yapısının bozulmaması için tüm metin girdilerinde ayraç karakteri olan `|` kullanımı sistem tarafından engellenir.

---

## Slayt 5: Temel İş Kuralları (`LibraryService`)
Uygulama, veri tutarlılığını korumak için şu katı iş kurallarını uygular:
1. **Ödünç Limiti:** Bir üye aynı anda en fazla **3 aktif kitap** ödünç alabilir.
2. **Gecikme Engeli:** Üzerinde süresi geçmiş (gecikmiş) kitabı bulunan üyeye yeni kitap verilmez.
3. **Aynı Kitap Kontrolü:** Bir üye aynı kitabın ikinci bir nüshasını aynı anda ödünç alamaz.
4. **Stok Kontrolü:** Mevcut nüsha sayısı `0` olan kitap ödünç verilemez.
5. **Süre ve Ceza:** Standart ödünç süresi **14 gündür**; iade sırasında gecikilen her gün için **2.0 TL** ceza otomatik hesaplanır.

---

## Slayt 6: Test Süreci ve Sonuçları
* `ornek_veri` klasöründeki gerçekçi senaryo verileri (10 kitap, 6 üye, 9 ödünç kaydı) kullanılarak **15 farklı fonksiyonel ve sınır durumu testi** gerçekleştirilmiştir.
* **Test Kapsamı:**
  * Pozitif senaryolar (kitap/üye ekleme, listeleme, arama, ödünç verme, zamanında iade)
  * Negatif ve sınır senaryoları (boş alanlar, yasaklı `|` karakteri, stok yetersizliği, gecikmiş kitabı olan üyeye ödünç verme, mükerrer iade, geçersiz menü seçimi)
* **Sonuç:** 15 test senaryosunun **tamamı (%100)** beklenen çıktıyı vererek başarıyla tamamlanmıştır (`docs/Test_Senaryolari.md`).

---

## Slayt 7: Canlı Demo Akışı
Sunum sırasında uygulamada sırasıyla gösterilecek adımlar:
1. **Başlangıç:** `ornek_veri` dosyalarının `data/` klasörüne aktarılması ve `python src/main.py` ile sistemin başlatılması.
2. **Listeleme & Arama (`2` ve `3`):** Mevcut kitapların ve stok durumlarının görüntülenmesi.
3. **Kural Denetimi (`6` - Ödünç Ver):** Gecikmiş kitabı olan **Üye ID: 1**'e kitap verilmeye çalışılarak sistemin engel uyarısının gösterilmesi.
4. **Başarılı Ödünç (`6` - Ödünç Ver):** Uygun durumdaki **Üye ID: 6**'ya müsait bir kitabın ödünç verilmesi ve stok düşüşünün izlenmesi.
5. **İade & Ceza Hesabı (`8` - İade Al):** Gecikmiş bir ödünç kaydının iade alınarak otomatik gecikme cezasının ekranda gösterilmesi.
