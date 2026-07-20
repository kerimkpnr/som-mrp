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
    errors/        # Özel hata tipleri (henüz boş — iskelet)
    readers/       # Veri okuma katmanı (henüz boş — iskelet)
    repository/    # Repository sözleşmeleri (abstract interface'ler)
    validation/    # Veri doğrulama (henüz boş — iskelet)
    reports/       # Rapor üretimi (henüz boş — iskelet)

tests/             # pytest test paketi
main.py            # Giriş noktası
```

`repository/` altındaki dosyalar yalnızca soyut (abstract) sözleşmeleri
içerir; herhangi bir implementasyon veya iş mantığı barındırmaz.
