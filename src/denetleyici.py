"""Proje dosyalarini tarayan ve kural puanini hesaplayan modul."""
import os

MAKS_SATIR = 1000


class KodDenetleyici:
    """Python dosyalarini Programlama 1 kurallarina gore denetler."""

    def __init__(self, klasor_yolu):
        self.klasor_yolu = klasor_yolu
        self.sonuc = {
            "dosya": 0, "satir": 0, "sinif": 0,
            "try": 0, "global": 0, "docstring": 0,
        }

    def dosya_incele(self, dosya_yolu):
        """Tek bir .py dosyasini acar ve metrikleri sayar."""
        try:
            with open(dosya_yolu, "r", encoding="utf-8") as dosya:
                satirlar = dosya.readlines()
        except OSError:
            return
        self.sonuc["dosya"] += 1
        self.sonuc["satir"] += len(satirlar)
        doc_var = False
        for s in satirlar:
            t = s.lstrip()
            if t.startswith("class "):
                self.sonuc["sinif"] += 1
            elif t.startswith(("try:", "except")):
                self.sonuc["try"] += 1
            elif t.startswith("global "):
                self.sonuc["global"] += 1
            if '"""' in t or "'''" in t:
                doc_var = True
        if doc_var:
            self.sonuc["docstring"] += 1

    def tara(self):
        """Klasordeki tum .py dosyalarini tarar ve puani dondurur."""
        for kok, _, dosyalar in os.walk(self.klasor_yolu):
            for ad in dosyalar:
                if ad.endswith(".py"):
                    self.dosya_incele(os.path.join(kok, ad))
        return self.puan_hesapla()

    def puan_hesapla(self):
        """Toplanan metriklere gore 100 uzerinden puan hesaplar."""
        puan = 0
        if 0 < self.sonuc["satir"] <= MAKS_SATIR:
            puan += 25
        if self.sonuc["sinif"] >= 1:
            puan += 20
        if self.sonuc["try"] >= 1:
            puan += 20
        if self.sonuc["global"] == 0:
            puan += 15
        readme = os.path.isfile(os.path.join(self.klasor_yolu, "README.md"))
        if readme and self.sonuc["docstring"] >= 1:
            puan += 20
        return puan