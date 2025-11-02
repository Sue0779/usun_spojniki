#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re
import tkinter as tk
from tkinter import filedialog, messagebox

NBSP = "\u00A0"
ONE_LETTER = r"[aiouwzAIUOWZ]"

def fix_widows(text: str) -> str:
    pattern = rf"(?:(?<=\s)|^)\b({ONE_LETTER})\s+"
    return re.sub(pattern, rf"\1{NBSP}", text)

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Usuń wiszące spójniki")
        self.geometry("560x420")
        self.minsize(480, 360)

        top = tk.Frame(self); top.pack(side=tk.TOP, fill=tk.X, padx=12, pady=8)
        self.btn_open  = tk.Button(top, text="Wczytaj plik…", command=self.open_file)
        self.btn_save  = tk.Button(top, text="Zapisz jako…", command=self.save_file, state=tk.DISABLED)
        self.btn_fix   = tk.Button(top, text="Przetwórz", command=self.do_fix, state=tk.DISABLED)
        self.btn_open.pack(side=tk.LEFT, padx=4)
        self.btn_fix.pack(side=tk.LEFT, padx=4)
        self.btn_save.pack(side=tk.LEFT, padx=4)

        self.text = tk.Text(self, wrap="word", undo=True)
        self.text.pack(expand=True, fill=tk.BOTH, padx=12, pady=8)

        self.status = tk.Label(self, anchor="w")
        self.status.pack(side=tk.BOTTOM, fill=tk.X, padx=12, pady=(0,8))
        self._path = None

    def open_file(self):
        path = filedialog.askopenfilename(
            title="Wybierz plik tekstowy",
            filetypes=[("Pliki tekstowe", "*.txt"), ("Wszystkie pliki", "*.*")]
        )
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            self.text.delete("1.0", tk.END)
            self.text.insert("1.0", content)
            self._path = path
            self.btn_fix.config(state=tk.NORMAL)
            self.btn_save.config(state=tk.NORMAL)
            self.status.config(text=f"Otwarto: {path}")
        except Exception as e:
            messagebox.showerror("Błąd", f"Nie udało się wczytać pliku:\n{e}")

    def do_fix(self):
        raw = self.text.get("1.0", tk.END)
        fixed = fix_widows(raw)
        self.text.delete("1.0", tk.END)
        self.text.insert("1.0", fixed)
        self.status.config(text="Zastosowano: niełamliwe spacje po jednoliterowych spójnikach.")

    def save_file(self):
        path = filedialog.asksaveasfilename(
            title="Zapisz jako",
            defaultextension=".txt",
            filetypes=[("Pliki tekstowe", "*.txt"), ("Wszystkie pliki", "*.*")]
        )
        if not path:
            return
        try:
            data = self.text.get("1.0", tk.END)
            with open(path, "w", encoding="utf-8") as f:
                f.write(data)
            self.status.config(text=f"Zapisano: {path}")
        except Exception as e:
            messagebox.showerror("Błąd", f"Nie udało się zapisać pliku:\n{e}")

if __name__ == "__main__":
    App().mainloop()
