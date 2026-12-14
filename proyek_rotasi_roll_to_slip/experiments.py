# experiments.py — Jalankan variasi 2 parameter x 3 nilai dan ekspor .dat untuk Gnuplot
import os
import numpy as np
import config as cfg
from model import simulate_roll_to_slip

def save_dat(filename, res):
    os.makedirs("outputs", exist_ok=True)
    data = np.column_stack([
        res["t"], res["v"], res["wR"], res["v_slip"],
        res["W_motor"], res["E_mech"], res["E_loss"]
    ])
    header = "t v wR v_slip W_motor E_mech E_loss"
    np.savetxt(os.path.join("outputs", filename), data, header=header, fmt="%.6f")

def run_experiments():
    for tau in cfg.TORQUE_CASES:
        res = simulate_roll_to_slip(lambda t, tv=tau: tv, 0.60, 0.45)
        save_dat(f"exp1_tau_{int(tau)}.dat", res)

    for name, mus, muk in cfg.SURFACE_CASES:
        res = simulate_roll_to_slip(lambda t: cfg.RAMP_RATE * t, mus, muk)
        save_dat(f"exp2_surf_{name}.dat", res)
    print("\nSeluruh file .dat Dinamika Rotasi berhasil diekspor ke folder outputs/.")
