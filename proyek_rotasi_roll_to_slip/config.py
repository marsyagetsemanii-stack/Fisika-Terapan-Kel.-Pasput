# config.py — Parameter baseline simulasi Roll-to-Slip (Satuan SI)
M = 10.0                  # Massa rol silinder pejal (kg)
R = 0.20                  # Jari-jari rol (m)
I = 0.5 * M * R**2        # Momen inersia silinder pejal (kg.m^2)
G = 9.81                  # Percepatan gravitasi (m/s^2)

T_END = 5.0               # Durasi simulasi (s)
DT = 0.001                # Langkah waktu integrasi RK4 (s)
RAMP_RATE = 6.0           # Laju kenaikan torsi ramp (N.m/s) -> 0 s.d. 30 N.m

TORQUE_CASES = [12.0, 20.0, 30.0]

SURFACE_CASES = [
    ("kering", 0.60, 0.45),
    ("lembap", 0.35, 0.25),
    ("licin",  0.15, 0.10),
]
