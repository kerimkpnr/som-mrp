# SOM MRP

## Proje Amacı

SOM MRP, malzeme ihtiyaç planlama (MRP) sürecini Excel/ERP çıktı verilerinden
başlayarak sürdürülebilir, test edilebilir ve katmanlı bir Python projesi
olarak yeniden kurmayı amaçlar.

## SPR-001 Hedefi (TASK-001: Project Foundation Bootstrap)

Bu sprintte hesaplama, Excel okuma, pandas kullanımı veya MRP mantığı
yazılmamıştır. Amaç yalnızca proje iskeletinin kurulmasıdır:

- Katmanlı klasör yapısının oluşturulması
- Repository sözleşmelerinin (abstract interface) tanımlanması
- pytest altyapısının hazırlanması
- Minimal bir `main.py` giriş noktasının oluşturulması

## Klasör Yapısı

```
som_mrp/
    config/       # Yapılandırma (henüz boş — iskelet)
    contracts/     # Katmanlar arası sözleşmeler (henüz boş — iskelet)
    domain/        # Domain modelleri (henüz boş — iskelet)
    engine/        # MRP hesaplama motoru (henüz boş — iskelet)
    errors/        # Özel hata tipleri (reader_errors.py)
    readers/       # Excel Reader Foundation (workbook_loader, sheet_registry, excel_reader)
    repository/    # Repository sözleşmeleri (abstract interface'ler)
    validation/    # Veri doğrulama (henüz boş — iskelet)
    reports/       # Rapor üretimi (henüz boş — iskelet)

tests/             # pytest test paketi
main.py            # Giriş noktası
```

`repository/` altındaki dosyalar yalnızca soyut (abstract) sözleşmeleri
içerir; herhangi bir implementasyon veya iş mantığı barındırmaz.

## SPR-001 Hedefi (TASK-002: Excel Reader Foundation)

Bu görevde MRP hesaplama, ürün ağacı patlatma, netleme veya başka bir iş
mantığı yazılmamıştır. Amaç yalnızca veri okuma altyapısının kurulmasıdır:

- `WorkbookLoader` (`som_mrp/readers/workbook_loader.py`): Excel dosyasını
  açar, sheet isimlerini okur ve Workbook nesnesini döndürür.
- `SheetRegistry` (`som_mrp/readers/sheet_registry.py`): MRP dosyasında
  bulunması beklenen tüm sayfa isimlerini tek yerden tanımlar.
- `ExcelReader` (`som_mrp/readers/excel_reader.py`): `WorkbookLoader`'ı
  kullanarak `SheetRegistry`'deki tüm sayfaların workbook içinde var
  olduğunu doğrular; eksik sayfa varsa `SheetNotFoundError` fırlatır.
  Henüz dataframe üretmez, yalnızca Workbook/Worksheet nesnelerini döndürür.
- `SheetNotFoundError` (`som_mrp/errors/reader_errors.py`): Eksik sayfa
  durumunda fırlatılan özel hata tipi.
