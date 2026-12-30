import math
import tkinter as tk
from tkinter import messagebox

# --- Hesaplama Fonksiyonları ---
def parallel_resistance(resistors):
    if not resistors or any(r <= 0 for r in resistors):
        raise ValueError("Direnç değerleri 0'dan büyük pozitif sayılar olmalıdır.")
    return 1 / sum(1 / r for r in resistors)

def rc_cutoff_frequency(resistance_ohm, capacitance_farad):
    if resistance_ohm <= 0 or capacitance_farad <= 0:
        raise ValueError("Direnç ve kapasitans değerleri pozitif olmalıdır.")
    return 1 / (2 * math.pi * resistance_ohm * capacitance_farad)

def series_capacitance(capacitors):
    if not capacitors or any(c <= 0 for c in capacitors):
        raise ValueError("Kapasitör değerleri 0'dan büyük pozitif sayılar olmalıdır.")
    return 1 / sum(1 / c for c in capacitors)

# --- Renk Paleti (Modern Dark Theme) ---
BG_DARK = "#0f172a"      # Ana arka plan
SIDEBAR_BG = "#1e293b"   # Sol menü
CARD_BG = "#1e293b"      # Kart arka planı
ACCENT = "#38bdf8"       # Mavi vurgu
ACCENT_HOVER = "#0284c7"
TEXT_MAIN = "#f8fafc"    # Beyaz yazı
TEXT_MUTED = "#94a3b8"   # Gri yardımcı yazı
INPUT_BG = "#0f172a"

class ElectronicsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Electronics Toolkit Pro")
        
        # Tam ekran (Pencereli büyütülmüş) başlat
        self.root.state("zoomed")
        self.root.configure(bg=BG_DARK)
        self.is_fullscreen = False
        self.root.bind("<F11>", self.toggle_fullscreen)
        self.root.bind("<Escape>", self.exit_fullscreen)

        self.current_mode = "parallel"
        self.history = []

        self.build_ui()
        self.select_mode("parallel")

    def toggle_fullscreen(self, event=None):
        self.is_fullscreen = not self.is_fullscreen
        self.root.attributes("-fullscreen", self.is_fullscreen)

    def exit_fullscreen(self, event=None):
        self.is_fullscreen = False
        self.root.attributes("-fullscreen", False)

    def build_ui(self):
        # --- Sol Menü (Sidebar) ---
        sidebar = tk.Frame(self.root, bg=SIDEBAR_BG, width=280)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar, text="⚡ ELECTRONICS\nTOOLKIT", bg=SIDEBAR_BG, fg=ACCENT,
            font=("Segoe UI", 18, "bold"), justify="left"
        ).pack(anchor="w", padx=25, pady=(35, 10))

        tk.Label(
            sidebar, text="HESAPLAMA ARAÇLARI", bg=SIDEBAR_BG, fg=TEXT_MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", padx=25, pady=(25, 10))

        self.nav_btns = {}
        modes = [
            ("parallel", "🔌  Paralel Direnç"),
            ("rc", "〰️  RC Kesim Frekansı"),
            ("series_cap", "🔋  Seri Kapasitans")
        ]
        for key, label in modes:
            btn = tk.Button(
                sidebar, text=label, bg=SIDEBAR_BG, fg=TEXT_MAIN,
                activebackground=BG_DARK, activeforeground=ACCENT,
                font=("Segoe UI", 12), bd=0, anchor="w", padx=25, pady=14,
                cursor="hand2", command=lambda k=key: self.select_mode(k)
            )
            btn.pack(fill="x", pady=2)
            self.nav_btns[key] = btn

        # Alt Bilgi & Tam Ekran Butonu
        bottom_frame = tk.Frame(sidebar, bg=SIDEBAR_BG)
        bottom_frame.pack(side="bottom", fill="x", padx=25, pady=25)

        tk.Button(
            bottom_frame, text="⛶ Tam Ekran (F11)", bg="#334155", fg=TEXT_MAIN,
            font=("Segoe UI", 10), bd=0, pady=10, cursor="hand2",
            command=self.toggle_fullscreen
        ).pack(fill="x", pady=(0, 10))

        tk.Label(
            bottom_frame, text="ESC: Tam ekrandan çık\nF11: Tam ekran aç/kapat",
            bg=SIDEBAR_BG, fg=TEXT_MUTED, font=("Segoe UI", 8), justify="left"
        ).pack(anchor="w")

        # --- Sağ Ana Alan (Dashboard) ---
        main_area = tk.Frame(self.root, bg=BG_DARK, padx=50, pady=40)
        main_area.pack(side="right", fill="both", expand=True)

        self.title_lbl = tk.Label(
            main_area, text="", bg=BG_DARK, fg=TEXT_MAIN,
            font=("Segoe UI", 28, "bold")
        )
        self.title_lbl.pack(anchor="w")

        self.desc_lbl = tk.Label(
            main_area, text="", bg=BG_DARK, fg=TEXT_MUTED,
            font=("Segoe UI", 12)
        )
        self.desc_lbl.pack(anchor="w", pady=(5, 30))

        # İki sütunlu içerik alanı (Sol: Girdi Kartı, Sağ: Sonuç Kartı)
        content_frame = tk.Frame(main_area, bg=BG_DARK)
        content_frame.pack(fill="x")

        # Girdi Kartı
        input_card = tk.Frame(content_frame, bg=CARD_BG, padx=30, pady=30)
        input_card.pack(side="left", fill="both", expand=True, padx=(0, 15))

        self.lbl1 = tk.Label(input_card, text="", bg=CARD_BG, fg=TEXT_MAIN, font=("Segoe UI", 11, "bold"))
        self.lbl1.pack(anchor="w", pady=(0, 8))
        self.entry1 = tk.Entry(
            input_card, bg=INPUT_BG, fg=TEXT_MAIN, insertbackground=ACCENT,
            font=("Segoe UI", 14), bd=0, relief="flat"
        )
        self.entry1.pack(fill="x", ipady=10, pady=(0, 20))
        self.entry1.bind("<Return>", lambda e: self.calculate())

        self.lbl2 = tk.Label(input_card, text="", bg=CARD_BG, fg=TEXT_MAIN, font=("Segoe UI", 11, "bold"))
        self.entry2 = tk.Entry(
            input_card, bg=INPUT_BG, fg=TEXT_MAIN, insertbackground=ACCENT,
            font=("Segoe UI", 14), bd=0, relief="flat"
        )
        self.entry2.bind("<Return>", lambda e: self.calculate())

        calc_btn = tk.Button(
            input_card, text="HESAPLA", bg=ACCENT, fg="#0f172a",
            activebackground=ACCENT_HOVER, activeforeground=TEXT_MAIN,
            font=("Segoe UI", 12, "bold"), bd=0, pady=12, cursor="hand2",
            command=self.calculate
        )
        calc_btn.pack(fill="x", pady=(15, 0))

        # Sonuç Kartı
        result_card = tk.Frame(content_frame, bg=CARD_BG, padx=30, pady=30, width=350)
        result_card.pack(side="right", fill="both", expand=True, padx=(15, 0))

        tk.Label(
            result_card, text="HESAPLAMA SONUCU", bg=CARD_BG, fg=TEXT_MUTED,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w")

        self.result_lbl = tk.Label(
            result_card, text="---", bg=CARD_BG, fg=ACCENT,
            font=("Segoe UI", 36, "bold")
        )
        self.result_lbl.pack(anchor="w", pady=(25, 10))

        self.unit_lbl = tk.Label(
            result_card, text="Değer girip Hesapla'ya basın", bg=CARD_BG, fg=TEXT_MUTED,
            font=("Segoe UI", 12)
        )
        self.unit_lbl.pack(anchor="w")

        # Hesaplama Geçmişi Bölümü
        tk.Label(
            main_area, text="SON HESAPLAMALAR", bg=BG_DARK, fg=TEXT_MUTED,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(40, 10))

        self.history_box = tk.Listbox(
            main_area, bg=CARD_BG, fg=TEXT_MAIN, font=("Consolas", 11),
            bd=0, highlightthickness=0, selectbackground="#334155"
        )
        self.history_box.pack(fill="both", expand=True)

    def select_mode(self, mode):
        self.current_mode = mode
        for key, btn in self.nav_btns.items():
            if key == mode:
                btn.config(bg=BG_DARK, fg=ACCENT, font=("Segoe UI", 12, "bold"))
            else:
                btn.config(bg=SIDEBAR_BG, fg=TEXT_MAIN, font=("Segoe UI", 12))

        self.entry1.delete(0, tk.END)
        self.entry2.delete(0, tk.END)
        self.result_lbl.config(text="---")
        self.unit_lbl.config(text="Değer girip Hesapla'ya basın")

        if mode == "parallel":
            self.title_lbl.config(text="Paralel Direnç Hesaplayıcı")
            self.desc_lbl.config(text="Paralel bağlı birden fazla direncin eşdeğer direncini (Req) hesaplar.")
            self.lbl1.config(text="Direnç Değerleri (Ω) — Virgül veya noktalı virgülle ayırın")
            self.lbl2.pack_forget()
            self.entry2.pack_forget()
        elif mode == "rc":
            self.title_lbl.config(text="RC Alçak Geçiren Filtre")
            self.desc_lbl.config(text="RC devresinin -3dB kesim frekansını (fc) hesaplar.")
            self.lbl1.config(text="Direnç Değeri (Ω)")
            self.lbl2.config(text="Kapasitans Değeri (µF)")
            self.lbl2.pack(anchor="w", pady=(0, 8))
            self.entry2.pack(fill="x", ipady=10, pady=(0, 20))
        elif mode == "series_cap":
            self.title_lbl.config(text="Seri Kapasitans Hesaplayıcı")
            self.desc_lbl.config(text="Seri bağlı kapasitörlerin eşdeğer sığasını (Ceq) hesaplar.")
            self.lbl1.config(text="Kapasitör Değerleri (µF) — Virgül veya noktalı virgülle ayırın")
            self.lbl2.pack_forget()
            self.entry2.pack_forget()

    def calculate(self):
        try:
            if self.current_mode == "parallel":
                raw = self.entry1.get().replace(";", ",")
                vals = [float(x.strip()) for x in raw.split(",") if x.strip()]
                res = parallel_resistance(vals)
                self.result_lbl.config(text=f"{res:.2f} Ω")
                self.unit_lbl.config(text="Eşdeğer Paralel Direnç")
                self.history_box.insert(0, f"[Paralel Direnç]  Girdi: {vals} Ω  →  Sonuç: {res:.2f} Ω")

            elif self.current_mode == "rc":
                r = float(self.entry1.get().strip())
                c_uf = float(self.entry2.get().strip())
                fc = rc_cutoff_frequency(r, c_uf * 1e-6)
                self.result_lbl.config(text=f"{fc:.2f} Hz")
                self.unit_lbl.config(text="-3dB Kesim Frekansı")
                self.history_box.insert(0, f"[RC Filtre]       R: {r} Ω, C: {c_uf} µF  →  fc: {fc:.2f} Hz")

            elif self.current_mode == "series_cap":
                raw = self.entry1.get().replace(";", ",")
                vals = [float(x.strip()) * 1e-6 for x in raw.split(",") if x.strip()]
                res = series_capacitance(vals) * 1e6
                self.result_lbl.config(text=f"{res:.2f} µF")
                self.unit_lbl.config(text="Eşdeğer Seri Kapasitans")
                self.history_box.insert(0, f"[Seri Kapasitans] Girdi: {[round(v*1e6, 2) for v in vals]} µF  →  Sonuç: {res:.2f} µF")

        except ValueError as e:
            messagebox.showerror("Hatalı Giriş", f"Lütfen geçerli pozitif sayılar girin.\n({e})")

if __name__ == "__main__":
    root = tk.Tk()
    app = ElectronicsApp(root)
    root.mainloop()
