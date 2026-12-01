"""Z24 – Logaritmy (grafická aplikace, tkinter – součást Pythonu)
Záložka 1: výpočet neznámé z logaritmické rovnice
Záložka 2: převod čísla na logaritmus
Záložka 3: věty o logaritmech
"""
import math
import tkinter as tk
from tkinter import ttk
 
 
def cislo(text, nazev):
    """Převede text na číslo (povoluje čárku i zlomek 1/2)."""
    s = text.strip().replace(",", ".")
    if not s:
        raise ValueError(f"Vyplň hodnotu {nazev}.")
    try:
        if "/" in s:
            a, b = s.split("/")
            return float(a) / float(b)
        return float(s)
    except (ValueError, ZeroDivisionError):
        raise ValueError(f"Hodnota {nazev} není platné číslo.")
 
 
def zaklad(text):
    a = cislo(text, "a")
    if a <= 0 or a == 1:
        raise ValueError("Základ musí splňovat a > 0 a a ≠ 1.")
    return a
 
 
def fmt(x):
    return str(int(round(x))) if abs(x - round(x)) < 1e-9 else f"{x:.6g}"
 
 
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Logaritmy")
        self.geometry("512x512")
        self.minsize(512, 512)
 
        nb = ttk.Notebook(self)
        nb.pack(fill="both", expand=True, padx=8, pady=8)
        self.t1, self.t2, self.t3 = (ttk.Frame(nb, padding=14) for _ in range(3))
        nb.add(self.t1, text="1) Rovnice")
        nb.add(self.t2, text="2) Číslo → logaritmus")
        nb.add(self.t3, text="3) Věty o logaritmech")
 
        self.build_rovnice()
        self.build_cislo()
        self.build_vety()
 
    # ------------------------------------------------------------ záložka 1
    def build_rovnice(self):
        f = self.t1
        ttk.Label(f, text="Rovnice:  log_a( k·x + q ) = b",
                  font=("Segoe UI", 13, "bold")).pack(anchor="w")
        ttk.Label(f, text="Vyber neznámou:").pack(anchor="w", pady=(10, 2))
 
        self.neznama = tk.StringVar(value="x")
        r = ttk.Frame(f)
        r.pack(anchor="w")
        for txt, val in (("x (argument)", "x"), ("a (základ)", "a"),
                         ("b (výsledek)", "b")):
            ttk.Radiobutton(r, text=txt, value=val, variable=self.neznama,
                            command=self.prepni).pack(side="left", padx=(0, 14))
 
        self.pole = ttk.Frame(f)
        self.pole.pack(anchor="w", pady=14)
        self.vars, self.radky = {}, {}
        popisy = {
            "a": "základ a:",
            "k": "koeficient k (u x):",
            "q": "absolutní člen q:",
            "b": "výsledek b:",
            "c": "argument c (číslo v závorce):",
        }
        for i, (key, txt) in enumerate(popisy.items()):
            lab = ttk.Label(self.pole, text=txt, width=28)
            self.vars[key] = tk.StringVar()
            ent = ttk.Entry(self.pole, textvariable=self.vars[key], width=14)
            lab.grid(row=i, column=0, sticky="w", pady=3)
            ent.grid(row=i, column=1, pady=3)
            self.radky[key] = (lab, ent)
 
        ttk.Button(f, text="Vypočítat", command=self.pocitej_rovnici).pack(anchor="w")
        self.vysl1 = tk.Text(f, height=8, wrap="word", font=("Consolas", 11),
                             state="disabled", relief="flat", bg="#f4f4f4")
        self.vysl1.pack(fill="both", expand=True, pady=(12, 0))
        self.prepni()
 
    def prepni(self):
        pouzite = {"x": ["a", "k", "q", "b"],
                   "a": ["c", "b"],
                   "b": ["a", "c"]}[self.neznama.get()]
        for key, (lab, ent) in self.radky.items():
            if key in pouzite:
                lab.grid()
                ent.grid()
            else:
                lab.grid_remove()
                ent.grid_remove()
        self.vypis(self.vysl1, "")
 
    def pocitej_rovnici(self):
        v = {k: s.get() for k, s in self.vars.items()}
        try:
            u = self.neznama.get()
            if u == "x":
                a, k = zaklad(v["a"]), cislo(v["k"], "k")
                q, b = cislo(v["q"], "q"), cislo(v["b"], "b")
                if k == 0:
                    raise ValueError("k = 0 – rovnice neobsahuje neznámou x.")
                arg = a ** b
                x = (arg - q) / k
                ok = k * x + q > 0
                txt = (f"log_{fmt(a)}({fmt(k)}x + {fmt(q)}) = {fmt(b)}\n"
                       f"{fmt(k)}x + {fmt(q)} = {fmt(a)}^{fmt(b)} = {fmt(arg)}\n"
                       f"x = {fmt(x)}\n\n"
                       f"Zkouška: argument = {fmt(k * x + q)} "
                       f"{'> 0 ✓' if ok else '≤ 0 ✗ (rovnice nemá řešení)'}")
            elif u == "a":
                c, b = cislo(v["c"], "c"), cislo(v["b"], "b")
                if c <= 0:
                    raise ValueError("Argument musí být kladný (c > 0).")
                if b == 0:
                    raise ValueError("Výsledek b nesmí být 0.")
                a = c ** (1 / b)
                txt = (f"log_a({fmt(c)}) = {fmt(b)}  ⇒  a^{fmt(b)} = {fmt(c)}\n"
                       f"a = {fmt(c)}^(1/{fmt(b)}) = {fmt(a)}")
                if abs(a - 1) < 1e-12:
                    txt += "\n\nZákladu a = 1 nevyhovuje (a ≠ 1)."
            else:
                a, c = zaklad(v["a"]), cislo(v["c"], "c")
                if c <= 0:
                    raise ValueError("Argument musí být kladný (c > 0).")
                b = math.log(c) / math.log(a)
                txt = (f"log_{fmt(a)}({fmt(c)}) = ln({fmt(c)}) / ln({fmt(a)})\n"
                       f"b = {fmt(b)}")
            self.vypis(self.vysl1, txt)
        except ValueError as e:
            self.vypis(self.vysl1, "Chyba: " + str(e))
 
    # ------------------------------------------------------------ záložka 2
    def build_cislo(self):
        f = self.t2
        ttk.Label(f, text="Číslo zapsané jako logaritmus:  c = log_a( a^c )",
                  font=("Segoe UI", 13, "bold")).pack(anchor="w")
        g = ttk.Frame(f)
        g.pack(anchor="w", pady=16)
        self.c2, self.a2 = tk.StringVar(), tk.StringVar()
        ttk.Label(g, text="číslo c:", width=12).grid(row=0, column=0, sticky="w", pady=3)
        ttk.Entry(g, textvariable=self.c2, width=14).grid(row=0, column=1)
        ttk.Label(g, text="základ a:", width=12).grid(row=1, column=0, sticky="w", pady=3)
        ttk.Entry(g, textvariable=self.a2, width=14).grid(row=1, column=1)
        ttk.Button(f, text="Převést na logaritmus",
                   command=self.pocitej_cislo).pack(anchor="w")
        self.vysl2 = tk.Text(f, height=6, wrap="word", font=("Consolas", 12),
                             state="disabled", relief="flat", bg="#f4f4f4")
        self.vysl2.pack(fill="both", expand=True, pady=(12, 0))
 
    def pocitej_cislo(self):
        try:
            c = cislo(self.c2.get(), "c")
            a = zaklad(self.a2.get())
            arg = a ** c
            self.vypis(self.vysl2,
                       f"{fmt(c)} = log_{fmt(a)}({fmt(a)}^{fmt(c)})"
                       f" = log_{fmt(a)}({fmt(arg)})")
        except ValueError as e:
            self.vypis(self.vysl2, "Chyba: " + str(e))
 
    # ------------------------------------------------------------ záložka 3
    def build_vety(self):
        txt = tk.Text(self.t3, wrap="word", font=("Segoe UI", 12),
                      relief="flat", bg="#f4f4f4", padx=10, pady=10)
        txt.pack(fill="both", expand=True)
        txt.insert("1.0", (
            "Věty o logaritmech\n"
            "(a > 0, a ≠ 1, x > 0, y > 0, r ∈ ℝ)\n\n"
            "1) Logaritmus součinu – sčítání logaritmů\n"
            "      log_a(x · y) = log_a(x) + log_a(y)\n\n"
            "2) Logaritmus podílu – odčítání logaritmů\n"
            "      log_a(x / y) = log_a(x) − log_a(y)\n\n"
            "3) Logaritmus mocniny\n"
            "      log_a(x^r) = r · log_a(x)\n\n"
            "Další užitečné vztahy\n"
            "      log_a(1) = 0          log_a(a) = 1\n"
            "      a^(log_a x) = x       log_a(a^x) = x\n"
            "      log_a(x) = log_b(x) / log_b(a)   (změna základu)\n"))
        txt.tag_add("nadpis", "1.0", "1.end")
        txt.tag_config("nadpis", font=("Segoe UI", 15, "bold"))
        txt.config(state="disabled")
 
    # ------------------------------------------------------------ pomocné
    @staticmethod
    def vypis(widget, text):
        widget.config(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", text)
        widget.config(state="disabled")
 
 
if __name__ == "__main__":
    App().mainloop()
