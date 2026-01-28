import tkinter as tk
from tkinter import ttk

# -----------------------------
# Wechselkurse (Basis: Euro)
# -----------------------------
RATES = {
    "Euro": 1.0,
    "Yen": 157.0,
    "SEK": 11.3,
    "USD": 1.09
}

# -----------------------------
# Sprachdefinitionen
# -----------------------------
LANGUAGES = {
    "DE": {
        "title": "Währungsrechner",
        "amount": "Betrag",
        "from": "Von",
        "to": "Nach",
        "convert": "Umrechnen",
        "result": "Ergebnis:",
        "reset": "Zurücksetzen",
        "language": "Sprache wechseln"
    },
    "EN": {
        "title": "Currency Converter",
        "amount": "Amount",
        "from": "From",
        "to": "To",
        "convert": "Convert",
        "result": "Result:",
        "reset": "Reset",
        "language": "Switch language"
    }
}

current_lang = "DE"

# -----------------------------
# Funktionen
# -----------------------------
def convert():
    try:
        amount = float(entry_amount.get())
        from_currency = combo_from.get()
        to_currency = combo_to.get()

        result = amount / RATES[from_currency] * RATES[to_currency]
        label_result.config(
            text=f"{LANGUAGES[current_lang]['result']} {result:.2f}"
        )
    except ValueError:
        label_result.config(text="Ungültige Eingabe / Invalid input")

def reset():
    entry_amount.delete(0, tk.END)
    entry_amount.insert(0, "1")
    label_result.config(text=LANGUAGES[current_lang]["result"])

def switch_language():
    global current_lang
    current_lang = "EN" if current_lang == "DE" else "DE"
    texts = LANGUAGES[current_lang]

    root.title(texts["title"])
    label_amount.config(text=texts["amount"])
    label_from.config(text=texts["from"])
    label_to.config(text=texts["to"])
    btn_convert.config(text=texts["convert"])
    btn_reset.config(text=texts["reset"])
    btn_language.config(text=texts["language"])
    label_result.config(text=texts["result"])

# -----------------------------
# GUI
# -----------------------------
root = tk.Tk()
root.title(LANGUAGES[current_lang]["title"])
root.geometry("300x300")

frame = ttk.Frame(root, padding=10)
frame.pack(fill="both", expand=True)

label_amount = ttk.Label(frame, text=LANGUAGES[current_lang]["amount"])
label_amount.pack()

entry_amount = ttk.Entry(frame)
entry_amount.pack(pady=5)
entry_amount.insert(0, "1")

label_from = ttk.Label(frame, text=LANGUAGES[current_lang]["from"])
label_from.pack()

combo_from = ttk.Combobox(frame, values=list(RATES.keys()), state="readonly")
combo_from.pack()
combo_from.set("Euro")

label_to = ttk.Label(frame, text=LANGUAGES[current_lang]["to"])
label_to.pack()

combo_to = ttk.Combobox(frame, values=list(RATES.keys()), state="readonly")
combo_to.pack()
combo_to.set("Yen")

btn_convert = ttk.Button(frame, text=LANGUAGES[current_lang]["convert"], command=convert)
btn_convert.pack(pady=5)

label_result = ttk.Label(frame, text=LANGUAGES[current_lang]["result"])
label_result.pack(pady=5)

btn_reset = ttk.Button(frame, text=LANGUAGES[current_lang]["reset"], command=reset)
btn_reset.pack(pady=5)

btn_language = ttk.Button(
    frame,
    text=LANGUAGES[current_lang]["language"],
    command=switch_language
)
btn_language.pack(pady=5)

root.mainloop()
