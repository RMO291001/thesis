"""Phase 2, reward check T0-S: reported-only look at the slow mode that the best gains of reward S leave
almost undamped (seen in the search log as a pair of eigenvalues close to the edge of stability).
Nothing here is a pass criterion and nothing is tuned. Starts: figure start and gate starts (seed 2028).
Run: python t0s_slow_mode.py con_g950 > results/t0s_slow_mode_con_g950_log.txt
"""
import os, sys
import numpy as np
from scipy.io import loadmat, savemat
from scipy.linalg import expm
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.stdout.reconfigure(encoding='utf-8')
from p2env import Model, SPEED, ANGLE, H
m = Model(); R = os.path.join(HERE, 'results') + os.sep; tag = sys.argv[1] if len(sys.argv) > 1 else 'con_g950'
S = loadmat(R + f't0s_search_{tag}.mat'); v = loadmat(R + 'step0_values.mat'); kf = v['kappa_fitted'].ravel(); x_fig = v['x_fig'].ravel()
names = [str(s).strip() for s in S['start_names'].ravel()]; X0 = np.vstack([x_fig, S['x_gate']])


def slowest(K):
    """Right-most eigenvalue of A - B K apart from the single real one at about zero (all angles together)."""
    w = np.linalg.eigvals(m.closed(K)); w = w[w.imag >= 0]; w = w[np.argsort(-w.real)]
    w = w[1:] if abs(w[0]) < 1e-4 and w[0].imag == 0 else w
    return w[0]


def band(K):
    """Smallest damping ratio among closed-loop eigenvalues that lie between 0.1 and 2 Hz themselves (no A4 matching)."""
    w = np.linalg.eigvals(m.closed(K)); f = np.abs(w.imag) / (2 * np.pi); w = w[(f >= 0.1) & (f <= 2)]
    return float(np.min(-w.real / np.abs(w)))


def late(K, x0, switch, n):
    """Run n steps; return the average speed of the ten generators [Hz] and the largest angle difference to
    generator 10 [rad] at the end, and the largest of each over the run."""
    X, on = m.simulate(x0, K, kf, n=n, switch=switch); w = X[SPEED].mean(0) / (2 * np.pi); d = np.abs(X[ANGLE[:9]] - X[ANGLE[9]]).max(0)
    return w[-1], np.abs(w).max(), d[-1], d.max()


print('PSS alone: right-most eigenvalue apart from the one at zero', np.round(slowest(np.zeros((5, 75))), 5), '| smallest damping ratio in 0.1-2 Hz', round(band(np.zeros((5, 75))), 4))
rows = []
for i, nm in enumerate(names):
    K = S['K'][i]; lam = slowest(K); z = -lam.real / abs(lam)
    a60 = late(K, x_fig, False, 3001); p60 = late(None, x_fig, False, 3001) if i == 0 else p60
    a600 = late(K, x_fig, False, 30001); p600 = late(None, x_fig, False, 30001) if i == 0 else p600
    s10 = np.array([late(K, x, True, 501)[2] / late(K, x, True, 501)[3] for x in X0]); q10 = np.array([late(None, x, True, 501)[2] / late(None, x, True, 501)[3] for x in X0]) if i == 0 else q10
    rows.append([lam.real, lam.imag / (2 * np.pi), z, band(K), a60[0], a60[2], a600[0], a600[2], (s10 > np.maximum(0.05, q10)).sum()])
    print(f'{nm}: slowest pair {lam.real:+.2e} at {lam.imag / (2 * np.pi):.4f} Hz, damping ratio {z:.4f} | smallest damping ratio in 0.1-2 Hz {band(K):.4f} | '
          f'AI always on, figure start: mean speed {a60[0]:+.4f} Hz at 60 s, {a600[0]:+.4f} Hz at 600 s; largest angle difference {a60[2]:.4f} rad at 60 s, {a600[2]:.4f} at 600 s | '
          f'with switching: starts (of 21) whose largest angle difference at 10 s is above 5 % of its peak and above the PSS alone: {rows[-1][-1]}')
print(f'PSS alone, figure start: mean speed {p60[0]:+.4f} Hz at 60 s, {p600[0]:+.4f} Hz at 600 s; largest angle difference {p60[2]:.4f} rad at 60 s, {p600[2]:.4f} at 600 s; '
      f'largest over the run: mean speed {p600[1]:.4f} Hz, angle difference {p600[3]:.4f} rad')
rows = np.array(rows); savemat(R + f't0s_slow_mode_{tag}.mat', dict(rows=rows, columns='real part, frequency Hz, damping ratio, smallest damping 0.1-2 Hz, mean speed Hz at 60 s, angle diff rad at 60 s, mean speed Hz at 600 s, angle diff rad at 600 s, starts failing a T4-like check with switching', start_names=np.array(names, dtype=object)))
print(f'summary over {len(names)} gains: slowest-pair damping ratio {rows[:, 2].min():.4f} to {rows[:, 2].max():.4f}, frequency {rows[:, 1].min():.4f} to {rows[:, 1].max():.4f} Hz | '
      f'smallest damping ratio in 0.1-2 Hz: {rows[:, 3].min():.4f} to {rows[:, 3].max():.4f} | gains with a slowest-pair damping ratio below 0.05: {(rows[:, 2] < 0.05).sum()}')
