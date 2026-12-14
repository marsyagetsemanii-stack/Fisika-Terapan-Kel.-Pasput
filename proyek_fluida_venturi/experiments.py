# experiments.py — Variasi 3 beta & 3 kekasaran pipa, ekspor .dat untuk Gnuplot
import os
import numpy as np
import config as cfg
from model import analyze_pipe_venturi

def run_experiments():
    os.makedirs("outputs", exist_ok=True)
    Q_grid = np.linspace(0.002, 0.032, 61)

    for beta in cfg.BETA_CASES:
        rows = []
        for Q in Q_grid:
            r = analyze_pipe_venturi(Q, beta)
            rows.append([r["Q_Lmin"], r["dP_venturi_kPa"], r["P2_kPa"], r["v2"]])
        np.savetxt(f"outputs/exp1_beta_{int(beta*100)}.dat", rows,
                   header="Q_Lmin dP_kPa P2_kPa v2_ms", fmt="%.6f")

    for name, eps in cfg.ROUGHNESS_CASES:
        rows = []
        for Q in Q_grid:
            r = analyze_pipe_venturi(Q, 0.55, eps=eps)
            rows.append([r["Q_Lmin"], r["Re"], r["f"], r["hf"], r["dP_fric_kPa"]])
        np.savetxt(f"outputs/exp2_pipe_{name}.dat", rows,
                   header="Q_Lmin Re f hf_m dP_fric_kPa", fmt="%.6f")
    print("\nSeluruh file .dat Mekanika Fluida berhasil diekspor ke outputs/.")
