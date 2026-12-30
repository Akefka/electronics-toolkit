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
    print(f"Parallel (100Ω, 100Ω): {parallel_resistance([100, 100]):.2f} Ω")
    print(f"RC Cutoff (1kΩ, 1µF): {rc_cutoff_frequency(1000, 1e-6):.2f} Hz")
