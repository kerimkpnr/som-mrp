"""Central registry of sheet names expected in the SOM MRP source workbook.

Sheet names are defined here once so no other module hardcodes them.
"""

from typing import List


class SheetRegistry:
    """Single source of truth for expected MRP workbook sheet names."""

    SOMSAN_HMD_YRM = "Somsan HMD-YRM"
    SOM_HMD_YRM = "Som HMD-YRM"
    YI_SIPARIS = "Yi Sipariş"
    YD_SIPARIS = "YD Sipariş"
    YI_ONGORU = "Yi Öngörü"
    ACIK_SATIN_ALMA_SIPARISLERI = "Açık Satın Alma Siparişleri"
    MAMUL_STOK = "Mamul Stok"
    URETIM_ICI_KAZAN = "Üretim İçi Kazan"
    URETIM_MAKINE_ICLERI = "Üretim Makine İçleri"
    FASON_STOK = "Fason Stok"
    FASON_ONAY = "Fason Onay"
    URUN_AGACI_YAPISI = "Ürün Ağacı Yapısı"
    TUKETIM_OZETI = "Tüketim Özeti"
    GECMIS_SOMSAN_SOM = "Geçmiş Somsan-SOM"

    @classmethod
    def all_sheets(cls) -> List[str]:
        """Return the full list of sheet names expected in the workbook."""
        return [
            cls.SOMSAN_HMD_YRM,
            cls.SOM_HMD_YRM,
            cls.YI_SIPARIS,
            cls.YD_SIPARIS,
            cls.YI_ONGORU,
            cls.ACIK_SATIN_ALMA_SIPARISLERI,
            cls.MAMUL_STOK,
            cls.URETIM_ICI_KAZAN,
            cls.URETIM_MAKINE_ICLERI,
            cls.FASON_STOK,
            cls.FASON_ONAY,
            cls.URUN_AGACI_YAPISI,
            cls.TUKETIM_OZETI,
            cls.GECMIS_SOMSAN_SOM,
        ]
