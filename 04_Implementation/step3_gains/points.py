"""Step 3: the operating points of every output range, the side case and the voltage-control test. Models come from step 2's grid.py.
STEP3_DRY=1 uses the loads as printed (not the study's grid) and its own results folder: a test of the scripts only."""
import os, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / 'step2_points'))
import grid as G, lq
DRY = os.environ.get('STEP3_DRY') == '1'; OUT = HERE / ('results_dry' if DRY else 'results'); OUT.mkdir(exist_ok=True)
d = G.data(corrected=not DRY); base = G.flow(d); SHARE = np.zeros(39); SHARE[29:] = base['Sg'][29:].real; PMAX = G.RATED
RANGES = tuple(float(x) for x in os.environ.get('STEP3_RANGES', '0,0.1,0.25,0.5,1').split(',')); LOADS = (0.9, 1.0, 1.1)
U = np.random.default_rng(5151).uniform([0, 0, .9], [1, 1, 1.1], (30, 3))           # the 30 test draws of step 2
SIDE = [i for i in range(30) if U[i, 0] + U[i, 1] >= 1.0]                            # test points of the side case


def key(a, b, load, side=False, volt=False): return (round(float(a), 6), round(float(b), 6), round(float(load), 6), bool(side), bool(volt))
def levels(r): return (0.5,) if r == 0 else (0.5 - r / 2, 0.5, 0.5 + r / 2)
def design(r, side=False): return [key(a, b, l, side) for l in LOADS for a in levels(r) for b in levels(r)]
def test(r): return [key(.5 + (a - .5) * r, .5 + (b - .5) * r, l) for a, b, l in U]
def side_test(): return [key(*U[i], True) for i in SIDE]
def side_design(): return [k for k in design(1.0, True) if k[0] + k[1] >= 1.0 - 1e-9]
def centres(r): return [key(a, b, l) for l in (.95, 1.05) for a in ((.5,) if r == 0 else (.5 - r / 4, .5 + r / 4)) for b in ((.5,) if r == 0 else (.5 - r / 4, .5 + r / 4))]


def build(k):
    """Reduced model of one point, or None if its power flow has no solution or a plant is above its current limit."""
    a, b, load, side, volt = k; vset = None
    if volt: q = G.flow(d, load, (0, 0), (), SHARE); vset = [abs(q['V'][j - 1]) for j in G.PLANT_BUS]
    pf = G.flow(d, load, (a * PMAX, b * PMAX), (35, 36) if side else (), SHARE, vset)
    if not pf['ok'] or max(abs(pf['plant'] + 1j * pf['qplant']) / abs(pf['V'][np.array(G.PLANT_BUS) - 1])) / PMAX > G.IMAX + 1e-9: return None
    m = G.model(d, pf); M = lq.reduce(m); M.update(residual=m['residual'], key=k); return M


def blend(K, lev, a, b, load):
    """Scheduled gain: linear blending between the design points' best gains K[key]."""
    def w(x, g):
        g = np.array(g)
        if len(g) == 1: return {g[0]: 1.0}
        x = min(max(x, g[0]), g[-1]); j = min(int(np.searchsorted(g, x, side='right')) - 1, len(g) - 2); t = (x - g[j]) / (g[j + 1] - g[j]); return {g[j]: 1 - t, g[j + 1]: t}
    return sum(wa * wb * wl * K[(round(float(A), 6), round(float(B), 6), round(float(L), 6))] for A, wa in w(a, lev).items() for B, wb in w(b, lev).items() for L, wl in w(load, LOADS).items())
