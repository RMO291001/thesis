"""Evidence on whether Paper 2 used neData.mat, and what removing the PSS does. Reads files only."""
import numpy as np, glob, io, sys, pymupdf
from PIL import Image
from scipy.io import loadmat
sys.stdout.reconfigure(encoding='utf-8')
m = loadmat('05_Thesis_Knowledge/Paper2_data/neData.mat'); A = m['A']
SPEED = np.array([2, 9, 17, 25, 33, 41, 49, 57, 65, 73]) - 1
# 1. Paper 2, Fig. 2(b): bar heights measured in pixels
d = pymupdf.open(glob.glob('01_ Papers/2.*')[0]); im = Image.open(io.BytesIO(d.extract_image(d[5].get_images()[0][0])['image'])).convert('RGB')
a = np.asarray(im).astype(int); H, W, _ = a.shape; half = W // 2
blue = (a[..., 2] > 90) & (a[..., 0] < 60) & (a[..., 1] < 60); red = (a[..., 0] > 200) & (a[..., 1] < 70) & (a[..., 2] < 70)
blue[:, :half] = red[:, :half] = False
def runs(mask):
    c = mask.sum(0) > 12; e = np.flatnonzero(np.diff(np.r_[0, c.astype(int), 0])); return [(x, y) for x, y in zip(e[::2], e[1::2]) if y - x > 6]
rb, rr = runs(blue), runs(red); h = []
for mask, rs, sg in ((blue, rb, 1), (red, rr, -1)):
    for x, y in rs: h.append(sg * int(np.median(mask[:, x + 2:y - 2].sum(0))))
print('bars found', len(rb), 'blue and', len(rr), 'red; pixel heights', h)
w, V = np.linalg.eig(A); i = np.argmin(abs(w - complex(-.6347, 3.7672))); s = V[SPEED, i]; s = np.real(s / s[4])
if len(h) == 10:
    b = np.array(h) / h[4]; print('Paper 2 bars / generator 5 :', np.round(b, 3)); print('neData mode 1 speed shape  :', np.round(s, 3)); print('largest gap', round(float(abs(b - s).max()), 3), '| correlation', round(float(np.corrcoef(b, s)[0, 1]), 5))
    rng = np.random.default_rng(0); print('other modes of the same model, largest gap (exaggerated where generator 5 is small):', [round(float(min(abs(b - q * np.real(V[SPEED, k] / V[SPEED, k][4])).max() for q in (1, -1))), 2) for k in range(75) if .5 < w[k].imag / 2 / np.pi < 1.2 and k != i])
# 2. Paper 2's generator ranking {3,2,9,1,4,8,7,6,5}: sum over all modes of normalized participation factors
want = [3, 2, 9, 1, 4, 8, 7, 6, 5]; U = np.linalg.inv(V); P = abs(V * U.T)
gens = np.r_[np.repeat(1, 7), np.repeat(np.arange(2, 10), 8), np.repeat(10, 4)]; ang = SPEED - 1
for nm, rows in (('speed state', [[SPEED[g]] for g in range(9)]), ('angle and speed states', [[ang[g], SPEED[g]] for g in range(9)]), ('all generator states', [list(np.flatnonzero(gens == g + 1)) for g in range(9)])):
    for nn, N in (('raw', P), ('largest = 1', P / P.max(0)), ('sum = 1', P / P.sum(0))):
        sc = np.array([N[r].sum() for r in rows]); o = (np.argsort(-sc) + 1).tolist(); print(f'ranking, {nm}, {nn}: {o}', 'SAME AS PAPER 2' if o == want else f'top 5 in common: {len(set(o[:5]) & set(want[:5]))}')
# 3. PSS inside A, and A without it
w0 = 2 * np.pi * 60; ex = np.array([7, 15, 23, 31, 39, 47, 55, 63, 71]) - 1
print('PSS gain read from A (per-unit speed):', [round(float(A[e, s_] * .015 / 100 * w0), 2) for e, s_ in zip(ex, SPEED)], '| washout', round(-1 / A[ex[0] - 3, ex[0] - 3], 3), 's | exciter', round(-1 / A[ex[0], ex[0]], 4), 's')
A0 = A.copy()
for e, s_ in zip(ex, SPEED): A0[e, s_] = 0; A0[e, e - 3:e] = 0
q = np.linalg.eigvals(A0); print('without PSS: eigenvalues with positive real part', int((q.real > 1e-3).sum()), '->', [(round(float(x.real), 4), f'{x.imag/2/np.pi:.3f} Hz') for x in sorted(q, key=lambda x: -x.real) if x.real > 1e-3 and x.imag >= 0], '| with PSS', int((w.real > 1e-3).sum()))
# 4. Ranking again, using what Fig. 2 really plots: the speed part of each mode shape. Exploratory: several summation rules.
print('\nFig. 2(b) scale: generator 5 is', round(float(abs(V[SPEED[4], i]) / np.linalg.norm(V[:, i])), 3), 'when the whole 75-state mode shape has length 1 (the plotted bar is about 0.40)')
S = np.abs(V[SPEED][:, :]); best = []
for mn, sel in (('all 75', np.ones(75, bool)), ('oscillating only', w.imag > 1e-9), ('0.1-3 Hz', (w.imag > .63) & (w.imag < 18.9))):
    for nn, N in (('length 1', S / np.linalg.norm(S, axis=0)), ('largest 1', S / S.max(0)), ('sum 1', S / S.sum(0)), ('controlled only, length 1', S / np.linalg.norm(S[:9], axis=0)), ('controlled only, largest 1', S / S[:9].max(0))):
        for pn, p_ in (('', 1), (' squared', 2)):
            o = (np.argsort(-(N[:9, sel] ** p_).sum(1)) + 1).tolist(); c = len(set(o[:5]) & set(want[:5])); best.append((o == want, c, f'{mn}, {nn}{pn}: {o}'))
best.sort(reverse=True); print('OPEN MISMATCH. Rules tried here', len(best), 'plus 9 above', '| exact matches', sum(b[0] for b in best)); [print('  ', b[2], '| top 5 in common', b[1]) for b in best[:4]]
