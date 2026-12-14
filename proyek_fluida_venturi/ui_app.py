# ui_app.py — UI sederhana untuk demo ubah parameter saat Ujian Lisan P16
import tkinter as tk
from model import analyze_pipe_venturi

def run_ui():
    Q = float(ent_q.get()) / 60000.0
    beta = float(ent_beta.get())
    eps = float(ent_eps.get()) * 1e-3
    r = analyze_pipe_venturi(Q, beta, eps=eps)
    status = "KAVITASI!" if r["cavitation"] else "AMAN"
    lbl_out.config(text=f"dP Venturi = {r['dP_venturi_kPa']:.2f} kPa | P2 = {r['P2_kPa']:.2f} kPa ({status})\n"
                        f"Re = {r['Re']:.0f} | f = {r['f']:.5f} | Rugi Head hf = {r['hf']:.2f} m")

root = tk.Tk()
root.title("Simulator Venturi & Kavitasi — Fisika Terapan ITS")
tk.Label(root, text="Debit Q (L/min):").grid(row=0, column=0, sticky="w", padx=8, pady=4)
ent_q = tk.Entry(root); ent_q.insert(0, "1200"); ent_q.grid(row=0, column=1, padx=8, pady=4)
tk.Label(root, text="Rasio beta (d/D):").grid(row=1, column=0, sticky="w", padx=8, pady=4)
ent_beta = tk.Entry(root); ent_beta.insert(0, "0.55"); ent_beta.grid(row=1, column=1, padx=8, pady=4)
tk.Label(root, text="Kekasaran eps (mm):").grid(row=2, column=0, sticky="w", padx=8, pady=4)
ent_eps = tk.Entry(root); ent_eps.insert(0, "0.045"); ent_eps.grid(row=2, column=1, padx=8, pady=4)
tk.Button(root, text="Hitung Aliran", command=run_ui).grid(row=3, columnspan=2, pady=8)
lbl_out = tk.Label(root, text="Klik tombol untuk menghitung...", padx=8, pady=6); lbl_out.grid(row=4, columnspan=2)
root.mainloop()
