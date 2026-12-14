"""Phase 1, T1a: an independent Python simulation, compared with the MATLAB one, and the plots.

Different method on purpose: MATLAB steps with the matrix exponential, this uses the eigenvalues and
eigenvectors of A. Pass: both agree within 0.0001% of the peak, for every speed and angle curve, 0-20 s.
Run from the project root, after phase1_run.m.
"""
import sys
import numpy as np
from scipy.io import loadmat
sys.stdout.reconfigure(encoding='utf-8')
D = '04_Implementation/phase1_pss_baseline/results/'
A = loadmat('05_Thesis_Knowledge/Paper2_data/neData.mat')['A']; A = A.toarray() if hasattr(A, 'toarray') else A
ref = loadmat(D + 'reference_curves.mat'); RUNS = loadmat(D + 'phase1_results.mat', squeeze_me=True, struct_as_record=False)['runs']
SPEED = np.array([2, 9, 17, 25, 33, 41, 49, 57, 65, 73]) - 1; ANGLE = SPEED - 1
t = np.arange(1001) * 0.02
x0 = np.zeros(75); x0[SPEED] = 2 * np.pi * ref['f6'][:, 0]
w, V = np.linalg.eig(A); X = np.real((V * (np.linalg.solve(V, x0))) @ np.exp(np.outer(w, t)))
f = X[SPEED] / 2 / np.pi; a = X[ANGLE[:9]] - X[ANGLE[9]]
m = RUNS[0]; worst = max(abs(f - m.f).max() / abs(m.f).max(), abs(a - m.a).max() / abs(m.a).max()) * 100
print(f'T1a MATLAB against Python: largest difference {worst:.2e} % of the peak (limit 1e-4 %) ->', 'PASS' if worst <= 1e-4 else 'FAIL')

import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
t6 = ref['t6'].ravel(); n = len(t6)
fig, ax = plt.subplots(2, 2, figsize=(12, 7), sharex='col')
for g in range(10):
    ax[0, 0].plot(t6, ref['f6'][g], color='0.6', lw=3); ax[0, 0].plot(t6, m.f[g, :n], color='r' if g == 9 else 'b', lw=0.8)
for g in range(9):
    ax[1, 0].plot(t6, ref['a6'][g], color='0.6', lw=3); ax[1, 0].plot(t6, m.a[g, :n], color='b', lw=0.8)
t4 = ref['t4'].ravel(); k = np.round(t4 / 0.02).astype(int)
ax[0, 1].plot(t4, ref['red4'].ravel(), color='0.6', lw=3); ax[0, 1].plot(t4, m.f[9, k], 'r', lw=0.8)
for e, s in ((ref['top4'].ravel(), m.a[:, k].max(0)), (ref['bot4'].ravel(), m.a[:, k].min(0))):
    ax[1, 1].plot(t4, e, color='0.6', lw=3); ax[1, 1].plot(t4, s, 'b', lw=0.8)
ax[0, 0].set(title='0-5 s: published (grey) and our model (red: gen 10 / bus 39, blue: gens 1-9)', ylabel='speed deviation [Hz]')
ax[1, 0].set(xlabel='time [s]', ylabel='angle relative to gen 10 [rad, electrical]')
ax[0, 1].set(title='5-9.5 s: Paper 2 Fig. 4 read by pixel (grey) and our model', ylabel='gen 10 speed [Hz]')
ax[1, 1].set(xlabel='time [s]', ylabel='edges of the angle bundle [rad]')
[x.grid(alpha=.3) for x in ax.ravel()]; fig.tight_layout(); fig.savefig(D + 'phase1_published_vs_model.png', dpi=110)
fig, ax = plt.subplots(1, 2, figsize=(12, 3.6), sharey=True)
for x, r, ti in ((ax[0], RUNS[0], 'With the PSS'), (ax[1], RUNS[4], 'Without the PSS (illustration)')):
    x.plot(t, r.a.T, 'b', lw=0.6); x.set(title=ti, xlabel='time [s]'); x.grid(alpha=.3)
lim = 1.5 * abs(RUNS[0].a).max(); ax[0].set(ylabel='angle relative to gen 10 [rad, electrical]', ylim=(-lim, lim))
fig.tight_layout(); fig.savefig(D + 'phase1_with_without_pss.png', dpi=110); print('plots saved')
