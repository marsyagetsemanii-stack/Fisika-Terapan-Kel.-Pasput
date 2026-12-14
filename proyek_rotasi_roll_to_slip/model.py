# model.py — Model fisika & integrator RK4 untuk transisi Roll-to-Slip
import numpy as np
import config as cfg

def simulate_roll_to_slip(tau_func, mu_s, mu_k, m=cfg.M, R=cfg.R, I=cfg.I,
                          g=cfg.G, t_end=cfg.T_END, dt=cfg.DT):
    n = int(round(t_end / dt))
    t = np.linspace(0.0, t_end, n + 1)
    v = np.zeros(n + 1)
    omega = np.zeros(n + 1)
    v_slip = np.zeros(n + 1)
    W_motor = np.zeros(n + 1)
    E_loss = np.zeros(n + 1)
    slip_flag = np.zeros(n + 1, dtype=int)

    f_max = mu_s * m * g
    f_k = mu_k * m * g
    factor = 1.0 + I / (m * R**2)

    def deriv(ti, vi, wi):
        tau = tau_func(ti)
        vs = wi * R - vi
        f_req = tau / (R * factor)
        if abs(vs) > 1e-6 or abs(f_req) > f_max:
            sgn = 1.0 if (vs > 1e-6 or (abs(vs) <= 1e-6 and f_req > 0)) else -1.0
            f = sgn * f_k
            a = f / m
            alpha = (tau - f * R) / I
            is_slip = 1
        else:
            f = f_req
            a = f / m
            alpha = a / R
            is_slip = 0
        dW = tau * wi
        dEloss = abs(f * vs) if is_slip else 0.0
        return a, alpha, dW, dEloss, is_slip

    for i in range(n):
        ti, vi, wi = t[i], v[i], omega[i]
        k1 = deriv(ti, vi, wi)
        k2 = deriv(ti + 0.5*dt, vi + 0.5*dt*k1[0], wi + 0.5*dt*k1[1])
        k3 = deriv(ti + 0.5*dt, vi + 0.5*dt*k2[0], wi + 0.5*dt*k2[1])
        k4 = deriv(ti + dt, vi + dt*k3[0], wi + dt*k3[1])

        v[i+1] = vi + (dt/6.0)*(k1[0] + 2*k2[0] + 2*k3[0] + k4[0])
        omega[i+1] = wi + (dt/6.0)*(k1[1] + 2*k2[1] + 2*k3[1] + k4[1])
        W_motor[i+1] = W_motor[i] + (dt/6.0)*(k1[2] + 2*k2[2] + 2*k3[2] + k4[2])
        E_loss[i+1] = E_loss[i] + (dt/6.0)*(k1[3] + 2*k2[3] + 2*k3[3] + k4[3])
        v_slip[i+1] = omega[i+1] * R - v[i+1]
        slip_flag[i+1] = k1[4]

    E_mech = 0.5 * m * v**2 + 0.5 * I * omega**2
    return {
        "t": t, "v": v, "omega": omega, "wR": omega * R,
        "v_slip": v_slip, "W_motor": W_motor, "E_mech": E_mech,
        "E_loss": E_loss, "slip_flag": slip_flag
    }
