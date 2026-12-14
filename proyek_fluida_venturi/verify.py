# verify.py — Verifikasi Hagen-Poiseuille, Venturi ideal, batas beta->1, dan konvergensi
import math
import config as cfg
from model import analyze_pipe_venturi, friction_factor_cw, friction_factor_haaland

def run_verification():
    print("=== 1. VERIFIKASI LAMINAR HAGEN-POISEUILLE (Q=1e-4 m3/s) ===")
    Q_lam = 1.0e-4
    r = analyze_pipe_venturi(Q_lam, 0.55)
    hf_hp = (128.0 * cfg.MU * cfg.L * Q_lam) / (math.pi * cfg.D**4 * cfg.RHO * cfg.G)
    print(f"Re={r['Re']:.2f} | hf_num={r['hf']:.8f} m | hf_HP={hf_hp:.8f} m | Err={abs(r['hf']-hf_hp):.3e} m")

    print("\n=== 2. VERIFIKASI VENTURI IDEAL & BATAS BETA -> 1 ===")
    r_id = analyze_pipe_venturi(0.02, 0.55, Cd=1.0)
    r_b1 = analyze_pipe_venturi(0.02, 0.9999, Cd=1.0)
    print(f"Ideal (Cd=1): dP={r_id['dP_venturi_kPa']:.6f} kPa | Batas beta=0.9999: dP={r_b1['dP_venturi_kPa']:.6f} kPa")

    print("\n=== 3. KONVERGENSI COLEBROOK-WHITE VS HAALAND (Q=0.02 m3/s) ===")
    Re_t = analyze_pipe_venturi(0.02, 0.55)["Re"]
    f_h = friction_factor_haaland(Re_t, 0.045e-3)
    for tol in [1e-4, 1e-6, 1e-8, 1e-10]:
        f_cw, it = friction_factor_cw(Re_t, 0.045e-3, tol=tol)
        diff_pct = abs(f_cw - f_h) / f_cw * 100.0
        print(f"tol={tol:<7} | iters={it:2d} | f_CW={f_cw:.8f} | vs Haaland={diff_pct:.3f}%")
