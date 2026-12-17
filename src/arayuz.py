"""KodBekcisi icin Tkinter masaustu arayuzu modulu."""
import os
import tkinter as tk
from tkinter import filedialog, messagebox
from src.denetleyici import KodDenetleyici, MAKS_SATIR
from src.rapor import rapor_kaydet, rapor_metni_olustur


def arayuzu_baslat():
    """Ana pencereyi olusturur ve kullanici etkilesimini yonetir."""
    pencere = tk.Tk()
    pencere.title("KodBekcisi - Proje Denetleyicisi")
    pencere.geometry("520x340")

    tk.Label(pencere, text="Proje Klasoru:", font=("Arial", 10, "bold")).pack(pady=(12, 4))
    yol_giris = tk.Entry(pencere, width=55)
    yol_giris.insert(0, ".")
    yol_giris.pack(pady=4)

    sonuc_kutusu = tk.Text(pencere, height=8, width=60)

    def klasor_sec():
        secilen = filedialog.askdirectory()
        if secilen:
            yol_giris.delete(0, tk.END)
            yol_giris.insert(0, secilen)

    def denetle():
        yol = yol_giris.get().strip() or "."
        if not os.path.isdir(yol):
            messagebox.showwarning("Uyari", "Gecerli bir klasor yolu secin.")
            return
        denetci = KodDenetleyici(yol)
        puan = denetci.tara()
        metin = rapor_metni_olustur(yol, denetci.sonuc, puan, MAKS_SATIR)
        durum = rapor_kaydet(metin)
        sonuc_kutusu.delete("1.0", tk.END)
        sonuc_kutusu.insert(tk.END, metin + "\n\n" + durum)

    buton_cerceve = tk.Frame(pencere)
    buton_cerceve.pack(pady=8)
    tk.Button(buton_cerceve, text="Klasor Sec", command=klasor_sec, width=14).pack(side=tk.LEFT, padx=6)
    tk.Button(buton_cerceve, text="Denetle", command=denetle, width=14, bg="#1E3A5F", fg="white").pack(side=tk.LEFT, padx=6)
    sonuc_kutusu.pack(pady=8, padx=12)
    pencere.mainloop()