"""KodBekcisi uygulamasinin ana baslangic noktasi."""
import os
from src.denetleyici import KodDenetleyici
from src.rapor import rapor_metni_olustur, rapor_kaydet
def main():
    """Kullanicidan klasor alir, denetimi baslatir ve raporu kaydeder."""
    while True:
        secim = input("\n[1] Klasor tara  [2] Cikis: ").strip()
        if secim == "2":
            break
        if secim != "1":
            print("Gecersiz secim, 1 veya 2 giriniz.")
            continue
        yol = input("Klasor yolu (mevcut klasor icin '.'): ").strip() or "."
        if not os.path.isdir(yol):
            print("Hata: Gecerli bir klasor bulunamadi.")
            continue
        denetci = KodDenetleyici(yol)
        puan = denetci.tara()
        rapor = rapor_metni_olustur(yol, denetci.sonuc, puan)
        print("\n" + rapor)
        print("Rapor kaydedildi." if rapor_kaydet(rapor) else "Rapor kaydedilemedi.")
if __name__ == "__main__":
    main()