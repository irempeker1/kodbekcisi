"""Denetim sonucunu metne ceviren ve dosyaya kaydeden modul."""
import os


def rapor_metni_olustur(yol, sonuc, puan, maks_satir=1000):
    """Denetim sonuclarindan okunabilir bir ozet metni uretir."""
    return (
        f"Klasor: {yol} | Uyum Puani: {puan}/100\n"
        f"Dosya: {sonuc['dosya']} | Toplam Satir: {sonuc['satir']}/{maks_satir}\n"
        f"Sinif: {sonuc['sinif']} | try/except: {sonuc['try']}\n"
        f"Global: {sonuc['global']} | Docstringli dosya: {sonuc['docstring']}"
    )


def rapor_kaydet(metin):
    """Hazirlanan raporu data/denetim_raporu.txt dosyasina yazar."""
    try:
        os.makedirs("data", exist_ok=True)
        with open("data/denetim_raporu.txt", "w", encoding="utf-8") as f:
            f.write(metin + "\n")
        return "Rapor data/denetim_raporu.txt dosyasina kaydedildi."
    except OSError:
        return "Rapor dosyaya kaydedilemedi."