"""Proje dosyalarini yonerge kurallarina gore denetleyen modul."""
import os
MAKS_SATIR = 100

class KodDenetleyici:
    """Python projelerini satir ve yapi kurallarina gore inceler."""
    def __init__(self, klasor):
        """Denetlenecek klasor yolunu ve sayaclari baslatir."""
        self.klasor = klasor
        self.sonuc = {"dosya": 0, "satir": 0, "sinif": 0, "hata": 0, "global": 0, "doc": 0}
    def dosya_incele(self, yol):
        """Tek bir Python dosyasini okuyup kurallari sayar."""
        try:
            with open(yol, "r", encoding="utf-8") as f:
                satirlar = f.readlines()
        except OSError:
            return
        self.sonuc["dosya"] += 1
        self.sonuc["satir"] += len(satirlar)
        for s in satirlar:
            t = s.lstrip()
            self.sonuc["sinif"] += 1 if t.startswith("class ") else 0
            self.sonuc["hata"] += 1 if t.startswith("try:") else 0
            self.sonuc["global"] += 1 if t.startswith("global ") else 0
        self.sonuc["doc"] += 1 if '"""' in "".join(satirlar) else 0
    def tara(self):
        """Klasordeki tum .py dosyalarini tarar ve puani dondurur."""
        for kok, _, dosyalar in os.walk(self.klasor):
            for ad in dosyalar:
                if ad.endswith(".py"):
                    self.dosya_incele(os.path.join(kok, ad))
        return self.puan_hesapla()
    def puan_hesapla(self):
        """Toplanan verilere gore 100 uzerinden uyum puani hesaplar."""
        s = self.sonuc
        puan = (25 if 0 < s["satir"] <= MAKS_SATIR else 0) + (20 if s["sinif"] >= 1 else 0)
        puan += (20 if s["hata"] >= 1 else 0) + (15 if s["global"] == 0 else 0)
        readme = os.path.isfile(os.path.join(self.klasor, "README.md"))
        return puan + (20 if readme and s["doc"] == s["dosya"] and s["dosya"] > 0 else 0)