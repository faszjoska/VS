import tkinter as tk
from tkinter import messagebox
import random
import string

def bekuld():
    nev = nev_entry.get()
    elerhetoseg = elerhetoseg_entry.get()
    panasz = panasz_text.get("1.0", tk.END).strip()
    azonosito = ''.join(random.choices(string.ascii_letters + string.digits, k=8))


    if not nev or not elerhetoseg or not panasz:
        messagebox.showwarning("Hiányzó adat", "Kérlek, tölts ki minden mezőt!")
        return

    # Itt lehetne adatokat menteni vagy továbbítani
    messagebox.showinfo("Sikeres beküldés", "Köszönjük a visszajelzést!")
    bekuldfile=[nev, elerhetoseg, panasz]
    try:
        with open("c:\\Users\\kaloc\\Desktop\\panaszok.txt", "a", encoding="utf-8") as f:
            f.write(f"Azonosító: {azonosito}\n")
            f.write(f"Név: {bekuldfile[0]}\nElérhetőség: {bekuldfile[1]}\nPanasz: {bekuldfile[2]}\n{'-'*40}\n")
    except IOError as hiba:
         messagebox.showwarning("Hiba", f"Nem sikerült menteni a panaszt: {hiba}")
    # Mezők ürítése
    nev_entry.delete(0, tk.END)
    elerhetoseg_entry.delete(0, tk.END)
    panasz_text.delete("1.0", tk.END)

# Ablak létrehozása
ablak = tk.Tk()
ablak.title("Ügyfélpanasz beküldése")
ablak.geometry("400x300")

# Név
tk.Label(ablak, text="Név:").pack(anchor="w", padx=10, pady=(10, 0))
nev_entry = tk.Entry(ablak, width=50)
nev_entry.pack(padx=10)

# Elérhetőség
tk.Label(ablak, text="Elérhetőség (email vagy telefonszám):").pack(anchor="w", padx=10, pady=(10, 0))
elerhetoseg_entry = tk.Entry(ablak, width=50)
elerhetoseg_entry.pack(padx=10)

# Panasz
tk.Label(ablak, text="Panasz:").pack(anchor="w", padx=10, pady=(10, 0))
panasz_text = tk.Text(ablak, height=5, width=50)
panasz_text.pack(padx=10)

# Beküldés gomb
tk.Button(ablak, text="Beküldés", command=bekuld).pack(pady=10)

ablak.mainloop()