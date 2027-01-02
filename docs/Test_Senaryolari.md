
# Kütüphane Yönetim Sistemi - Test Senaryoları Dokümanı

Bu doküman, `ornek_veri` klasöründeki başlangıç verileri (`books.txt`, `members.txt`, `loans.txt`) kullanılarak uygulama üzerinde gerçekleştirilen **15 adet fonksiyonel ve iş kuralı test senaryosunu** içerir.

| Senaryo No | Menü / İşlem | Test Adı | Girdi (Input) | Beklenen Çıktı | Gerçek Sonuç | Durum |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TS-01** | `1. Kitap Ekle` | Geçerli bilgilerle yeni kitap ekleme | Kitap adı: `Hayvan Çiftliği`, Yazar: `George Orwell`, ISBN: `9780000000118`, Kategori: `Roman`, Adet: `4` | `Kitap başarıyla eklendi.` mesajı verilir ve kitap ID `11` ile kaydedilir. | `Kitap başarıyla eklendi.` | Başarılı |
| **TS-02** | `1. Kitap Ekle` | Boş kitap adı ile ekleme denemesi | Kitap adı: `""` (boş), Yazar: `Test Yazar`, ISBN: `123456`, Kategori: `Deneme`, Adet: `1` | `Hata: Kitap adı boş olamaz.` uyarısı verilir. | `Hata: Kitap adı boş olamaz.` | Başarılı |
| **TS-03** | `1. Kitap Ekle` | 1'den küçük kitap adedi girme | Kitap adı: `Test Kitap`, Yazar: `Test`, ISBN: `123456`, Kategori: `Roman`, Adet: `0` | `Hata: Nüsha sayısı en az 1 olmalı.` uyarısı verilir. | `Hata: Nüsha sayısı en az 1 olmalı.` | Başarılı |
| **TS-04** | `1. Kitap Ekle` | Yasaklı `|` karakteri kullanımı | Kitap adı: `Kitap|Adi`, Yazar: `Yazar`, ISBN: `123456`, Kategori: `Roman`, Adet: `2` | `Hata: Alanlarda | karakteri kullanılamaz.` uyarısı verilir. | `Hata: Alanlarda | karakteri kullanılamaz.` | Başarılı |
| **TS-05** | `2. Kitap Listele` | Kayıtlı tüm kitapları listeleme | Menü seçimi: `2` | `books.txt` içindeki tüm kitaplar (ID, ad, yazar, ISBN, kategori, toplam ve mevcut adet) listelenir. | Tüm kitaplar eksiksiz listelendi. | Başarılı |
| **TS-06** | `3. Kitap Ara` | Mevcut kelime ile kitap arama | Aranacak kelime: `Madonna` | `ID: 1 - Kürk Mantolu Madonna` kitabı ekrana getirilir. | `ID: 1`, `Kitap adı: Kürk Mantolu Madonna` listelendi. | Başarılı |
| **TS-07** | `3. Kitap Ara` | Kayıtta olmayan kelime ile arama | Aranacak kelime: `OlmayanKitap123` | `Kitap bulunamadı.` mesajı gösterilir. | `Kitap bulunamadı.` | Başarılı |
| **TS-08** | `4. Üye Ekle` | Geçerli bilgilerle yeni üye ekleme | Ad soyad: `Can Yılmaz`, Telefon: `05000000007` | `Üye başarıyla eklendi.` mesajı verilir ve üye ID `7` ile kaydedilir. | `Üye başarıyla eklendi.` | Başarılı |
| **TS-09** | `4. Üye Ekle` | Boş ad soyad ile üye ekleme | Ad soyad: `""` (boş), Telefon: `05000000008` | `Hata: Ad soyad boş olamaz.` uyarısı verilir. | `Hata: Ad soyad boş olamaz.` | Başarılı |
| **TS-10** | `6. Ödünç Ver` | Müsait kitabı uygun üyeye ödünç verme | Üye ID: `6` (Zeynep Örnek), Kitap ID: `9` (Simyacı - 3 mevcut) | Kitap ödünç verilir, 14 gün sonrasına teslim tarihi atanır, mevcut adet `2` olur. | `Kitap ödünç verildi. Ödünç ID: 10, teslim tarihi: ...` | Başarılı |
| **TS-11** | `6. Ödünç Ver` | Mevcut nüshası kalmayan kitabı verme | Üye ID: `6`, Kitap ID: `2` (Suç ve Ceza - mevcut adet `0`) | `Hata: Bu kitabın mevcut nüshası yok.` uyarısı verilir. | `Hata: Bu kitabın mevcut nüshası yok.` | Başarılı |
| **TS-12** | `6. Ödünç Ver` | Gecikmiş kitabı olan üyeye kitap verme | Üye ID: `1` (Ali Örnek - gecikmiş ödüncü var), Kitap ID: `4` | `Hata: Üyenin gecikmiş kitabı var, yeni kitap verilemez.` uyarısı verilir. | `Hata: Üyenin gecikmiş kitabı var, yeni kitap verilemez.` | Başarılı |
| **TS-13** | `8. İade Al` | Zaten iade edilmiş kaydı tekrar iade alma | Ödünç ID: `7` (Durumu: `IADE`) | `Hata: Bu kitap zaten iade edilmiş.` uyarısı verilir. | `Hata: Bu kitap zaten iade edilmiş.` | Başarılı |
| **TS-14** | `8. İade Al` | Süresi geçmiş aktif ödüncü iade alma | Ödünç ID: `1` (Durumu: `AKTIF`, teslim tarihi geçmiş) | Kitap iade alınır, günlük `2.0 TL` üzerinden gecikme cezası hesaplanır ve mevcut adet artar. | `Kitap iade alındı.` ve `Gecikme cezası: ... TL` yazdı. | Başarılı |
| **TS-15** | `Menü Seçimi` | Geçersiz menü numarası girişi | Menü seçimi: `99` | `Geçersiz seçim, lütfen 1-9 arasında bir sayı girin.` uyarısı verilir. | `Geçersiz seçim, lütfen 1-9 arasında bir sayı girin.` | Başarılı |
