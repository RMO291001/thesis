"""Step 2: 27 design points, 30 test points and the side case, with the checks of renewable_plan.md section 3. No gain search, no training.
Run from anywhere: python 04_Implementation/step2_points/run_step2.py"""
import csv, json, os, sys
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
from functools import partial
from multiprocessing import Pool
from datetime import datetime
import numpy as np
from scipy.io import loadmat, savemat
from scipy.optimize import linear_sum_assignment
import grid as G
sys.stdout.reconfigure(encoding='utf-8')
OUT = G.HERE / 'results'; OUT.mkdir(exist_ok=True)
d = G.data(); base = G.flow(d); SHARE = np.zeros(39); SHARE[29:] = base['Sg'][29:].real; PMAX = G.RATED
RATE = {}
for l in (G.HERE / 'matpower_branches.txt').read_text().splitlines():
    if not l.startswith('#'): v = l.split(); RATE[frozenset(map(int, v[:2]))] = list(map(float, v[2:]))
MPQ = {30: (140, 400), 31: (-100, 300), 32: (150, 300), 33: (0, 250), 34: (0, 167), 35: (-100, 300), 36: (0, 240), 37: (0, 250), 38: (-150, 300), 39: (-100, 300)}  # MATPOWER case39.m, Mvar

DESIGN = [(f'D{i + 1:02d}', a, b, l) for i, (l, a, b) in enumerate((l, a, b) for l in (.9, 1., 1.1) for a in (0, .5, 1) for b in (0, .5, 1))]
u = np.random.default_rng(5151).uniform([0, 0, .9], [1, 1, 1.1], (30, 3)); TEST = [(f'T{i + 1:02d}', *map(float, r)) for i, r in enumerate(u)]
SIDE = [('S' + t[1:], a, b, l) for t, a, b, l in TEST if a + b >= 1.0]


def branches(pf):
    """MVA at the more loaded end of every branch, and the share of the MATPOWER rating."""
    V, out = pf['V'], []
    for r in d['line']:
        f, t = int(r[0]) - 1, int(r[1]) - 1; a = r[5] or 1.0; y, c = 1 / (r[2] + 1j * r[3]), .5j * r[4]
        s1 = V[f] * ((y + c) / a ** 2 * V[f] - y / a * V[t]).conj(); s2 = V[t] * ((y + c) * V[t] - y / a * V[f]).conj(); mva = 100 * max(abs(s1), abs(s2))
        out.append((mva, mva / RATE[frozenset((f + 1, t + 1))][3], f'{f + 1}-{t + 1}'))
    return out


def strength(pf, m):
    """Short-circuit ratio at buses 6 and 16: machines behind x'd, loads as impedances, plants left out."""
    Y = m['Yn'].copy(); j = m['gen_bus'] - 1; Y[j, j] += m['k'] / (1j * m['xdp']); Z = np.linalg.inv(Y)
    return [float(abs(pf['V'][b - 1]) ** 2 / abs(Z[b - 1, b - 1]) / PMAX) for b in G.PLANT_BUS]


def strength_both(pf, m):
    """The same with the other plant counted: (1) loads as impedances, V^2 / (Z_ii P_i + Z_ij P_j); (2) weighted ratio without loads, sum(S_i P_i) / (sum P)^2."""
    j, b = m['gen_bus'] - 1, np.array(G.PLANT_BUS) - 1; Y = m['Yn'].copy(); Y[j, j] += m['k'] / (1j * m['xdp']); Z = abs(np.linalg.inv(Y)[np.ix_(b, b)]); v2 = abs(pf['V'][b]) ** 2
    Y = pf['Y'].copy(); Y[j, j] += m['k'] / (1j * m['xdp']); Z0 = abs(np.linalg.inv(Y)[np.ix_(b, b)])
    return float((v2 / Z.sum(1) / PMAX).min()), float((v2 / np.diag(Z0)).sum() * PMAX / (2 * PMAX) ** 2)


def pair(a, b):
    """Largest gap after pairing by smallest total distance; None if the numbers differ."""
    if len(a) != len(b): return None
    c = abs(a[:, None] - b[None, :]); i, j = linear_sum_assignment(c); return float(c[i, j].max()), float((c[i, j] / abs(a[i])).max())


def point(p, off=(), volt=False, **opt):
    tag, a, b, load = p; pl = (a * PMAX, b * PMAX); vset = None
    if volt: q = G.flow(d, load, (0, 0), (), SHARE); vset = [abs(q['V'][j - 1]) for j in G.PLANT_BUS]
    pf = G.flow(d, load, pl, off, SHARE, vset); r = dict(point=tag, plant6_pct=round(100 * a, 2), plant16_pct=round(100 * b, 2), load_pct=round(100 * load, 2), solves=pf['ok'])
    if not pf['ok']: return r, pf, None, None
    m = G.model(d, pf, **opt); e = G.modes(m); v = abs(pf['V']); br = branches(pf); big, rel = max(br), max(br, key=lambda x: x[1]); gb = m['gen_bus']; Q = pf['Sg'][gb - 1].imag; lim = d['bus'][gb - 1][:, 10:12]
    cur = max(abs(pf['plant'] + 1j * pf['qplant']) / v[np.array(G.PLANT_BUS) - 1] / PMAX); r['solves'] = bool(pf['ok'] and cur <= G.IMAX + 1e-9); fd = m['Efd'][gb != 39]
    r.update(lowest_v=round(v.min(), 4), lowest_bus=int(v.argmin() + 1), highest_v=round(v.max(), 4), highest_bus=int(v.argmax() + 1), largest_flow_MVA=round(big[0], 1), flow_branch=big[2],
             highest_loading_pct=round(100 * rel[1], 1), loading_branch=rel[2], branches_over_rating=' '.join(x[2] for x in br if x[1] > 1), gens_outside_q=' '.join(str(g) for g, x, (hi, lo) in zip(gb, Q, lim) if not lo - 1e-9 <= x <= hi + 1e-9),
             gens_outside_matpower_q=' '.join(str(g) for g, x in zip(gb, Q) if not MPQ[g][0] <= 100 * x <= MPQ[g][1]), least_damping_pct=round(100 * e['least_damping'], 3), least_hz=round(e['least_hz'], 4), least_eig=f"{e['least'].real:.4f}{e['least'].imag:+.4f}j",
             least_is_swing=bool(e['least_mech'] > .5), least_state=e['least_top'], slowest_real=round(e['slowest'], 5), meets_safety=bool(e['least_damping'] >= .05 and e['slowest'] <= -.041), n_swing=len(e['swing']),
             gen_factor=round(pf['lam'], 4), largest_gen_MW=round(100 * pf['Sg'][gb - 1].real.max(), 1), plant_current=round(float(cur), 4), plantQ6_Mvar=round(100 * pf['qplant'][0], 1), plantQ16_Mvar=round(100 * pf['qplant'][1], 1),
             control=''.join(pf['control']), at_limit=str(pf['at_limit']), Q29_Mvar=round(100 * pf['Sg'][28].imag, 1), largest_Efd=round(fd.max(), 3), smallest_Efd=round(fd.min(), 3), scr6=round(strength(pf, m)[0], 2), scr16=round(strength(pf, m)[1], 2), scr_both=round(strength_both(pf, m)[0], 2), scr_weighted_no_load=round(strength_both(pf, m)[1], 2),
             start_residual=m['residual'], shift_eig=e['shift'])
    m.pop('rhs'); return r, pf, m, e


def fast(p):
    """Check 2 at one design point: constant-power plant against three converter speeds and the real time constants."""
    x = point(p); s = G.modes(G.model(d, x[1], static=True)); out = {}
    for T in (1e-3, 1e-4, 1e-5): f = G.modes(G.model(d, x[1], T=T)); q = pair(s['swing'], f['swing']); out[T] = (q[1] if q else None, f['slowest'] < 0)
    q = pair(s['swing'], x[3]['swing']); return out, q[1] if q else np.nan, 100 * abs(s['least_damping'] - x[3]['least_damping'])


def summary(name, R):
    ok = [r for r in R if 'lowest_v' in r]; s = lambda k: [r[k] for r in ok]
    lo, hi, fl, ld, ze, sl = (f(ok, key=lambda r: r[k]) for f, k in ((min, 'lowest_v'), (max, 'highest_v'), (max, 'largest_flow_MVA'), (max, 'highest_loading_pct'), (min, 'least_damping_pct'), (max, 'slowest_real')))
    print(f"{name}: solve {sum(r['solves'] for r in R)}/{len(R)} | voltage {lo['lowest_v']} (bus {lo['lowest_bus']}, {lo['point']}) to {hi['highest_v']} (bus {hi['highest_bus']}, {hi['point']}) | largest flow {fl['largest_flow_MVA']} MVA on {fl['flow_branch']} ({fl['point']})")
    print(f"   above MATPOWER ratings: {sum(bool(x) for x in s('branches_over_rating'))} points, worst {ld['highest_loading_pct']} % on {ld['loading_branch']} ({ld['point']}) | outside reactive limits (data file): {sum(bool(x) for x in s('gens_outside_q'))} points | (MATPOWER limits): {sum(bool(x) for x in s('gens_outside_matpower_q'))} points")
    print(f"   least damped {ze['least_damping_pct']} % at {ze['least_hz']} Hz ({ze['point']}), range to {max(s('least_damping_pct'))} % | slowest real part {sl['slowest_real']} ({sl['point']}) | safety limits met {sum(s('meets_safety'))}/{len(ok)} | exciter output at rest {min(s('smallest_Efd'))} to {max(s('largest_Efd'))} | short-circuit ratio bus 6 from {min(s('scr6'))}, bus 16 from {min(s('scr16'))}, both plants counted from {min(s('scr_both'))}, weighted without loads from {min(s('scr_weighted_no_load'))}")
    print(f"   generator factor {min(s('gen_factor'))} to {max(s('gen_factor'))}, largest generator {max(s('largest_gen_MW'))} MW | bus 29 reactive supply {min(s('Q29_Mvar'))} to {max(s('Q29_Mvar'))} Mvar | plant current up to {max(s('plant_current'))} | largest start residual {max(s('start_residual')):.1g} ({'PASS' if max(s('start_residual')) < 1e-9 else 'FAIL'}, limit 1e-9)")


def save(name, R):
    keys = list(max(R, key=len)); f = open(OUT / f'{name}.csv', 'w', newline='', encoding='utf-8'); w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(R); f.close()


if __name__ == '__main__':
    res = {}; pool = Pool(4); run = lambda f, P: pool.map(f, P)
    # data file against MATPOWER
    diff = [f"{int(r[0])}-{int(r[1])}" for r in d['line'] if not np.allclose(np.r_[r[2:5], r[5] or 0], np.r_[RATE[frozenset((int(r[0]), int(r[1])))][:3], RATE[frozenset((int(r[0]), int(r[1])))][4]], atol=1e-9)]
    print('branches whose r, x, b or tap differ between the data file and MATPOWER:', diff or 'none'); res['branch_data_differences'] = diff
    # check 1
    z = [('zero', 0, 0, 1.0)]; r, pf, m, e = point(z[0]); ref = G.modes(dict(G.model(d, base, plants=False))); g = pair(ref['swing'], e['swing'])
    s1 = loadmat(G.HERE.parent / 'step1_rebuild/results/model_tenth.mat')['A']; w1 = np.linalg.eigvals(s1); near = max(min(abs(w1 - x)) for x in e['swing']); allw = max(min(abs(e['w'] - x)) for x in w1)
    res['check1'] = dict(n_swing=len(e['swing']), largest_gap=g[0], largest_gap_to_step1_file=float(near), all_75_eigenvalues_gap=float(allw), swing=[f'{x:.4f}' for x in ref['swing']], passed=bool(g[0] <= 1e-6 and near <= 1e-6))
    print('check 1, plants at zero output:', res['check1'])
    # main case
    main = {}; store = {}
    for name, P, off in (('design', DESIGN, ()), ('test', TEST, ()), ('side', SIDE, (35, 36))):
        X = run(partial(point, off=off), P); main[name] = X; save(name + '_points', [x[0] for x in X]); summary(name, [x[0] for x in X])
        for x in X:
            if x[2]: store[x[0]['point']] = dict(A=x[2]['A'], B=x[2]['B'], states=np.array(x[2]['names'], object), inputs=np.array([f'exciter input bus {b}' for b in x[2]['ctl_bus']], object), plant_pct=[x[0]['plant6_pct'], x[0]['plant16_pct']], load_pct=x[0]['load_pct'], Efd_rest=x[2]['Efd'], gen_bus=x[2]['gen_bus'], V=x[1]['V'])
    # check 2
    F = run(fast, DESIGN); c2 = {T: [np.nan if f[0][T][0] is None else f[0][T][0] for f in F] for T in (1e-3, 1e-4, 1e-5)}; nominal = [f[1] for f in F]; least = [f[2] for f in F]
    count = not np.isnan(list(c2.values())).any(); fast_stable = all(v[1] for f in F for v in f[0].values())
    worst = {f'{T:g}': float(np.max(v)) for T, v in c2.items()}
    res['check2'] = dict(same_number=bool(count), worst_relative_gap=worst, fast_plants_stable=bool(fast_stable), gap_with_real_time_constants=float(np.max(nominal)), least_damping_change_points=float(max(least)), passed=bool(count and worst['1e-05'] <= 1e-3 and worst['0.0001'] / worst['1e-05'] > 5))
    res['start_residual_pass'] = bool(max(x[0]['start_residual'] for X in main.values() for x in X) < 1e-9)
    print('check 2, very fast converter against constant power:', res['check2'])
    # side check: voltage control
    for name, P, off in (('design', DESIGN, ()), ('test', TEST, ()), ('side', SIDE, (35, 36))):
        X = run(partial(point, off=off, volt=True), P); save(name + '_points_voltage_control', [x[0] for x in X]); summary(name + ', voltage control', [x[0] for x in X])
        lim = sum('True' in x[0].get('at_limit', '') for x in X); dz = [x[0]['least_damping_pct'] - y[0]['least_damping_pct'] for x, y in zip(X, main[name]) if x[2] and y[2]]
        gains = {}
        for ki in (4., 400.):
            Z = [x[0] for x in run(partial(point, off=off, volt=True, kvi=ki), P)]; gains[f'{ki:g}'] = dict(least_damping_min=min(r['least_damping_pct'] for r in Z), slowest=max(r['slowest_real'] for r in Z), safety=sum(r['meets_safety'] for r in Z))
        res['voltage_' + name] = dict(points_at_current_limit=lim, damping_change_min=float(min(dz)), damping_change_max=float(max(dz)), other_integral_gains=gains); print('   ', res['voltage_' + name])
    # forced case: does the current limit act? (it never does at the points above)
    pf = G.flow(d, 1.0, (PMAX, PMAX), (), SHARE, [1.2, 1.2]); m = G.model(d, pf); v = abs(pf['V'][np.array(G.PLANT_BUS) - 1]); cur = abs(pf['plant'] + 1j * pf['qplant']) / v / PMAX
    res['forced_limit'] = dict(solves=pf['ok'], wanted_voltage=1.2, voltage=v.tolist(), current=cur.tolist(), control=pf['control'], residual=m['residual'], passed=bool(pf['ok'] and np.allclose(cur, G.IMAX, atol=1e-6) and m['residual'] < 1e-9 and pf['control'] == ['Q', 'Q'])); print('forced current limit:', res['forced_limit'])
    res['test_below_25pct'] = sum(min(a, b) < .25 for _, a, b, _ in TEST); res['side_points'] = len(SIDE); print('test points with a plant below 25 %:', res['test_below_25pct'], '| side case points:', len(SIDE))
    res['created'] = datetime.now().isoformat(timespec='seconds'); (OUT / 'step2_results.json').write_text(json.dumps(res, indent=1), encoding='utf-8')
    savemat(OUT / 'points.mat', dict(points=store, units='angle rad (electrical), speed rad/s, other states p.u.; input p.u. at the exciter summing point; main case, constant reactive power', source='neDataPST.m with 84 and 32.3 Mvar at buses 7 and 16; grid.py; plan section 3', created=res['created']), do_compression=True)
