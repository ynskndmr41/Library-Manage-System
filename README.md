# Kütüphane Yönetim Sistemi

Yazılım İnşaası dersi grup projesi. Python ile yazılmış, konsol (CLI) tabanlı bir kütüphane yönetim uygulaması. Kütüphane görevlisi kitap ve üye kayıtlarını tutar, kitap ödünç verir ve iade alır. Gecikme cezası iade sırasında otomatik hesaplanır.

- Veritabanı yok, sadece Python standart kütüphanesi kullanılır.
- Veriler `|` ile ayrılmış düz metin dosyalarında (UTF-8) saklanır.
- Analiz raporu ve tasarım raporu `docs/` klasöründedir.

## Ekip

| Kişi | Görev |
| --- | --- |
| Yunus Emre Kandemir | FileManager, Loan, LibraryService, ödünç verme (UC6), iade alma (UC8), çıkış (UC9), entegrasyon |
| Rabia Sabuncu | Book ve Member sınıfları, test senaryoları, dokümantasyon, sunum |
| Furkan Köroğlu | Örnek veri dosyaları, menü ekranları (UC1, UC2, UC3, UC4, UC5, UC7), tasarım raporu |

## Kurulum ve çalıştırma

Gereksinim: Python 3.7 veya üstü. Ek paket kurulumu gerekmez.

```bash
git clone https://github.com/ynskndmr41/Library-Manage-System.git
cd Library-Manage-System
python src/main.py
```

Uygulama ilk çalıştığında `data/` klasörünü ve boş veri dosyalarını kendisi oluşturur.

### Örnek veriyle denemek

`ornek_veri/` klasöründe 10 kitap, 6 üye ve 9 ödünç kaydı hazır veri bulunur. Denemek için kopyala:

```bash
cp ornek_veri/books.txt data/books.txt
cp ornek_veri/members.txt data/members.txt
cp ornek_veri/loans.txt data/loans.txt
```

`loans.txt` gecikmiş ve limiti dolmuş örnek ödünçleri içerir. Böylece "üyenin gecikmiş kitabı var", "en fazla 3 aktif ödünç" ve gecikme cezası senaryoları denenebilir.

`data/` klasörü `.gitignore` içindedir, gerçek veriler repoya girmez.

## Kullanım

Program açıldığında ana menü görünür:

```
===== KÜTÜPHANE YÖNETİM SİSTEMİ =====
1. Kitap Ekle
2. Kitap Listele
3. Kitap Ara
4. Üye Ekle
5. Üye Listele
6. Ödünç Ver
7. Ödünçleri Listele
8. İade Al
9. Çıkış
```

| Seçim | Ne yapar |
| --- | --- |
| 1. Kitap Ekle | Ad, yazar, ISBN, kategori ve nüsha sayısı sorulur, kitap kaydedilir |
| 2. Kitap Listele | Tüm kitapları ve mevcut nüsha sayılarını gösterir |
| 3. Kitap Ara | Girilen kelimeyi ad, yazar, kategori ve ISBN içinde arar (büyük/küçük harf fark etmez) |
| 4. Üye Ekle | Ad soyad ve telefon sorulur, üye kaydedilir |
| 5. Üye Listele | Tüm üyeleri gösterir |
| 6. Ödünç Ver | Üye ID ve Kitap ID girilir. Kurallara uygunsa ödünç kaydı açılır, teslim tarihi ve Ödünç ID gösterilir |
| 7. Ödünçleri Listele | Tüm ödünç kayıtlarını gösterir |
| 8. İade Al | Ödünç ID girilir. Kayıt kapatılır, varsa gecikme cezası yazılır |
| 9. Çıkış | Programdan çıkar |

Örnek akış: Üye 1’e Kitap 1’i vermek için `6` seçilir, `1` ve `1` girilir. Program Ödünç ID’yi ve teslim tarihini yazar. Kitabı geri almak için `8` seçilir ve bu Ödünç ID girilir.

## İş kuralları

- Ödünç süresi **14 gün**.
- Bir üye aynı anda en fazla **3 aktif ödünç** alabilir.
- Gecikme cezası **günlük 2 TL**, iade sırasında hesaplanır.
- Gecikmiş aktif ödüncü olan üye yeni kitap alamaz.
- Mevcut nüshası 0 olan kitap ödünç verilemez.
- Bir üye aynı kitabın iki nüshasını aynı anda alamaz.
- Ad, yazar gibi alanlarda `|` karakteri kullanılamaz (dosya ayırıcısı olduğu için).

Hatalı işlemlerde program kapanmaz, nedeni açıklayan bir `Hata:` mesajı yazar ve menüye döner.

## Proje yapısı

```
Library-Manage-System/
├── README.md
├── docs/                  # analiz raporu ve tasarım raporu
├── ornek_veri/            # örnek veri dosyaları (Git'e girer)
├── data/                  # çalışma verileri (.gitignore'da)
└── src/
    ├── main.py            # giriş noktası
    ├── menu_controller.py # menü ve ekranlar (arayüz katmanı)
    ├── library_service.py # iş kuralları (iş mantığı katmanı)
    ├── file_manager.py    # dosya okuma/yazma (veri katmanı)
    ├── models.py          # Book, Member
    └── loan.py            # Loan (gecikme ve ceza hesabı dahil)
```

Katmanlı mimari: `MenuController` kullanıcıyla konuşur, `LibraryService` iş kurallarını uygular, `FileManager` dosyalara okur/yazar. Her katman yalnızca bir altındakini bilir.

## Veri formatı

Her satır bir kayıttır, alanlar `|` ile ayrılır. Tarihler `YYYY-MM-DD` biçimindedir.

```
books.txt    id|ad|yazar|isbn|kategori|toplam_nusha|mevcut_nusha
members.txt  id|ad_soyad|telefon
loans.txt    id|uye_id|kitap_id|verilme_tarihi|teslim_tarihi|iade_tarihi|durum|ceza
```

`durum` değeri `AKTIF` veya `IADE` olur. İade edilmemiş kayıtta iade tarihi boştur.

## Geliştirme süreci

- `main` dalına doğrudan push yapılmaz, her iş ayrı bir `feature/...` dalında yürütülür ve Pull Request ile birleştirilir.
- Küçük PR’lar, anlamlı commit mesajları.
- Sürüm etiketi: `v1.0`.