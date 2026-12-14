# model.py — Solver Colebrook-White, Venturi meter, dan evaluasi kavitasi
import math
from scipy.optimize import brentq
import config as cfg

def friction_factor_cw(Re, eps, D=cfg.D, tol=1e-10):
    if Re <= 0:
        return 0.0, 0
    if Re < 2300.0:
        return 64.0 / Re, 0
    def cw(f):
        return 1.0 / math.sqrt(f) + 2.0 * math.log10(eps / (3.7 * D) + 2.51 / (Re * math.sqrt(f)))
    f_val, info = brentq(cw, 1e-6, 0.2, xtol=tol, full_output=True)
    return f_val, info.iterations

def friction_factor_haaland(Re, eps, D=cfg.D):
    if Re < 2300.0:
        return 64.0 / Re
    inv_sqrt_f = -1.8 * math.log10((eps / (3.7 * D))**1.11 + 6.9 / Re)
    return 1.0 / (inv_sqrt_f**2)

def analyze_pipe_venturi(Q, beta, eps=0.045e-3, D=cfg.D, L=cfg.L, rho=cfg.RHO,
                         mu=cfg.MU, P1=cfg.P1, P_vap=cfg.P_VAP, Cd=cfg.CD, g=cfg.G):
    d = beta * D
    A1 = 0.25 * math.pi * D**2
    A2 = 0.25 * math.pi * d**2
    v1 = Q / A1
    v2 = Q / A2
    dP_venturi = 0.5 * rho * (v2**2 - v1**2) / (Cd**2)
    P2 = P1 - dP_venturi
    cavitation = P2 <= P_vap
    Re = rho * v1 * D / mu
    f, iters = friction_factor_cw(Re, eps, D)
    hf = f * (L / D) * (v1**2 / (2.0 * g))
    dP_fric = rho * g * hf
    return {
        "Q_m3s": Q, "Q_Lmin": Q * 60000.0, "v1": v1, "v2": v2,
        "Re": Re, "f": f, "iters": iters, "hf": hf,
        "dP_venturi_kPa": dP_venturi / 1000.0, "P2_kPa": P2 / 1000.0,
        "dP_fric_kPa": dP_fric / 1000.0, "cavitation": cavitation
    }
