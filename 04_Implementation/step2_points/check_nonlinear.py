"""Side check: does the linear model follow the full nonlinear equations (grid.py), PSS alone? Both plants at full output, load 100 %.
Usage: python check_nonlinear.py Q|V free|limited HZ    (Q constant reactive power, V voltage control; limited = exciter output held between -4.53 and 5.64)
Start: bus 39 at +HZ, the other machines at -HZ/2. The PSS output limits of the data file are not included."""
import sys
import numpy as np
from scipy.linalg import expm, lu_factor, lu_solve
import grid as G
mode, lim, hz = sys.argv[1], sys.argv[2] == 'limited', float(sys.argv[3]); d = G.data(); base = G.flow(d); share = np.zeros(39); share[29:] = base['Sg'][29:].real
vset = [abs(base['V'][b - 1]) for b in G.PLANT_BUS] if mode == 'V' else None
m = G.model(d, G.flow(d, 1.0, (G.RATED,) * 2, (), share, vset)); f, x0, y0 = m['rhs'], m['x0'], m['y0']; u = np.zeros(9); s, a_, e = m['ix']['speed'], m['ix']['angle'], m['ix']['Efd'][:9]
jac = lambda x, y: lu_factor(np.column_stack([f(x.astype(complex), y + 1e-20j * r, u)[1].imag / 1e-20 for r in np.eye(78)]))
lu, y, end = jac(x0, y0), y0.copy(), ''


def g(x):
    """dx/dt with the network solved; the derivative matrix is renewed when needed."""
    global y, lu
    for k in range(60):
        a, r = f(x, y, u); size = abs(r).max()
        if size < 1e-10: break
        if k in (4, 8, 12, 16, 20, 24, 28, 32): lu = jac(x, y)
        y = y - lu_solve(lu, r)
        if not np.isfinite(y).all(): raise ArithmeticError
    else: raise ArithmeticError
    if lim: a[e] = np.where(((x[e] >= 5.64) & (a[e] > 0)) | ((x[e] <= -4.53) & (a[e] < 0)), 0, a[e])
    return a


dt, n = .002, 2500; P = expm(m['A'] * dt); dx = np.zeros(len(x0)); dx[s] = 2 * np.pi * hz * np.r_[-.5 * np.ones(9), 1]; x, z = x0 + dx, dx.copy(); gap = peak = spread = out = 0.0; vmin = 9.
for k in range(n):
    try: k1 = g(x); vm = np.hypot(y[:39], y[39:]).min(); k2 = g(x + dt / 2 * k1); k3 = g(x + dt / 2 * k2); k4 = g(x + dt * k3)
    except ArithmeticError: end = f' | STOPPED at {k * dt:.2f} s: network equations have no solution near the last one'; break
    x = x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); z = P @ z; vmin = min(vmin, vm)
    if lim: x[e] = np.clip(x[e], -4.53, 5.64)
    gap = max(gap, abs(x[s] - x0[s] - z[s]).max()); peak = max(peak, abs(z[s]).max()); spread = max(spread, np.ptp(x[a_])); out = max(out, abs(x[e] - x0[e]).max())
    if spread > 2 * np.pi: end = f' | LOSS OF SYNCHRONISM at {k * dt:.2f} s'; break
print(f'{mode} {"limits act" if lim else "no limits "} {hz:5} Hz: speed gap to the linear model {100 * gap / peak:.3g} % of the peak | largest angle spread {np.degrees(spread):.0f} deg | lowest voltage {vmin:.3f} | largest change of exciter output {out:.3g} p.u.{end}')
