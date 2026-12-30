"""Step 3, diagnostic outside the plan's checks (written after the check with exciter limits was seen; it decides nothing):
what the exciter limits change in the cost. The two parts of the cost, energy measure and control signal squared, are summed separately
over 20 s at the three points of the nonlinear check (T30, T12, T09), for the 10 starts of seed 7411.
It also tests the runs with limits: at starts too small to reach a limit (0.0005 Hz) they must give the cost of the free runs.
  python limit_split.py"""
import json, sys
from multiprocessing import Pool
import numpy as np
from scipy.linalg import expm
import points as P, lq, timecheck as T
AMPS = (0.0005, 0.05, 0.2)


def run(i, dt=0.001):
    g = T.gains(i); M = P.build(P.test(1.0)[i]); every = int(round(0.01 / dt)); n = int(round(T.TEND / dt)); ns = len(AMPS) * T.NST
    X0 = np.zeros((len(M['A']), ns)); X0[M['speed']] = 2 * np.pi * np.concatenate([a * T.SHAPE for a in AMPS]).T; e = M['efd']; hi, lo = (T.HI - M['efd0'])[:, None], (T.LO - M['efd0'])[:, None]
    out = np.zeros((2, len(T.CTRL), 2, ns)); at = np.zeros((len(T.CTRL), ns))          # free / limits, controller, energy / control, start
    for c, name in enumerate(T.CTRL):
        Ac, KC = lq.closed(M, g[name]); parts = (M['Q'], KC.T @ KC); rate = lambda X: np.array([np.einsum('ij,ij->j', X, W @ X) for W in parts])
        Phi = expm(Ac * dt * every); X = X0.copy(); r = [rate(X)]
        for k in range(n // every): X = Phi @ X; r.append(rate(X))
        out[0, c] = np.trapezoid(np.array(r), dx=dt * every, axis=0)

        def f(X):
            D = Ac @ X; De, Xe = D[e], X[e]; De[((Xe >= hi) & (De > 0)) | ((Xe <= lo) & (De < 0))] = 0; D[e] = De; return D
        X = X0.copy(); r = [rate(X)]
        for k in range(1, n + 1):
            k1 = f(X); k2 = f(X + dt / 2 * k1); k3 = f(X + dt / 2 * k2); k4 = f(X + dt * k3); X = X + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            Xe = np.clip(X[e], lo, hi); at[c] += ((Xe <= lo) | (Xe >= hi)).any(0) * dt; X[e] = Xe
            if k % every == 0: r.append(rate(X))
        out[1, c] = np.trapezoid(np.array(r), dx=dt * every, axis=0)
    return i, out, at


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    with Pool(3) as pool: res = sorted(pool.map(run, T.NL_POINTS))
    C = np.stack([r[1] for r in res]).reshape(len(res), 2, len(T.CTRL), 2, len(AMPS), T.NST); at = np.stack([r[2] for r in res]).reshape(len(res), len(T.CTRL), len(AMPS), T.NST); o = {}
    small = C[:, :, :, :, 0].sum(3); print(f"starts of {AMPS[0]} Hz: seconds at a limit, largest {at[:, :, 0].max():.3f} | cost with limits / free cost - 1, largest over points, controllers and starts: {abs(small[:, 1] / small[:, 0] - 1).max():.2e}")
    o['small_start_test'] = dict(seconds_at_limit_max=float(at[:, :, 0].max()), largest_gap=float(abs(small[:, 1] / small[:, 0] - 1).max()))
    for a in (1, 2):
        for m, mode in enumerate(('free', 'limits acting')):
            x = C[:, m, :, :, a].mean((0, 3)); ref = x[0].sum(); print(f"{AMPS[a]:5} Hz, {mode:13}: " + ' | '.join(f"{l}: energy {x[c, 0] / ref:.3f} + control {x[c, 1] / ref:.3f} = {x[c].sum() / ref:.3f}" for c, l in enumerate(T.LABEL)))
            o[f'{AMPS[a]} Hz, {mode}'] = {l: dict(energy=float(x[c, 0] / ref), control=float(x[c, 1] / ref)) for c, l in enumerate(T.LABEL)}
        print(f"{AMPS[a]:5} Hz: seconds of 20 with an exciter at a limit, average: " + ', '.join(f"{l} {at[:, c, a].mean():.2f}" for c, l in enumerate(T.LABEL)))
    o['points'] = [f'T{i + 1:02d}' for i in sorted(T.NL_POINTS)]; o['unit'] = 'average cost of PSS alone in the same runs = 1'; (P.OUT / 'limit_split.json').write_text(json.dumps(o, indent=1), encoding='utf-8')
