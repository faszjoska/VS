import tkinter as tk
from tkinter import messagebox
import random
import string

def bekuld():
    nev = nev_entry.get()
    email = email_entry.get()
    telefonszam = telefonszam_entry.get()
    panasz = panasz_text.get("1.0", tk.END).strip()
    azonosito = ''.join(random.choices(string.ascii_letters + string.digits, k=8))


    if not nev or not email or not telefonszam or not panasz:
        messagebox.showwarning("Hiányzó adat", "Kérlek, tölts ki minden mezőt!")
        return

    # Itt lehetne adatokat menteni vagy továbbítani
    messagebox.showinfo("Sikeres beküldés", "Köszönjük a visszajelzést!")
    bekuldfile=[nev, email, telefonszam, panasz]
    try:
        with open("c:\\Users\\kaloc\\Desktop\\panaszok.txt", "a", encoding="utf-8") as f:
            f.write(f"Azonosító: {azonosito}\n")
            f.write(f"Név: {bekuldfile[0]}\nEmail: {bekuldfile[1]}\nTelefonszám: {bekuldfile[2]}\nPanasz: {bekuldfile[3]}\n{'-'*40}\n")
    except IOError as hiba:
         messagebox.showwarning("Hiba", f"Nem sikerült menteni a panaszt: {hiba}")
    # Mezők ürítése
    nev_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    telefonszam_entry.delete(0, tk.END)
    panasz_text.delete("1.0", tk.END)

# Ablak létrehozása
ablak = tk.Tk()
ablak.title("Ügyfélpanasz beküldése")
ablak.geometry("400x300")

# Név
tk.Label(ablak, text="Név:").pack(anchor="w", padx=10, pady=(10, 0))
nev_entry = tk.Entry(ablak, width=50)
nev_entry.pack(padx=10)

# Email
tk.Label(ablak, text="Email:").pack(anchor="w", padx=10, pady=(10, 0))
email_entry = tk.Entry(ablak, width=50)
email_entry.pack(padx=10)

# Telefonszám
tk.Label(ablak, text="Telefonszám:").pack(anchor="w", padx=10, pady=(10, 0))
telefonszam_entry = tk.Entry(ablak, width=50)
telefonszam_entry.pack(padx=10)

# Panasz
tk.Label(ablak, text="Panasz:").pack(anchor="w", padx=10, pady=(10, 0))
panasz_text = tk.Text(ablak, height=5, width=50)
panasz_text.pack(padx=10)

# Beküldés gomb
tk.Button(ablak, text="Beküldés", command=bekuld).pack(pady=10)

ablak.mainloop()