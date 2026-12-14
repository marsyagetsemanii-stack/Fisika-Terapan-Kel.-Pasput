# verify.py — Verifikasi analitik, uji neraca energi, dan konvergensi dt
import numpy as np
import config as cfg
from model import simulate_roll_to_slip

def run_verification():
    print("=== 1. VERIFIKASI ANALITIK TANPA SLIP (tau=12 N.m, Kering) ===")
    res = simulate_roll_to_slip(lambda t: 12.0, 0.60, 0.45)
    a_ex = 12.0 / (cfg.R * 1.5 * cfg.M)
    v_ex = a_ex * res["t"]
    err_v = np.max(np.abs(res["v"] - v_ex))
    print(f"v_num(5s)={res['v'][-1]:.6f} m/s | v_exact={v_ex[-1]:.6f} m/s | Max Err={err_v:.3e} m/s")

    print("\n=== 2. UJI NERACA KERJA-ENERGI (Ramp tau=6*t, Kering) ===")
    res2 = simulate_roll_to_slip(lambda t: cfg.RAMP_RATE * t, 0.60, 0.45)
    diff = abs(res2["W_motor"][-1] - (res2["E_mech"][-1] + res2["E_loss"][-1]))
    pct = diff / res2["W_motor"][-1] * 100.0
    print(f"W={res2['W_motor'][-1]:.4f} J | E_mech+E_loss={res2['E_mech'][-1]+res2['E_loss'][-1]:.4f} J | Err={pct:.4f}%")

    print("\n=== 3. UJI KONVERGENSI LANGKAH WAKTU (dt) ===")
    for dt in [0.1, 0.01, 0.001, 0.0005]:
        r = simulate_roll_to_slip(lambda t: cfg.RAMP_RATE * t, 0.60, 0.45, dt=dt)
        idx = np.argmax(r["slip_flag"] > 0)
        print(f"dt={dt:<6} | t_slip={r['t'][idx]:.4f} s | v(5)={r['v'][-1]:.4f} m/s | v_slip(5)={r['v_slip'][-1]:.4f} m/s")
