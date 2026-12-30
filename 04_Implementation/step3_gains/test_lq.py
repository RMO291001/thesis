"""Tests of lq.py on the step 1 model with the loads as printed. That model is the proof of the code and is not one of the study's points."""
import sys, time
from pathlib import Path
import numpy as np
from scipy.linalg import expm
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / 'step2_points'))
import grid as G, lq
d = G.data(corrected=False); m = G.model(d, G.flow(d), plants=False); M = lq.reduce(m); n = len(M['A']); rng = np.random.default_rng(1)
w0, w1 = np.linalg.eigvals(m['A']), np.linalg.eigvals(M['A']); print('states', n, '| angle shift left in A:', M['shift'], '| eigenvalues kept:', max(min(abs(w0 - x)) for x in w1), '| removed:', abs(w0).min())
K = lq.shrink([M], 0.03 * rng.standard_normal((5, 19))); t = time.time(); J, g = lq.cost(M, K); dt = time.time() - t; h = 1e-6; fd = np.zeros_like(K)
for i in range(5):
    for j in range(19): E = np.zeros_like(K); E[i, j] = h; fd[i, j] = (lq.cost(M, K + E, False) - lq.cost(M, K - E, False)) / 2 / h
print(f'cost {J:.6g} in {1000 * dt:.1f} ms | gradient against differences: largest relative gap {abs(g - fd).max() / abs(fd).max():.2e}')
# formula against a simulated run from one start (0-60 s, exact steps)
x0 = np.zeros(n); x0[M['speed']] = 2 * np.pi * rng.uniform(-.2, .2, 10); Ac, KC = lq.closed(M, K); W = M['Q'] + KC.T @ KC; Mx = M['X0']; M['X0'] = np.outer(x0, x0); Jx = lq.cost(M, K, False); M['X0'] = Mx
P = expm(Ac * .001); x = x0.copy(); s = 0.5 * x @ W @ x
for k in range(60000): x = P @ x; s += x @ W @ x
print(f'one start: formula {Jx:.6g}, simulated 60 s {(s - .5 * x @ W @ x) * .001:.6g}')
p, pg = lq.penalty(M, K * 3); fd = np.zeros_like(K)
for i in range(5):
    for j in range(19): E = np.zeros_like(K); E[i, j] = h; fd[i, j] = (lq.penalty(M, K * 3 + E)[0] - lq.penalty(M, K * 3 - E)[0]) / 2 / h
print(f'penalty {p:.4g} | its gradient: largest relative gap {abs(pg - fd).max() / max(abs(fd).max(), 1e-12):.2e} | safety of that gain', lq.safety(M, K * 3))
J0 = lq.cost(M, 0 * K, False); Jl, Kl = lq.lqr(M); t = time.time()
r = lq.search([M], [1 / J0], dict(zero=0 * K, lqr=Kl, random=lq.random_gain([M], K.shape, 909)), 3.0, 1)
print(f'search: {time.time() - t:.0f} s, {r["evals"]} evaluations, restarts {r["restarts"]} | cost / PSS alone by start', {k: round(v, 5) for k, v in r['by_start'].items()}, f'| gap {100 * r["gap"]:.3f} % | LQR ceiling {Jl / J0:.5f} | largest entry {abs(r["K"]).max():.3f} | safe {r["safe"]} {lq.safety(M, r["K"])} | at limit {r["at_limit"]}')
print('PSS alone safety', lq.safety(M, 0 * K), '| cut-down LQR stable as it is:', lq.stable([M], Kl))
