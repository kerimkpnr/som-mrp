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
    errors/        # Özel hata tipleri (reader_errors.py, schema_errors.py)
    readers/       # Excel Reader Foundation + Schema Inspector + DataFrame Reader (workbook_loader, sheet_registry, excel_reader, workbook_schema_inspector, dataframe_reader)
    repository/    # Repository sözleşmeleri (abstract interface'ler)
    validation/    # Sheet contract validator (header seviyesi)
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

## SPR-001 Hedefi (TASK-003: Workbook Schema Discovery & Column Contracts)

Bu görevde MRP hesabı, ürün ağacı patlatma veya netleme yazılmamıştır. Amaç,
gerçek workbook'un (`data/input/mrp çalışması 17.07.2026.xlsx`) şemasını
salt okunur şekilde incelemek ve merkezi kolon sözleşmelerini kurmaktır.
Tüm sonuçlar `docs/TASK-003_WORKBOOK_SCHEMA.md` içinde raporlanmıştır.

- `WorkbookSchemaInspector` (`som_mrp/readers/workbook_schema_inspector.py`):
  Sheet isimlerini ve ilk satır başlıklarını olduğu gibi (dönüştürmeden)
  okur; boş başlık, yinelenen başlık ve boşta kalan son kolonları tespit eder.
- `SheetContract` / `sheet_contracts.py` (`som_mrp/contracts/`): Her sheet
  için gerçek kolon adlarını birebir koruyan, immutable (frozen) sözleşmeler.
  Kolon birleştirme, alias veya normalize edilmiş alan üretimi yapılmamıştır.
- `SheetContractValidator` (`som_mrp/validation/sheet_contract_validator.py`):
  Worksheet başlıklarını contract ile header seviyesinde karşılaştırır;
  veri satırlarını okumaz.
- `WorkbookSchemaError`, `MissingRequiredColumnError`, `DuplicateColumnError`
  (`som_mrp/errors/schema_errors.py`): Şema doğrulama hata tipleri.
- `SheetRegistry`, gerçek workbook adlarıyla karşılaştırılıp düzeltildi
  (çoğunlukla büyük/küçük harf farkı) ve eksik olan `satın alma geçmiş`
  sheet'i (`SATIN_ALMA_GECMISI`) eklendi — ayrıntı için schema raporuna bakınız.

## SPR-001 Hedefi (TASK-004: DataFrame Reader)

Bu görevde MRP hesabı, netleme veya başka bir iş mantığı yazılmamıştır. Amaç,
`ExcelReader` ile doğrulanmış workbook'un sheet'lerini pandas DataFrame'e
çevirmektir.

- `DataFrameReader` (`som_mrp/readers/dataframe_reader.py`): `ExcelReader`'dan
  doğrulanmış `Workbook`'u alır, her sheet'i `{sheet_adı: DataFrame}` şeklinde
  bir sözlük olarak döndürür. Kolon adı değiştirilmez, trim uygulanmaz, veri
  tipi dönüştürülmez — pandas'ın DataFrame oluştururken uyguladığı varsayılan
  tip çıkarımı dışında hiçbir dönüşüm yapılmaz.
