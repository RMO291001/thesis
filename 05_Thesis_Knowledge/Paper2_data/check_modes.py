"""Does neData.mat reproduce Table I of Dorfler et al. 2014 (arXiv 1307.4342v2, p. 5)?

Pass rule, written before the first run (2026-12-13):
  P1  each of the 5 published eigenvalues has one in A, equal to the 4 printed decimals (gap <= 0.0001)
  P2  damping ratio and frequency recomputed from it equal the printed digits (gap <= 1.5 in the last digit)
  P3  the speed mode shape splits the listed generators into the published groups
Speed positions come from the authors' own script neWAC.m. Generators are numbered as in the paper:
1 to 10 are buses 30 to 39. Reads files only.
"""
import numpy as np, re, sys
from scipy.io import loadmat
sys.stdout.reconfigure(encoding='utf-8')
D = '05_Thesis_Knowledge/Paper2_data/'
m = loadmat(D + 'neData.mat'); A = m['A']; n = len(A)
SPEED = np.array([2, 9, 17, 25, 33, 41, 49, 57, 65, 73]) - 1
T = [(-.6347, 3.7672, .16614, .59956, {10}, set(range(1, 10))), (-.7738, 6.7684, .11358, 1.0772, {1, 8}, {2, 3, 4, 5, 6, 7, 9, 10}),
     (-1.1310, 5.7304, .19364, .91202, {1, 2, 3, 8, 9}, {4, 5, 6, 7}), (-1.1467, 5.9095, .19049, .94052, {4, 5, 6, 7, 9}, {2, 3}),
     (-1.5219, 5.8923, .25009, .93778, {4, 5}, {6, 7})]
w, V = np.linalg.eig(A); ok = True
for k, (re_, im, z, f, g1, g2) in enumerate(T, 1):
    i = np.argmin(abs(w - complex(re_, im))); e = w[i]; gap = max(abs(e.real - re_), abs(e.imag - im))
    zc, fc = -e.real / abs(e), e.imag / 2 / np.pi; s = V[SPEED, i]; a = s / s[np.argmax(abs(s))]
    side = {g: a[g - 1].real > 0 for g in range(1, 11)}; maj = lambda G: sum(side[g] for g in G) > len(G) / 2
    wrong = [g for G in (g1, g2) for g in G if side[g] != maj(G)]; p3 = not wrong and maj(g1) != maj(g2)
    p1, p2 = gap <= 1.01e-4, abs(zc - z) <= 1.5e-5 and abs(fc - f) <= (1.5e-4 if f > 1 else 1.5e-5); ok &= p1 and p2 and p3
    print(f'mode {k}: {e.real:.4f} +/- j{e.imag:.4f} | damping {zc:.5f} | {fc:.5f} Hz | P1 {p1} P2 {p2} P3 {p3}', '' if p3 else f'misplaced {wrong}')
    print('        relative speed size and angle:', ' '.join(f'{g}:{abs(a[g-1]):.2f}<{np.degrees(np.angle(a[g-1])):.0f}' for g in range(1, 11)))
print('ALL PASS' if ok else 'NOT ALL PASS')
print('\nOther facts'); order = np.argsort(-w.real)
print(' states', n, '| real eigenvalues', int((abs(w.imag) < 1e-9).sum()), '| complex pairs', int((w.imag > 1e-9).sum()), '| largest real parts', np.round(w.real[order[:3]], 6))
osc = sorted((e for e in w if 2 * np.pi * .1 < e.imag < 2 * np.pi * 3), key=lambda e: e.imag)
print(' modes 0.1-3 Hz (Hz, damping):', [(round(float(e.imag / 2 / np.pi), 3), round(float(-e.real / abs(e)), 3)) for e in osc])
print(' inputs B2: nonzeros per column', (m['B2'] != 0).sum(0).tolist(), 'rows', [int(np.argmax(abs(m['B2'][:, j]))) + 1 for j in range(9)], '| B1 nonzeros', int((m['B1'] != 0).sum()), '| R = identity:', bool(np.allclose(m['R'], np.eye(9))))
