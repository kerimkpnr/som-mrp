"""Central registry of sheet names expected in the SOM MRP source workbook.

Sheet names are defined here once so no other module hardcodes them.

Values were corrected in TASK-003 against the real workbook
(data/input/mrp çalışması 17.07.2026.xlsx) — see
docs/TASK-003_WORKBOOK_SCHEMA.md for the full discovery report and the
registry diff. Most entries only differed in casing from the source
sheet names; none were removed.
"""

from typing import List


class SheetRegistry:
    """Single source of truth for expected MRP workbook sheet names."""

    SOMSAN_HMD_YRM = "Somsan HMD-YRM"
    SOM_HMD_YRM = "Som HMD-YRM"
    YI_SIPARIS = "Yi Sipariş"
    YD_SIPARIS = "YD Sipariş"
    YI_ONGORU = "Yİ Öngörü"
    ACIK_SATIN_ALMA_SIPARISLERI = "açık satın alma siparişleri"
    MAMUL_STOK = "mamul stok"
    URETIM_ICI_KAZAN = "üretim içi kazan"
    URETIM_MAKINE_ICLERI = "üretim makine içleri"
    FASON_STOK = "fason stok"
    FASON_ONAY = "fason onay"
    URUN_AGACI_YAPISI = "ürün ağacı yapısı"
    TUKETIM_OZETI = "tüketim özet"
    GECMIS_SOMSAN_SOM = "geçmiş somsan-som"
    SATIN_ALMA_GECMISI = "satın alma geçmiş"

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
            cls.SATIN_ALMA_GECMISI,
        ]
