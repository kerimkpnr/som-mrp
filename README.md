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
    repository/    # Repository sözleşmeleri (abstract interface'ler) + excel/ (Excel-backed implementasyonlar)
    validation/    # Sheet contract validator (header seviyesi)
    reports/       # Rapor üretimi (henüz boş — iskelet)

tests/             # pytest test paketi
main.py            # Giriş noktası
```

`repository/` altındaki soyut dosyalar (abstract interface) yalnızca sözleşme
taşır; `repository/excel/` altındaki somut implementasyonlar TASK-005'te
eklenmiştir (ayrıntı aşağıda).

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

## SPR-001 Hedefi (TASK-005: Repository Implementation — Excel)

Bu görevde filtreleme, kolon adı değiştirme veya başka bir iş mantığı
yazılmamıştır. Amaç, `DataFrameReader` çıktısını (`{sheet_adı: DataFrame}`)
TASK-001'in soyut repository sözleşmelerine bağlamaktır.

`som_mrp/repository/excel/` altında, her biri yalnızca kendi sheet'lerini
okuyan 6 implementasyon eklendi. Her repository, kurucuda aldığı DataFrame
sözlüğünü kendi `sheet_names`'ine göre daraltır ve ilgili DataFrame(ler)i
hiçbir işlemden geçirmeden döndürür:

| Repository | Sheet(ler) |
|---|---|
| `ExcelBOMRepository` | ürün ağacı yapısı |
| `ExcelDemandRepository` | Yi Sipariş, YD Sipariş, Yİ Öngörü |
| `ExcelInventoryRepository` | Somsan HMD-YRM, Som HMD-YRM, mamul stok, fason stok |
| `ExcelPurchaseRepository` | açık satın alma siparişleri |
| `ExcelProductionRepository` | üretim içi kazan, üretim makine içleri, fason onay |
| `ExcelHistoryRepository` | satın alma geçmiş, geçmiş somsan-som, tüketim özet |

Sheet-repository eşlemesi, bu görevde iş mantığı yazılmadığı için
yalnızca isimlendirmeye dayanan bir gruplamadır; satır/kolon bazlı
filtreleme ileri bir TASK'a bırakılmıştır.

Bu ham (raw) DataFrame repository aşamasında satır düzeyinde kimlik veya
filtreleme semantiği yoktur. `get_by_id()` ve öğe bazlı metodlar
(`get_demand_for_item`, `get_stock_for_item` vb.) bunu gizlemek yerine
bilerek `NotImplementedError` fırlatır — hiçbiri `get_all()`'a
delegasyon yapmaz. Her iki soyut sözleşme ayrı tutulmuştur:

- `som_mrp/repository/*.py` (TASK-001): domain seviyesi, öğe bazlı
  sözleşmeler (`BOMRepository`, `DemandRepository` vb.) — değiştirilmedi.
- `som_mrp/repository/excel/raw_dataframe_repository.py` (TASK-005):
  `RawDataFrameRepository` — yalnızca `get_all()`, `get_sheet()` ve
  `sheet_names` taşıyan, ham/filtresiz DataFrame sözleşmesi. Her 6
  implementasyon bu sözleşmeyi de açıkça uygular. `get_sheet()`,
  repository'nin kapsamı dışında bir sheet adı istenirse `KeyError`
  fırlatır (sessizce `None` dönmez).
