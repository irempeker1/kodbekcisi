"""Denetim sonuclarini bicimlendiren ve dosyaya kaydeden modul."""
import os
def rapor_metni_olustur(klasor, sonuc, puan):
    """Denetim verilerinden okunakli ozet raporu uretir."""
    return "\n".join([
        f"Klasor: {klasor} | Uyum Puani: {puan}/100",
        f"Dosya: {sonuc['dosya']} | Toplam Satir: {sonuc['satir']}/100",
        f"Sinif: {sonuc['sinif']} | try/except: {sonuc['hata']}",
        f"Global: {sonuc['global']} | Docstringli dosya: {sonuc['doc']}",
    ])
def rapor_kaydet(metin, yol="data/denetim_raporu.txt"):
    """Olusturulan raporu belirtilen metin dosyasina kaydeder."""
    try:
        os.makedirs(os.path.dirname(yol), exist_ok=True)
        with open(yol, "w", encoding="utf-8") as f:
            f.write(metin + "\n")
        return True
    except OSError:
        return False