# TASK-003 — Workbook Schema Discovery

Kaynak dosya: `data/input/mrp çalışması 17.07.2026.xlsx` (read-only, `data_only=True` ile açıldı; dosya değiştirilmedi).

## Özet Tablo

| Sheet Adı | Kolon Sayısı | Boş Başlıklar | Yinelenen Başlıklar | Contract Durumu |
|---|---|---|---|---|
| satın alma geçmiş | 24 | 1 (son kolon, index 23 — tamamen boş) | Yok | Oluşturuldu (SATIN_ALMA_GECMISI — registry'de yoktu, eklendi) |
| Somsan HMD-YRM | 28 | Yok | Yok | Oluşturuldu |
| Som HMD-YRM | 29 | Yok | Yok | Oluşturuldu |
| Yi Sipariş | 68 | Yok | Yok | Oluşturuldu |
| YD Sipariş | 68 | Yok | Yok | Oluşturuldu |
| Yİ Öngörü | 18 | Yok | Yok | Oluşturuldu (registry değeri düzeltildi) |
| açık satın alma siparişleri | 25 | Yok | Yok | Oluşturuldu (registry değeri düzeltildi) |
| mamul stok | 28 | Yok | Yok | Oluşturuldu (registry değeri düzeltildi) |
| üretim içi kazan | 19 | Yok | Yok | Oluşturuldu (registry değeri düzeltildi) |
| üretim makine içleri | 19 | Yok | Yok | Oluşturuldu (registry değeri düzeltildi) |
| fason stok | 15 | Yok | Yok | Oluşturuldu (registry değeri düzeltildi) |
| fason onay | 26 | Yok | Yok | Oluşturuldu (registry değeri düzeltildi) |
| ürün ağacı yapısı | 21 | Yok | Yok | Oluşturuldu (registry değeri düzeltildi) |
| tüketim özet | 21 | Yok | Yok | Oluşturuldu (registry değeri düzeltildi) |
| geçmiş somsan-som | 9 | Yok | Yok | Oluşturuldu (registry değeri düzeltildi) |

Toplam sheet sayısı: **15**. Contract oluşturulan sheet sayısı: **15**.

## Gerçek Kolonlar (sheet başına, sırasıyla)

### satın alma geçmiş (24 kolon)
`HMD KODU ` (trailing boşluklu), `ÜRÜN AÇIKLAMASI `, `2025 OCAK `, `2025 ŞUBAT `, `2025 MART `, `2025 NİSAN `, `2025 MAYIS `, `2025 HAZİRAN `, `2025 TEMMUZ `, `2025 AĞUSTOS `, `2025 EYLÜL `, `2025 EKİM `, `2025 KASIM `, `2025 ARALIK `, `2026 OCAK `, `2026 ŞUBAT `, `2026 MART `, `2026 NİSAN `, `2026 MAYIS `, `2026 HAZİRAN `, `2026 TEMMUZ `, `19 AYLIK TOPLAM  SİPARİŞ MİKTARI (KG)`, `ORT. SİPARİŞ MİKTARI (KG/AY)`, *(boş — index 23)*

Not: Tüm ay kolon başlıklarında kaynak dosyada sondan boşluk (trailing space) var; bu boşluklar contract'ta korunmuştur.

### Somsan HMD-YRM (28 kolon)
Ürün Kodu, Ürün Adı, Birim, Stok Miktarı, Satış Sipariş Miktarı, Rezerve Miktarı, Bloke Miktarı, Kullanılabilir Miktar, Tav Durumu, Kalite, Depo, Raf No, Lot No, Şarj No, Çap, Birim 2, Kat Sayı 2, Lot Açıklama, Tedarikçi Grubu, Net KG, Ambalaj Cinsi, Etiket, Bloke Açıklama, Bloke Açıklama (Karar), Rezerve Açıklama, Müşteri Şipariş No Basılsın mı, Müşteri Sipariş No, Sayım Miktarı

### Som HMD-YRM (29 kolon)
Aynı liste + `Açıklama` kolonu (Depo'dan sonra, Raf No'dan önce) ekli — Somsan HMD-YRM'den tek farkı budur.

### Yi Sipariş / YD Sipariş (68 kolon — iki sheet birebir aynı başlıklara sahip)
Hesap Kodu, Hesap Adı, Evrak No, Firma Mal Kodu, Mal Kodu, Mal Adı, Sipariş Miktarı, Gönderilen / Çevrilen Miktar, Kalan Miktar, Stok Miktarı, Birim, Sipariş Tarihi, Teslim Tarihi, Firma Sipariş No, Sevk Miktarı, Seç, T.E. Evrak No, T.E. Durumu, T.E. Miktarı, Toplanan Miktar, Durum, Yüzde, Evrak Tipi, Eski Firma Yeni Ürün, Yeni Firma Eski Ürün, Yeni Firma Yeni Ürün, Eski Firma Eski Ürün, Kalem Açıklama, T.E. Tarihi, Sipariş Miktarı (KG), Kalan Miktar (KG), Para Birimi, Sipariş Kalem Tutarı, Kalan Tutar, Paketleme Birimi, Paket İçi Miktar, Brüt Gram, Final Net Gram, SD Net Gram, DC Net Gram, Teklif Tarihi, Bloke Miktarı, Ambalaj Cinsi, Rezerve Miktarı, Birim Fiyat, Birim Miktar (Fiyat İçin), Fiyat (Birim Miktar), Kaplama, Üretim Talep Tarihi, Talep No, Üretim Talep, Talep Durumu, Talep Notu, Etiket (Varsayılan), Kalem Sıra No, Sipariş Talep Tarihi, İptal Edilen Miktar, Evrak Açıklama, Önceki Teslim Tarihi, Teslim Tarihi Revize Açıklama, Proje, Ambalaj Cinsi (Sevk), Etiket (Sevk), Koli Sayısı, Sevk Açıklaması, GTip, Müşteri Temsilcisi, Kaydeden

### Yİ Öngörü (18 kolon)
Hesap Kodu, Hesap Adı, Ürün Kodu, Ürün Adı, Miktar, Tarih, Oluşturan, Oluşturma Tarihi, Değiştiren, Değiştirme Tarihi, Seç, Etiket, Ambalaj Cinsi, Paketleme Birimi, Paketleme Birim Miktarı, Talep No, Proje, Firma Mal Kodu

### açık satın alma siparişleri (25 kolon)
Hesap Kodu, Hesap Adı, Evrak No, Firma Mal Kodu, Mal Kodu, Mal Adı, Sipariş Miktarı, Gönderilen / Çevrilen Miktar, Kalan Miktar, Stok Miktarı, Birim, Sipariş Tarihi, Teslim Tarihi, Firma Sipariş No, Sevk Miktarı, Seç, Evrak Tipi, Eski Firma Yeni Ürün, Yeni Firma Eski Ürün, Yeni Firma Yeni Ürün, Eski Firma Eski Ürün, Kalem Açıklama, T.E. Evrak No, T.E. Durumu, T.E. Miktarı

### mamul stok (28 kolon)
Ürün Kodu, Ürün Adı, Birim, Stok Miktarı, Satış Sipariş Miktarı, Rezerve Miktarı, Bloke Miktarı, Kullanılabilir Miktar, Tav Durumu, Depo, Kalite, Raf No, Lot No, Şarj No, Çap, Birim 2, Kat Sayı 2, Lot Açıklama, Tedarikçi Grubu, Net KG, Ambalaj Cinsi, Etiket, Bloke Açıklama, Bloke Açıklama (Karar), Rezerve Açıklama, Müşteri Şipariş No Basılsın mı, Müşteri Sipariş No, Sayım Miktarı

Not: `Tav Durumu` sonrası `Depo`/`Kalite` sırası, Somsan/Som HMD-YRM sheetlerine göre ters (Depo önce, Kalite sonra). Bu TASK'ta kolonlar birleştirilmedi, her sheet kendi gerçek sırasıyla korundu.

### üretim içi kazan / üretim makine içleri (19 kolon — iki sheet birebir aynı başlıklara sahip)
Kazan, İstasyon, Makine, Makine Kodu, İş Emri No, Lot No, Ürün Kodu, Ürün Adı, Miktar, Operatör, Sonraki İstasyon, KG, Sonraki Makine, Statü, Bloke Açıklama, Bloke Açıklama (Karar), Yeni İş Emri Bilgi, Ambalaj Cinsi, Etiket

### fason stok (15 kolon)
Hesap Kodu, Hesap Adı, Ürün Kodu, Ürün Adı, Miktar (Ad), Miktar(Kg), Kazan, Kazan Kg, Gönderim Tarihi, Termin Tarihi, Emniyet Sertliği, Kaplama, Hammadde, İş Emri No, Lot No

### fason onay (26 kolon)
Hesap Kodu, Hesap Adı, Ürün Kodu, Ürün Adı, Miktar (Ad), Miktar(Kg), Kazan, Kazan Kg, Giriş Tarihi, Termin Tarihi, Emniyet Sertliği, Kaplama, Hammadde, İş Emri No, Lot No, Onaylayan, Onay Tarihi, Durum, Seç, Mastar Kontrolü Yapan, Onay Süresi (Saat), Evrak No, Şikayet No, İstasyon, Şüpheli İşlem Açıklama, Şüp. İş. Hata Tipi

### ürün ağacı yapısı (21 kolon)
Mamul Kod, Mamul Adı, Birim, Sipariş Var mı, Açık Sipariş Miktarı, SOM YRM Kod, SOM YRM Ad, SOMSAN YRM Kod, SOMSAN YRM Ad, HMD Kod, HMD Ad, Senaryo, Güven, Kaynak, Kontrol Durumu, Sistematik Kategori, Marka, Net Gram, Brüt Gram, Reçete Sayısı, Rota Sayısı

### tüketim özet (21 kolon)
Mamul Kod, Mamul Adı, İş Emri No, Lot No, Yarı Mamul Kod, Yarı Mamul Adı, Miktar, Tarih, Birim, Hammadde, Hammadde Adı, Yarı Mamul Lot, nkodisemri, nkodmakine, nkodoperator, ckalite, ctavdurumu, ctedarikcigrubu, ccap, coperator, cmakine

### geçmiş somsan-som (9 kolon)
Dönüşüm Lot, SOM Son YRM Kod, SOM Son YRM Ad, Somsan Lot, Somsan Son YRM Kod, Somsan Son YRM Ad, HMD Kod, HMD Ad, Senaryo

## SheetRegistry Karşılaştırması

TASK-001'de tahmini olarak yazılmış `SheetRegistry` değerleri, gerçek workbook'taki sheet adlarıyla karşılaştırıldı.

**Registry'de olup workbook'ta olmayan sheet:** NONE (tüm eski registry adları, büyük/küçük harf farkı düzeltildikten sonra gerçek workbook'ta karşılık buluyor).

**Workbook'ta olup registry'de olmayan sheet:**
- `satın alma geçmiş` — registry'de hiç tanımlı değildi. `SheetRegistry.SATIN_ALMA_GECMISI` olarak eklendi.

**Büyük/küçük harf veya Türkçe karakter farkı (10 sheet):**

| Registry (eski, TASK-001) | Workbook (gerçek) | Fark |
|---|---|---|
| Yi Öngörü | Yİ Öngörü | `i` → `İ` (nokta farkı) |
| Açık Satın Alma Siparişleri | açık satın alma siparişleri | tamamen küçük harf |
| Mamul Stok | mamul stok | tamamen küçük harf |
| Üretim İçi Kazan | üretim içi kazan | tamamen küçük harf |
| Üretim Makine İçleri | üretim makine içleri | tamamen küçük harf |
| Fason Stok | fason stok | tamamen küçük harf |
| Fason Onay | fason onay | tamamen küçük harf |
| Ürün Ağacı Yapısı | ürün ağacı yapısı | tamamen küçük harf |
| Tüketim Özeti | tüketim özet | küçük harf + kelime farkı (`Özeti` → `özet`) |
| Geçmiş Somsan-SOM | geçmiş somsan-som | tamamen küçük harf |

**Boşluk farkı:** Tespit edilmedi (sheet adlarında baştan/sondan boşluk farkı yok; ancak `satın alma geçmiş` sheet'inin kolon başlıklarında sondan boşluk mevcut — yukarıya bakınız).

**Yapılan düzeltme:** `som_mrp/readers/sheet_registry.py` içindeki 10 sabit, gerçek workbook adlarıyla birebir eşleşecek şekilde güncellendi; hiçbir sabit silinmedi, `SATIN_ALMA_GECMISI` yeni eklendi.

## Sonuç

- Toplam sheet: 15
- Boş başlıklı kolon: yalnızca `satın alma geçmiş` sheet'inde 1 adet (son kolon, tamamen boş)
- Yinelenen başlık: hiçbir sheet'te tespit edilmedi
- Contract kapsamı: 15/15 sheet için contract oluşturuldu
