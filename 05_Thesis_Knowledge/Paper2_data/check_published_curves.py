"""Read the exact curves of Fig. 6(a, c) in the first version of Paper 2 (arXiv v1, p. 7) and check them
against each other. Uses the published figure only; the grid model is not involved.
Run from the project root. The curves are stored as vector lines, one value held per 0.02 s step.
"""
import glob, sys
import numpy as np, pymupdf
sys.stdout.reconfigure(encoding='utf-8')
X0, PER_S = 94.06, 15.742                       # position of t = 0, points per second (from the axis ticks)
SPEED0, HZ = 209.52, 0.1 / 19.40                # position of 0 Hz, Hz per point
ANGLE0, RAD = 274.37, 0.2 / 17.364               # position of 0 rad, rad per point (ticks 257.004, 274.368, 291.732)
STEP = 0.02

def curves():
    """Time [s], speeds [Hz] of generators 1-10, angles [rad] of 1-9 relative to 10, in drawing order."""
    page = pymupdf.open(glob.glob('05_Thesis_Knowledge/Candidate_Papers/B3*.pdf')[0])[6]
    long = [d for d in page.get_drawings() if len(d['items']) > 60][:19]
    k = np.arange(249)                          # middle of each held step: the value after step k
    def read(d, zero, scale):
        p = [d['items'][0][1]] + [i[2] for i in d['items']]
        t = np.array([(q.x - X0) / PER_S for q in p]) + np.arange(len(p)) * 1e-9
        y = np.array([(zero - q.y) * scale for q in p])
        return np.r_[y[0], np.interp(k[:-1] * STEP + 0.015, t, y)]
    return k * STEP, np.array([read(d, SPEED0, HZ) for d in long[:10]]), np.array([read(d, ANGLE0, RAD) for d in long[10:]])

if __name__ == '__main__':
    t, f, a = curves()
    print('start speeds, generators 1-10 [Hz]:', np.round(f[:, 0], 3).tolist())
    print('start angle differences [rad]     :', np.round(a[:, 0], 3).tolist())
    rate = 2 * np.pi * (f[:9] - f[9])           # rad/s, if the speed axis is right
    I = np.cumsum((rate[:, 1:] + rate[:, :-1]) / 2, axis=1) * STEP; G = a[:, 1:]
    ratio = [float(I[i] @ G[i] / (I[i] @ I[i])) for i in range(9)]
    print('angle drawn / angle implied by the speeds:', np.round(ratio, 3).tolist())
    gap = np.array([[np.sqrt(np.mean((I[i] - G[j]) ** 2)) for j in range(9)] for i in range(9)])
    print('gap [rad], own pair                :', np.round(np.diag(gap), 4).tolist())
    print('closest angle curve per speed curve:', (gap.argmin(1) + 1).tolist())
    print('gap to the closest other curve     :', np.round([np.delete(gap[i], i).min() for i in range(9)], 4).tolist())
    print('lowest angle difference [rad]      :', round(float(a.min()), 3), '(Paper 2, Fig. 4(d), read by pixel: about -0.445)')
    ok = max(abs(r - 1) for r in ratio) < 0.01 and (gap.argmin(1) == np.arange(9)).all()
    print('SPEEDS AND ANGLES AGREE' if ok else 'SPEEDS AND ANGLES DO NOT AGREE')
