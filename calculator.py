import math

def parallel_resistance(resistors):
    """Calculates equivalent resistance of resistors in parallel (Ohms)."""
    if not resistors or any(r <= 0 for r in resistors):
        raise ValueError("Resistance values must be positive numbers.")
    return 1 / sum(1 / r for r in resistors)

def rc_cutoff_frequency(resistance_ohm, capacitance_farad):
    """Calculates the -3dB cutoff frequency of an RC low-pass filter (Hz)."""
    return 1 / (2 * math.pi * resistance_ohm * capacitance_farad)

def series_capacitance(capacitors):
    """Calculates equivalent capacitance of capacitors in series."""
    if not capacitors or any(c <= 0 for c in capacitors):
        raise ValueError("Capacitance values must be positive numbers.")
    return 1 / sum(1 / c for c in capacitors)

if __name__ == "__main__":
    print("1 - Paralel Direnç")
    print("2 - RC Kesim Frekansı")
    print("3 - Seri Kapasitans")
    secim = input("Seçiminiz (1/2/3): ")

    if secim == "1":
        veri = input("Dirençleri virgülle ayırarak girin (örnek: 100, 220, 330): ")
        direncler = [float(x.strip()) for x in veri.split(",")]
        print(f"Eşdeğer Direnç: {parallel_resistance(direncler):.2f} Ω")
    elif secim == "2":
        r = float(input("Direnç (Ohm): "))
        c = float(input("Kapasitans (µF): ")) * 1e-6
        print(f"Kesim Frekansı: {rc_cutoff_frequency(r, c):.2f} Hz")
    elif secim == "3":
        veri = input("Kapasitörleri µF olarak virgülle girin (örnek: 10, 22): ")
        kapasitorler = [float(x.strip()) * 1e-6 for x in veri.split(",")]
        print(f"Eşdeğer Kapasitans: {series_capacitance(kapasitorler) * 1e6:.2f} µF")
