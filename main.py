import tkinter as tk
from tkinter import messagebox

# Roma -> Arap çeviri fonksiyonu
def roman_to_int(s):
    roman_numerals = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }

    # Geçerli Roma rakamlarını kontrol eden kurallar
    import re
    pattern = re.compile(
        r"^M{0,4}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$"
    )
    if not pattern.match(s):
        raise ValueError("Geçersiz Roma rakamı!")

    i, total = 0, 0
    while i < len(s):
        if i+1 < len(s) and roman_numerals[s[i]] < roman_numerals[s[i+1]]:
            total += roman_numerals[s[i+1]] - roman_numerals[s[i]]
            i += 2
        else:
            total += roman_numerals[s[i]]
            i += 1

    if not (1 <= total <= 4999):
        raise ValueError("Sayı 1 ile 4999 arasında olmalı!")

    return total

# GUI fonksiyonu
def convert():
    roman_number = entry.get().upper().strip()
    try:
        result = roman_to_int(roman_number)
        messagebox.showinfo("Sonuç", f"{roman_number} = {result}")
    except ValueError as e:
        messagebox.showerror("Hata", str(e))

# Tkinter arayüzü
root = tk.Tk()
root.title("Roma -> Arap Sayı Çevirici")
root.geometry("400x200")

label = tk.Label(root, text="Roma rakamını giriniz:", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 14))
entry.pack(pady=5)

button = tk.Button(root, text="Çevir", command=convert, font=("Arial", 12))
button.pack(pady=10)

root.mainloop()
