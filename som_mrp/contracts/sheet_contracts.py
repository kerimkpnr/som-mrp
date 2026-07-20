"""Central, source-of-truth column contracts for each SOM MRP workbook sheet.

Column names are copied verbatim from the real workbook
(data/input/mrp çalışması 17.07.2026.xlsx) as discovered in TASK-003 —
see docs/TASK-003_WORKBOOK_SCHEMA.md for the full discovery report.

No column is renamed, merged, aliased, or normalized in this task.
`source_columns` preserves the exact header row, in order, including
any blank/None headers found in the source. `required_columns` is the
subset of `source_columns` that has a real (non-blank) header — this
task makes no business judgement about which columns are truly
optional, so `optional_columns` is left empty for every sheet.
"""

from dataclasses import dataclass
from typing import Dict, Optional, Tuple

from som_mrp.readers.sheet_registry import SheetRegistry


@dataclass(frozen=True)
class SheetContract:
    """Immutable column contract for a single workbook sheet."""

    sheet_name: str
    required_columns: Tuple[str, ...]
    optional_columns: Tuple[str, ...]
    source_columns: Tuple[Optional[str], ...]


def _contract(sheet_name: str, source_columns: Tuple[Optional[str], ...]) -> SheetContract:
    required = tuple(
        column for column in source_columns
        if column is not None and column.strip() != ""
    )
    return SheetContract(
        sheet_name=sheet_name,
        required_columns=required,
        optional_columns=tuple(),
        source_columns=source_columns,
    )


_SOMSAN_SOM_HMD_YRM_COLUMNS = (
    "Ürün Kodu",
    "Ürün Adı",
    "Birim",
    "Stok Miktarı",
    "Satış Sipariş Miktarı",
    "Rezerve Miktarı",
    "Bloke Miktarı",
    "Kullanılabilir Miktar",
    "Tav Durumu",
    "Kalite",
    "Depo",
    "Raf No",
    "Lot No",
    "Şarj No",
    "Çap",
    "Birim 2",
    "Kat Sayı 2",
    "Lot Açıklama",
    "Tedarikçi Grubu",
    "Net KG",
    "Ambalaj Cinsi",
    "Etiket",
    "Bloke Açıklama",
    "Bloke Açıklama (Karar)",
    "Rezerve Açıklama",
    "Müşteri Şipariş No Basılsın mı",
    "Müşteri Sipariş No",
    "Sayım Miktarı",
)

_SIPARIS_COLUMNS = (
    "Hesap Kodu",
    "Hesap Adı",
    "Evrak No",
    "Firma Mal Kodu",
    "Mal Kodu",
    "Mal Adı",
    "Sipariş Miktarı",
    "Gönderilen / Çevrilen Miktar",
    "Kalan Miktar",
    "Stok Miktarı",
    "Birim",
    "Sipariş Tarihi",
    "Teslim Tarihi",
    "Firma Sipariş No",
    "Sevk Miktarı",
    "Seç",
    "T.E. Evrak No",
    "T.E. Durumu",
    "T.E. Miktarı",
    "Toplanan Miktar",
    "Durum",
    "Yüzde",
    "Evrak Tipi",
    "Eski Firma Yeni Ürün",
    "Yeni Firma Eski Ürün",
    "Yeni Firma Yeni Ürün",
    "Eski Firma Eski Ürün",
    "Kalem Açıklama",
    "T.E. Tarihi",
    "Sipariş Miktarı (KG)",
    "Kalan Miktar (KG)",
    "Para Birimi",
    "Sipariş Kalem Tutarı",
    "Kalan Tutar",
    "Paketleme Birimi",
    "Paket İçi Miktar",
    "Brüt Gram",
    "Final Net Gram",
    "SD Net Gram",
    "DC Net Gram",
    "Teklif Tarihi",
    "Bloke Miktarı",
    "Ambalaj Cinsi",
    "Rezerve Miktarı",
    "Birim Fiyat",
    "Birim Miktar (Fiyat İçin)",
    "Fiyat (Birim Miktar)",
    "Kaplama",
    "Üretim Talep Tarihi",
    "Talep No",
    "Üretim Talep",
    "Talep Durumu",
    "Talep Notu",
    "Etiket (Varsayılan)",
    "Kalem Sıra No",
    "Sipariş Talep Tarihi",
    "İptal Edilen Miktar",
    "Evrak Açıklama",
    "Önceki Teslim Tarihi",
    "Teslim Tarihi Revize Açıklama",
    "Proje",
    "Ambalaj Cinsi (Sevk)",
    "Etiket (Sevk)",
    "Koli Sayısı",
    "Sevk Açıklaması",
    "GTip",
    "Müşteri Temsilcisi",
    "Kaydeden",
)

_URETIM_ICI_COLUMNS = (
    "Kazan",
    "İstasyon",
    "Makine",
    "Makine Kodu",
    "İş Emri No",
    "Lot No",
    "Ürün Kodu",
    "Ürün Adı",
    "Miktar",
    "Operatör",
    "Sonraki İstasyon",
    "KG",
    "Sonraki Makine",
    "Statü",
    "Bloke Açıklama",
    "Bloke Açıklama (Karar)",
    "Yeni İş Emri Bilgi",
    "Ambalaj Cinsi",
    "Etiket",
)

_FASON_SHARED_COLUMNS_PREFIX = (
    "Hesap Kodu",
    "Hesap Adı",
    "Ürün Kodu",
    "Ürün Adı",
    "Miktar (Ad)",
    "Miktar(Kg)",
    "Kazan",
    "Kazan Kg",
)

SHEET_CONTRACTS: Dict[str, SheetContract] = {
    SheetRegistry.SATIN_ALMA_GECMISI: _contract(
        SheetRegistry.SATIN_ALMA_GECMISI,
        (
            "HMD KODU ",
            "ÜRÜN AÇIKLAMASI ",
            "2025 OCAK ",
            "2025 ŞUBAT ",
            "2025 MART ",
            "2025 NİSAN ",
            "2025 MAYIS ",
            "2025 HAZİRAN ",
            "2025 TEMMUZ ",
            "2025 AĞUSTOS ",
            "2025 EYLÜL ",
            "2025 EKİM ",
            "2025 KASIM ",
            "2025 ARALIK ",
            "2026 OCAK ",
            "2026 ŞUBAT ",
            "2026 MART ",
            "2026 NİSAN ",
            "2026 MAYIS ",
            "2026 HAZİRAN ",
            "2026 TEMMUZ ",
            "19 AYLIK TOPLAM  SİPARİŞ MİKTARI (KG)",
            "ORT. SİPARİŞ MİKTARI (KG/AY)",
            None,
        ),
    ),
    SheetRegistry.SOMSAN_HMD_YRM: _contract(
        SheetRegistry.SOMSAN_HMD_YRM, _SOMSAN_SOM_HMD_YRM_COLUMNS
    ),
    SheetRegistry.SOM_HMD_YRM: _contract(
        SheetRegistry.SOM_HMD_YRM,
        (
            "Ürün Kodu",
            "Ürün Adı",
            "Birim",
            "Stok Miktarı",
            "Satış Sipariş Miktarı",
            "Rezerve Miktarı",
            "Bloke Miktarı",
            "Kullanılabilir Miktar",
            "Tav Durumu",
            "Kalite",
            "Depo",
            "Açıklama",
            "Raf No",
            "Lot No",
            "Şarj No",
            "Çap",
            "Birim 2",
            "Kat Sayı 2",
            "Lot Açıklama",
            "Tedarikçi Grubu",
            "Net KG",
            "Ambalaj Cinsi",
            "Etiket",
            "Bloke Açıklama",
            "Bloke Açıklama (Karar)",
            "Rezerve Açıklama",
            "Müşteri Şipariş No Basılsın mı",
            "Müşteri Sipariş No",
            "Sayım Miktarı",
        ),
    ),
    SheetRegistry.YI_SIPARIS: _contract(SheetRegistry.YI_SIPARIS, _SIPARIS_COLUMNS),
    SheetRegistry.YD_SIPARIS: _contract(SheetRegistry.YD_SIPARIS, _SIPARIS_COLUMNS),
    SheetRegistry.YI_ONGORU: _contract(
        SheetRegistry.YI_ONGORU,
        (
            "Hesap Kodu",
            "Hesap Adı",
            "Ürün Kodu",
            "Ürün Adı",
            "Miktar",
            "Tarih",
            "Oluşturan",
            "Oluşturma Tarihi",
            "Değiştiren",
            "Değiştirme Tarihi",
            "Seç",
            "Etiket",
            "Ambalaj Cinsi",
            "Paketleme Birimi",
            "Paketleme Birim Miktarı",
            "Talep No",
            "Proje",
            "Firma Mal Kodu",
        ),
    ),
    SheetRegistry.ACIK_SATIN_ALMA_SIPARISLERI: _contract(
        SheetRegistry.ACIK_SATIN_ALMA_SIPARISLERI,
        (
            "Hesap Kodu",
            "Hesap Adı",
            "Evrak No",
            "Firma Mal Kodu",
            "Mal Kodu",
            "Mal Adı",
            "Sipariş Miktarı",
            "Gönderilen / Çevrilen Miktar",
            "Kalan Miktar",
            "Stok Miktarı",
            "Birim",
            "Sipariş Tarihi",
            "Teslim Tarihi",
            "Firma Sipariş No",
            "Sevk Miktarı",
            "Seç",
            "Evrak Tipi",
            "Eski Firma Yeni Ürün",
            "Yeni Firma Eski Ürün",
            "Yeni Firma Yeni Ürün",
            "Eski Firma Eski Ürün",
            "Kalem Açıklama",
            "T.E. Evrak No",
            "T.E. Durumu",
            "T.E. Miktarı",
        ),
    ),
    SheetRegistry.MAMUL_STOK: _contract(
        SheetRegistry.MAMUL_STOK,
        (
            "Ürün Kodu",
            "Ürün Adı",
            "Birim",
            "Stok Miktarı",
            "Satış Sipariş Miktarı",
            "Rezerve Miktarı",
            "Bloke Miktarı",
            "Kullanılabilir Miktar",
            "Tav Durumu",
            "Depo",
            "Kalite",
            "Raf No",
            "Lot No",
            "Şarj No",
            "Çap",
            "Birim 2",
            "Kat Sayı 2",
            "Lot Açıklama",
            "Tedarikçi Grubu",
            "Net KG",
            "Ambalaj Cinsi",
            "Etiket",
            "Bloke Açıklama",
            "Bloke Açıklama (Karar)",
            "Rezerve Açıklama",
            "Müşteri Şipariş No Basılsın mı",
            "Müşteri Sipariş No",
            "Sayım Miktarı",
        ),
    ),
    SheetRegistry.URETIM_ICI_KAZAN: _contract(
        SheetRegistry.URETIM_ICI_KAZAN, _URETIM_ICI_COLUMNS
    ),
    SheetRegistry.URETIM_MAKINE_ICLERI: _contract(
        SheetRegistry.URETIM_MAKINE_ICLERI, _URETIM_ICI_COLUMNS
    ),
    SheetRegistry.FASON_STOK: _contract(
        SheetRegistry.FASON_STOK,
        _FASON_SHARED_COLUMNS_PREFIX
        + (
            "Gönderim Tarihi",
            "Termin Tarihi",
            "Emniyet Sertliği",
            "Kaplama",
            "Hammadde",
            "İş Emri No",
            "Lot No",
        ),
    ),
    SheetRegistry.FASON_ONAY: _contract(
        SheetRegistry.FASON_ONAY,
        _FASON_SHARED_COLUMNS_PREFIX
        + (
            "Giriş Tarihi",
            "Termin Tarihi",
            "Emniyet Sertliği",
            "Kaplama",
            "Hammadde",
            "İş Emri No",
            "Lot No",
            "Onaylayan",
            "Onay Tarihi",
            "Durum",
            "Seç",
            "Mastar Kontrolü Yapan",
            "Onay Süresi (Saat)",
            "Evrak No",
            "Şikayet No",
            "İstasyon",
            "Şüpheli İşlem Açıklama",
            "Şüp. İş. Hata Tipi",
        ),
    ),
    SheetRegistry.URUN_AGACI_YAPISI: _contract(
        SheetRegistry.URUN_AGACI_YAPISI,
        (
            "Mamul Kod",
            "Mamul Adı",
            "Birim",
            "Sipariş Var mı",
            "Açık Sipariş Miktarı",
            "SOM YRM Kod",
            "SOM YRM Ad",
            "SOMSAN YRM Kod",
            "SOMSAN YRM Ad",
            "HMD Kod",
            "HMD Ad",
            "Senaryo",
            "Güven",
            "Kaynak",
            "Kontrol Durumu",
            "Sistematik Kategori",
            "Marka",
            "Net Gram",
            "Brüt Gram",
            "Reçete Sayısı",
            "Rota Sayısı",
        ),
    ),
    SheetRegistry.TUKETIM_OZETI: _contract(
        SheetRegistry.TUKETIM_OZETI,
        (
            "Mamul Kod",
            "Mamul Adı",
            "İş Emri No",
            "Lot No",
            "Yarı Mamul Kod",
            "Yarı Mamul Adı",
            "Miktar",
            "Tarih",
            "Birim",
            "Hammadde",
            "Hammadde Adı",
            "Yarı Mamul Lot",
            "nkodisemri",
            "nkodmakine",
            "nkodoperator",
            "ckalite",
            "ctavdurumu",
            "ctedarikcigrubu",
            "ccap",
            "coperator",
            "cmakine",
        ),
    ),
    SheetRegistry.GECMIS_SOMSAN_SOM: _contract(
        SheetRegistry.GECMIS_SOMSAN_SOM,
        (
            "Dönüşüm Lot",
            "SOM Son YRM Kod",
            "SOM Son YRM Ad",
            "Somsan Lot",
            "Somsan Son YRM Kod",
            "Somsan Son YRM Ad",
            "HMD Kod",
            "HMD Ad",
            "Senaryo",
        ),
    ),
}


def get_contract(sheet_name: str) -> SheetContract:
    """Return the SheetContract for ``sheet_name``."""
    return SHEET_CONTRACTS[sheet_name]


def all_contracts() -> Tuple[SheetContract, ...]:
    """Return all defined SheetContract instances."""
    return tuple(SHEET_CONTRACTS.values())
