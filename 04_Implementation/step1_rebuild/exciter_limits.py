"""Side check for step 1, not a pass criterion: does the linear model stay inside the exciter limits of the data file?
PSS alone from the Phase 1 start, rebuilt linear model with loads as printed. The limits are read as VRmax, VRmin of IEEE AC4A (columns 18, 19)."""
import numpy as np
from scipy.io import loadmat
from scipy.linalg import expm
import model39 as M
np.set_printoptions(precision=2, suppress=True, linewidth=150)
d = M.read_data(); hi, lo = d['exc_con'][0][[17, 18]]; m = M.build(d, M.power_flow(d, 1)); ix = m['idx']; h = 0.002
sp, ex = [ix['speed', g] for g in range(10)], [ix['Efd', g] for g in range(9)]
f0 = loadmat(M.ROOT / '04_Implementation/phase1_pss_baseline/results/reference_curves.mat')['f6'][:, 0]
print(f'limits of the exciter output: {hi} and {lo} p.u.; divided by the gain 200, at the exciter input: {hi / 200:.4f} and {lo / 200:.4f} p.u.')
print('exciter output at rest, generators 1-9 (p.u.):', m['Efd'][:9])
P = expm(m['A'] * h)
for scale in (1, .1, .01):
    x = np.zeros(75); x[sp] = 2 * np.pi * f0 * scale; pk = np.zeros(9); out = np.zeros(9)
    for k in range(int(10 / h)):
        x = P @ x; y = m['Efd'][:9] + x[ex]; out += ((y > hi) | (y < lo)) * h; pk = np.maximum(pk, abs(x[ex]))
    print(f'start x {scale}: largest change of the exciter output (p.u.)', pk, '| seconds outside the limits in 10 s', out)
