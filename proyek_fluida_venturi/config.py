# config.py — Parameter baseline simulasi Aliran Pipa Venturi (Satuan SI)
D = 0.10                 # Diameter dalam pipa utama (m) = 100 mm
L = 100.0                # Panjang pipa lurus (m)
G = 9.81                 # Percepatan gravitasi (m/s^2)
P1 = 200000.0            # Tekanan statis hulu absolut (Pa) = 200 kPa
P_VAP = 2339.0           # Tekanan uap air pada 20 C (Pa)
CD = 0.985               # Koefisien debit Venturi ISO 5167-4
RHO = 998.2              # Densitas air 20 C (kg/m^3)
MU = 1.002e-3            # Viskositas dinamik air 20 C (Pa.s)

BETA_CASES = [0.40, 0.55, 0.70]

ROUGHNESS_CASES = [
    ("pvc",         0.0015e-3),
    ("baja_baru",   0.045e-3),
    ("baja_korosi", 0.50e-3),
]
