import math
import tkinter as tk
from tkinter import ttk, messagebox

# --- Hesaplama Fonksiyonları ---
def parallel_resistance(resistors):
    """Calculates equivalent resistance of resistors in parallel (Ohms)."""
    if not resistors or any(r <= 0 for r in resistors):
        raise ValueError("Direnç değerleri 0'dan büyük pozitif sayılar olmalıdır.")
    return 1 / sum(1 / r for r in resistors)

def rc_cutoff_frequency(resistance_ohm, capacitance_farad):
    """Calculates the -3dB cutoff frequency of an RC low-pass filter (Hz)."""
    if resistance_ohm <= 0 or capacitance_farad <= 0:
        raise ValueError("Direnç ve kapasitans değerleri pozitif olmalıdır.")
    return 1 / (2 * math.pi * resistance_ohm * capacitance_farad)

def series_capacitance(capacitors):
    """Calculates equivalent capacitance of capacitors in series."""
    if not capacitors or any(c <= 0 for c in capacitors):
        raise ValueError("Kapasitör değerleri 0'dan büyük pozitif sayılar olmalıdır.")
    return 1 / sum(1 / c for c in capacitors)

# --- Arayüz (GUI) Fonksiyonları ---
def calculate():
    mode = mode_var.get()
    try:
        if mode == "Paralel Direnç":
            raw = entry1.get().replace(";", ",")
            resistors = [float(x.strip()) for x in raw.split(",") if x.strip()]
            res = parallel_resistance(resistors)
            result_var.set(f"Eşdeğer Direnç: {res:.2f} Ω")
            
        elif mode == "RC Kesim Frekansı":
            r = float(entry1.get().strip())
            c_uf = float(entry2.get().strip())
            fc = rc_cutoff_frequency(r, c_uf * 1e-6)
            result_var.set(f"Kesim Frekansı: {fc:.2f} Hz")
            
        elif mode == "Seri Kapasitans":
            raw = entry1.get().replace(";", ",")
            caps = [float(x.strip()) * 1e-6 for x in raw.split(",") if x.strip()]
            res = series_capacitance(caps) * 1e6
            result_var.set(f"Eşdeğer Kapasitans: {res:.2f} µF")
            
    except ValueError as e:
        messagebox.showerror("Hata", f"Lütfen geçerli sayılar girin.\n({e})")

def update_inputs(event=None):
    mode = mode_var.get()
    result_var.set("Sonuç burada görünecek")
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    
    if mode == "Paralel Direnç":
        label1.config(text="Dirençler (Ω) - virgülle ayırın (ör: 15, 250, 10):")
        label2.pack_forget()
        entry2.pack_forget()
    elif mode == "RC Kesim Frekansı":
        label1.config(text="Direnç (Ω):")
        label2.config(text="Kapasitans (µF):")
        label2.pack(anchor="w", pady=(10, 2))
        entry2.pack(fill="x", ipady=4)
    elif mode == "Seri Kapasitans":
        label1.config(text="Kapasitörler (µF) - virgülle ayırın (ör: 10, 22):")
        label2.pack_forget()
        entry2.pack_forget()

# --- Pencere Tasarımı ---
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Electronics Toolkit")
    root.geometry("380x290")
    root.resizable(False, False)

    frame = ttk.Frame(root, padding=20)
    frame.pack(fill="both", expand=True)

    ttk.Label(frame, text="Hesaplama Türü:", font=("Segoe UI", 10, "bold")).pack(anchor="w")
    
    mode_var = tk.StringVar(value="Paralel Direnç")
    combo = ttk.Combobox(
        frame,
        textvariable=mode_var,
        values=["Paralel Direnç", "RC Kesim Frekansı", "Seri Kapasitans"],
        state="readonly"
    )
    combo.pack(fill="x", pady=(4, 12))
    combo.bind("<<ComboboxSelected>>", update_inputs)

    label1 = ttk.Label(frame, text="Dirençler (Ω) - virgülle ayırın (ör: 15, 250, 10):")
    label1.pack(anchor="w", pady=(0, 2))
    entry1 = ttk.Entry(frame)
    entry1.pack(fill="x", ipady=4)

    label2 = ttk.Label(frame, text="Kapasitans (µF):")
    entry2 = ttk.Entry(frame)

    calc_btn = ttk.Button(frame, text="Hesapla", command=calculate)
    calc_btn.pack(fill="x", pady=(16, 12), ipady=4)

    result_var = tk.StringVar(value="Sonuç burada görünecek")
    result_label = ttk.Label(frame, textvariable=result_var, font=("Segoe UI", 11, "bold"), foreground="#0066cc")
    result_label.pack(pady=4)

    root.mainloop()
