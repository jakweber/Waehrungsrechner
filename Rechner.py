import tkinter as tk
from tkinter import ttk

# einfache feste Wechselkurse
RATES = {
    "Euro": 1.0,
    "Yen": 157.0,
    "SEK": 11.3
}

def convert():
    amount = float(entry_amount.get())
    from_currency = combo_from.get()
    to_currency = combo_to.get()

    result = amount / RATES[from_currency] * RATES[to_currency]
    label_result.config(text=f"Ergebnis: {result:.2f}")

root = tk.Tk()
root.title("Währungsrechner")

entry_amount = ttk.Entry(root)
entry_amount.pack(pady=5)
entry_amount.insert(0, "1")

combo_from = ttk.Combobox(root, values=list(RATES.keys()))
combo_from.pack()
combo_from.set("Euro")

combo_to = ttk.Combobox(root, values=list(RATES.keys()))
combo_to.pack()
combo_to.set("Yen")

btn_convert = ttk.Button(root, text="Umrechnen", command=convert)
btn_convert.pack(pady=5)

label_result = ttk.Label(root, text="Ergebnis:")
label_result.pack()

root.mainloop()
