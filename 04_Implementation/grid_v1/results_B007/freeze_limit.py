"""B-007, test only, the model is not changed: the upper freeze limit of the slow voltage control (VUP) at 1.1 (the model), 1.2 and never (9), lower limit 0.9.
All dips of the proposed range (buses 6 and 16; 0.5 to 0.8 p.u.; 0.10 and 0.15 s) at the 48 random points with voltage control, 20 s, 5 ms, protection only watched, Python: python freeze_limit.py > freeze_limit.txt"""
import os; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np, gridv1 as N, run_checks as R
from multiprocessing import Pool
CASES = [(j, u, L) for j in (0, 1) for u in (.5, .6, .7, .8) for L in (.10, .15)]
def one(a):
    vup, off, (j, u, L) = a; pts = [p for p, _ in R.random_points() if p['mode'] == 'V' and (len(p['off']) > 0) == off]; r = N.Grid([(p, dict(kind='dip', plant=j, volt=u, length=L, t=1.0)) for p in pts], N.options(trip=N.WATCH, VUP=vup)).run(20.0, .005, out=.1); e = r['ext']
    f = np.nanmin(np.where(np.isnan(e['trip']), np.inf, e['trip']), 1); return vup, off, len(pts), int((f <= 1.5 + L).sum()), int(((f > 1.5 + L) & np.isfinite(f)).sum()), int((abs(r['V'][:, -1, 10:12]).max(1) > 1.1).sum()), float(e['reading'][:, :, 1].max()), int((e['reading'][:, :, 1].max(1) > 1.18).sum())
if __name__ == '__main__':
    J = [(v, o, c) for v in (1.1, 1.2, 9.0) for o in (False, True) for c in CASES]; print(__doc__); [print(f'{k}: {v}') for k, v in R.code().items() if k.endswith(('gridv1.py', 'run_checks.py'))]
    with Pool(4) as q: res = q.map(one, J, chunksize=1)
    print('\nupper limit | 35 and 36 | dips | trip right after the dip | trip later | converter above 1.1 p.u. at 20 s | average above 1.18 | highest average')
    for v in (1.1, 1.2, 9.0):
        for o in (False, True): c = [r for r in res if r[:2] == (v, o)]; s = [sum(r[i] for r in c) for i in (2, 3, 4, 5, 7)]; print(f"{'never' if v > 2 else v} | {'off' if o else 'on'} | {s[0]} | {s[1]} | {s[2]} | {s[3]} | {s[4]} | {max(r[6] for r in c):.3f}")
