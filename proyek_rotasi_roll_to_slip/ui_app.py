# ui_app.py — UI sederhana untuk demo ubah parameter saat Ujian Lisan P16
import tkinter as tk
from model import simulate_roll_to_slip

def run_ui():
    tau = float(ent_tau.get())
    mus = float(ent_mus.get())
    muk = float(ent_muk.get())
    res = simulate_roll_to_slip(lambda t: tau, mus, muk)
    pct = (res["E_loss"][-1] / res["W_motor"][-1] * 100) if res["W_motor"][-1] > 0 else 0.0
    lbl_out.config(text=f"v(5s) = {res['v'][-1]:.2f} m/s | wR(5s) = {res['wR'][-1]:.2f} m/s\n"
                        f"v_slip(5s) = {res['v_slip'][-1]:.2f} m/s | E_loss = {res['E_loss'][-1]:.1f} J ({pct:.1f}%)")

root = tk.Tk()
root.title("Simulator Roll-to-Slip — Fisika Terapan ITS")
tk.Label(root, text="Torsi Motor (N.m):").grid(row=0, column=0, sticky="w", padx=8, pady=4)
ent_tau = tk.Entry(root); ent_tau.insert(0, "20.0"); ent_tau.grid(row=0, column=1, padx=8, pady=4)
tk.Label(root, text="mu_s (Statis):").grid(row=1, column=0, sticky="w", padx=8, pady=4)
ent_mus = tk.Entry(root); ent_mus.insert(0, "0.60"); ent_mus.grid(row=1, column=1, padx=8, pady=4)
tk.Label(root, text="mu_k (Kinetis):").grid(row=2, column=0, sticky="w", padx=8, pady=4)
ent_muk = tk.Entry(root); ent_muk.insert(0, "0.45"); ent_muk.grid(row=2, column=1, padx=8, pady=4)
tk.Button(root, text="Jalankan Simulasi", command=run_ui).grid(row=3, columnspan=2, pady=8)
lbl_out = tk.Label(root, text="Klik tombol untuk menghitung...", padx=8, pady=6); lbl_out.grid(row=4, columnspan=2)
root.mainloop()
