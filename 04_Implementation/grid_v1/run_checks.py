"""Checks of grid version 1. W1 to W6: true average in the plant protection and short circuit at bus 26 (brief B-007); W7: the old checks V1 to V8 (brief B-006).
Pass marks and ways of measuring: 06_Documenttaion/pss_drl_plan.md, sections 2A and 2B, fixed before the first runs. One command repeats everything:
    python 04_Implementation/grid_v1/run_checks.py
Parts alone: python run_checks.py W1 | W2 | W3 | W4 | W5 | W6 | W7 (= V1 ... V8, also alone) | points | places | dips | side | timing | plots | report
    W2, W3, W5, W6 and V5 start MATLAB; with the word 'nosim' they use the Simulink runs that are already in the results folder.
    V7 uses the saved ANDES runs of 29 December if their input file is the same; with the word 'andes' it runs ANDES 2.0.0 again."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('OMP_NUM_THREADS', '1')
import hashlib, json, shutil, subprocess, sys, time, types
from multiprocessing import Pool
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; MODEL = HERE.parent / 'model'
sys.path[:0] = [str(HERE), str(HERE.parent / 'step4_grid')]
import gridv1 as N, measure as S                                                  # measure.py: the definitions of step 4, unchanged
sys.path.insert(0, str(HERE))                                                     # step4_grid has files with the same names (plots, report, andes_check, andes_data): ours must come first
import paths, check_simulink, export_data, andes_check, andes_data, plots, report
from paths import OUT, OLD
assert all(Path(m.__file__).parent == HERE for m in (N, paths, check_simulink, export_data, andes_check, andes_data, plots, report)), 'a file of another folder was loaded'
CHILDREN = []                                                                     # programs started here; stopped if a check breaks off
sys.stdout.reconfigure(encoding='utf-8'); WORKERS = int(os.environ.get('CHECK_PROCESSES', 4))
IX = N.IX; HZ = 1 / 2 / np.pi; P = N.point
EVENTS, FOUR = N.EVENTS, ('loss400', 'loss6', 'dip16', 'short16')                       # FOUR: the events of V1 to V4
BEFORE, DEFAULT_ONLY = '9b8d146', '2a22def'                                       # W1: the first version; the version in which only the default of the protection was changed
sha = lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest()


def code():
    """SHA-256 of every file that this model and its checks use."""
    files = sorted(HERE.glob('*.py')) + [HERE.parent / 'step4_grid/measure.py', HERE.parent / 'step2_points/grid.py', HERE.parent / 'step1_rebuild/model39.py'] + sorted(MODEL.glob('wc_*.m')) + [f for f in (MODEL / 'wc_data.json', MODEL / 'thesis_wc.slx') if f.exists()]
    return {f'{f.parent.name}/{f.name}': sha(f) for f in files}


def save(name, rows, **more):
    """rows: list of dict(check, case, value, mark, passed); passed None = reported only."""
    (OUT / f'{name}.json').write_text(json.dumps(dict(rows=rows, made=time.strftime('%Y-%m-%d %H:%M:%S'), code=code(), **more), indent=1), encoding='utf-8')
    for r in rows: print(f"{r['check']:4s} {'pass' if r['passed'] else 'reported' if r['passed'] is None else 'FAIL':8s} {r['case']:44s} {r['value']}  [{r['mark']}]", flush=True)


row = lambda check, case, value, mark, passed=None, **n: dict(check=check, case=case, value=value, mark=mark, passed=None if passed is None else bool(passed), **n)


def stretch(t, yes):
    """Longest time without a break in which a condition holds at the stored samples (s)."""
    best = now = 0.0
    for k in range(1, len(t)): now = now + t[k] - t[k - 1] if yes[k] and yes[k - 1] else 0.0; best = max(best, now)
    return float(best)


# ------------------------------------------------------------------ time runs
def job(a):
    """One batch of runs. a: dict(labels, runs, opt, tend, dt, out, keep). Returns a summary per run; keep = folder name part: the series are saved for every run."""
    t0 = time.time(); o = N.options(**a.get('opt', {})); g = N.Grid(a['runs'], o); r = g.run(a['tend'], a.get('dt', .002), a.get('out', .01), a.get('signal') and SIGNALS[a['signal']], start=a.get('start')); used = time.time() - t0; e, res = r['ext'], []
    for i, l in enumerate(a['labels']):
        on = g.on[i] > 0; last, move = S.settled(r['t'], r['f'][i]); sp = r['X'][i][:, IX['speed']] * HZ; ev = a['runs'][i][1]; top = np.array(o['VMAX']); gov = on & (o['gain'] > 0)
        d = dict(run=l, lowest=60 + float(e['low'][i]), highest=60 + float(e['high'][i]), one_speed=float(abs(e['speed'][i][on]).max()), angle=float(np.degrees(e['spread'][i])), angle_change=float(np.degrees(e['spread_change'][i])), out_of_step=None if np.isnan(e['sync'][i]) else float(e['sync'][i]), trip=[None if np.isnan(x) else float(x) for x in e['trip'][i]], reading=e['reading'][i].tolist(), reading_at=e['reading_at'][i].tolist(),
                 settled=60 + last, still_moving=move, Pe_rise=float(((r['Pe'][i][-1] - r['Pe'][i][0]) * g.size).sum()), droop=float((on * o['gain'] * g.size).sum() / o['R']), opening_of_limit=float((e['opening'][i][gov, 1] / top[gov]).max()), opening_low=float(e['opening'][i][gov, 0].min()),
                 over=dict(field=[float(e['Efd'][i][:9][on[:9], 0].min()), float(e['Efd'][i][:9][on[:9], 1].max())], pss=[float(e['pss'][i][:9][on[:9], 0].min()), float(e['pss'][i][:9][on[:9], 1].max())], valve_above_limit=float((e['opening'][i][on, 1] - top[on]).max()), valve_low=float(e['opening'][i][on, 0].min()), current=float(e['current'][i].max())),
                 grid_voltage=e['grid_voltage'][i].tolist(), converter_V_end=abs(r['V'][i][-1, 10:12]).tolist(), long_high=[stretch(r['t'], r['reading'][i][:, j] > 1.08) for j in (0, 1)], second_way=getattr(g, 'second_way', 0), shunt=float(g.shunt[i]), share_left=g.s1[i].tolist(), seconds=used / len(a['labels']), batch=len(a['labels']), dt=a.get('dt', .002), tend=a['tend'])
        if o['trip'] and not o['trip'].get('act', True): d['would_trip'], d['trip'] = d['trip'], [None, None]                      # protection switched off
        if ev and a['tend'] >= 12: d['swing_hz'], _, d['swing_at_edge'] = S.swing_frequency(r['t'], sp, g.weight[i], ev.get('t', 1.0))
        if a.get('keep'):
            X = r['X'][i]; V = r['V'][i]; np.savez_compressed(OUT / f"{a['keep']}_{l}.npz", t=r['t'], on=g.on[i], weight=g.weight[i], frequency_Hz=60 + r['f'][i], speed_Hz=sp, angle_deg=np.degrees(X[:, IX['angle']]), Efd_pu=X[:, IX['Efd']], valve_pu=g.opening(X), Pm_pu=r['Pm'][i], Pe_pu=r['Pe'][i], PSS_pu=r['pss'][i], Vt_pu=abs(V[:, :10]), plant_V_pu=abs(V[:, 10:12]),
                                grid_V_pu=abs(V[:, g.mon:g.mon + 2]), reading_pu=r['reading'][i], plant_P_MW=r['plant_power'][i].real * 100, plant_Q_Mvar=r['plant_power'][i].imag * 100, plant_Ip_pu=X[:, IX['Ip']], plant_Iq_pu=X[:, IX['Iq']], pll_deg=np.degrees(X[:, IX['pll']]), V0=abs(g.pf[i]['V']), plant0_MW=g.pf[i]['plant'] * 100, summary=json.dumps(d))
        res.append(d)
    return res


def pulses(t, X, V):
    """Test signals of V5: run 0 +0.005 p.u. at exciter 30, run 1 +0.05 p.u. reactive current at plant 16; both from 1 to 2 s."""
    on = 1 - 1e-9 <= t < 2 - 1e-9; ue, uq = np.zeros((2, 10)), np.zeros((2, 2)); ue[0, 0], uq[1, 1] = .005 * on, .05 * on; return ue, uq


FORCED = [(p, m, sign) for p in ('T09', 'S09') for m in 'QV' for sign in (1, -1)]
def push(t, X, V): sg = np.array([c[2] for c in FORCED])[:, None] * (1.0 if t < 1.5 else -1.0); return sg * np.ones((len(sg), 10)), 9.0 * sg * np.ones((len(sg), 2))
SIGNALS = dict(pulses=pulses, push=push)


def pool(jobs):
    """Batches in several processes, longest first; summaries in the order given."""
    order = sorted(range(len(jobs)), key=lambda i: -jobs[i]['tend'] / jobs[i].get('dt', .002) * (3 + len(jobs[i]['runs'])))
    with Pool(WORKERS) as q: res = dict(zip(order, q.map(job, [jobs[i] for i in order], chunksize=1)))
    return [d for i in range(len(jobs)) for d in res[i]]


# ------------------------------------------------------------------ the checks
def two_ways():
    """The two ways of solving the load voltages, at 40 moments of the dip and of the short circuit: largest gap (p.u.)."""
    g = N.Grid([(P('S09'), EVENTS['dip16']), (P('S09'), EVENTS['short16'])], N.options(load_tol=1e-9)); r = g.run(1.4, .002, out=.01); k = slice(12, 12 + g.nL); gap = 0
    for j in range(100, 140):
        for i in (0, 1):
            t = r['t'][j]; Z = np.array([g.Z1[q] if t < g.t_off[q] else g.Z2[q] for q in (0, 1)]); g.VL = g.V0L + 0j; V = g.network(r['X'][:, j], Z, g.s1)[0][i, k]; gap = max(gap, abs(g._load_newton(i, r['X'][:, j], Z, g.s1, g.V0L[i] + 0j) - V).max())
    return float(gap), int(getattr(g, 'second_way', 0))


def one_v1(a):
    part, mode = a; sys.path[:0] = [str(ROOT / 'Experimental work 2/python')]; tol = 1e-11; res = []
    if part == 'c':                                                              # control of the check itself: a very small change must show
        import grid5 as R, phase3; h = R.Grid([(R.point('T09'), EVENTS['dip16'])], dict(R.FULL, **phase3.V1, load_tol=tol)).run(3.0, .002)['X']; c = {'temporary droop time 6.3 -> 6.3001 s': dict(hydro=dict(N.HYDRO, TR=6.3001)), 'dead band 0.036 -> 0.03601 Hz': dict(dead_band=.03601), 'main transformer 0.09 -> 0.090001': dict(net=dict(N.NET, xm=.090001)), 'valve limits off by 0.001 (never reached)': dict(VMAX=N.PARTS['by_type'][0]['VMAX'] + .001)}[mode]
        d = abs(N.Grid([(P('T09'), EVENTS['dip16'])], N.options(**c, load_tol=tol, trip=N.LAG)).run(3.0, .002)['X'] - h)[0]; k = np.unravel_index(d.argmax(), d.shape); return [(part, mode, 'T09', 'dip16', float(d.max()), N.STATE_NAMES[k[1]], d.shape[1])]
    if part == 'a': import grid4 as R; ev, new, old = ('loss6', 'loss400', 'dip16'), N.options(**N.ALL_OFF, load_tol=tol), R.FULL
    else: import grid5 as R, phase3; ev, new, old = FOUR, N.options(load_tol=tol, trip=N.LAG), dict(R.FULL, **phase3.V1, load_tol=tol)

    def theirs(e, g, i):                                                          # the same event in the words of the older programs
        if e['kind'] == 'loss': return dict(kind='loss', plant=0, share=1 - float(g.s1[i, 0]), t=1.0)
        return dict(e, kind='fault') if e['kind'] == 'short' else e
    runs = [(P(p, mode), EVENTS[e]) for p in ('T09', 'S09') for e in ev]; g = N.Grid(runs, new); x = g.run(5.0, .002)['X']; h = R.Grid([(R.point(q['name'], mode), theirs(e, g, i)) for i, (q, e) in enumerate(runs)], old); y = h.run(5.0, .002)['X']
    names = N.STATE_NAMES[:x.shape[2]]; theirs_names = [f'{s} bus {30 + i}' for s in R.NAMES for i in range(10)] + [f'{s} plant {b}' for s in R.PLANT for b in (6, 16)] + ['gate bus 30'] * (y.shape[2] - 112); assert sorted(names) == sorted(theirs_names); y = y[:, :, [theirs_names.index(n) for n in names]]
    for i, (q, e) in enumerate(runs): d = abs(x[i] - y[i]); k = np.unravel_index(d.argmax(), d.shape); res.append((part, mode, q['name'], [n for n in EVENTS if EVENTS[n] is e][0], float(d.max()), names[k[1]], len(names)))
    return res


def V1():
    small = ['temporary droop time 6.3 -> 6.3001 s', 'dead band 0.036 -> 0.03601 Hz', 'main transformer 0.09 -> 0.090001', 'valve limits off by 0.001 (never reached)']
    with Pool(WORKERS) as q: res = [r for c in q.map(one_v1, [(p, m) for p in 'ba' for m in 'QV'] + [('c', c) for c in small], chunksize=1) for r in c]
    save('V1', [row('V1', f'control: {m}', f'largest gap {g:.1e} ({s})', 'reported: a changed value must show, an unused one must not') if p == 'c' else row('V1', f"({p}) {'all parts off, grid4' if p == 'a' else 'version 1 with the lag, grid5'}, {n} {m} {e}", f'largest gap {g:.1e} ({s}; {k} states)', '1e-9', g < 1e-9 if m == 'Q' else None, gap=g) for p, m, n, e, g, s, k in res])


def V2():
    c = [(p, m) for p in ('T09', 'T12', 'T30', 'S09', 'S12') for m in 'QV']; res = pool([dict(labels=[f'{p}_{m}' for p, m in c[i::2]], runs=[(P(p, m), None) for p, m in c[i::2]], tend=20) for i in (0, 1)])
    save('V2', [row('V2', d['run'], f"largest movement {d['one_speed']:.1e} Hz in 20 s", '0.001 Hz', d['one_speed'] < .001, summary=d) for d in res])


def V3():
    c = [(p, m) for p in ('T09', 'S09') for m in 'QV']; res = job(dict(labels=[f'{p}_{m}_loss400' for p, m in c], runs=[(P(p, m), EVENTS['loss400']) for p, m in c], tend=240, out=.05, keep='V3')); rows = []
    for d in res:
        f = -(.036 + 60 * d['Pe_rise'] / d['droop']); dev = d['settled'] - 60; gap = 100 * (dev / f - 1); free = d['opening_of_limit'] < 1 - 1e-9 and d['opening_low'] > 1e-9
        rows.append(row('V3', d['run'], f"settled {d['settled']:.4f}, formula {60 + f:.4f} Hz ({gap:+.3f} % of the deviation); last 5 s {d['still_moving']:.1e} Hz; highest valve {100 * d['opening_of_limit']:.1f} % of its limit; power taken over {100 * d['Pe_rise']:.0f} MW", '5 %, 0.0001 Hz, no valve at its limit', abs(gap) < 5 and free and d['still_moving'] < 1e-4, summary=d, formula=60 + f))
    save('V3', rows)


def V4():
    C = check_simulink
    c = [(p, e) for p in ('T09', 'S09') for e in FOUR]; J = [dict(labels=[f'{p}_Q_{e}' for p, e in c[i::2]], runs=[(P(p), EVENTS[e]) for p, e in c[i::2]], tend=20, dt=dt) for dt in (.001, .002, .005) for i in (0, 1)]; res = pool(J); by = {(d['run'], d['dt']): d for d in res}; rows = []
    for a, b in ((.002, .001), (.005, .002)):
        for p, e in c:
            x, y = by[f'{p}_Q_{e}', a], by[f'{p}_Q_{e}', b]; f, g = x['lowest'] - y['lowest'], 100 * (x['angle_change'] / y['angle_change'] - 1)
            rows.append(row('V4', f'{1000 * a:.0f} ms against {1000 * b:.0f} ms, {p} {e}', f"lowest {x['lowest']:.5f} ({f:+.6f}) Hz, largest angle change {x['angle_change']:.3f} deg ({g:+.4f} %); out of step {x['out_of_step']}/{y['out_of_step']}, trips {x['trip']}/{y['trip']}", '0.005 Hz, 1 %', abs(f) < .005 and abs(g) < 1, step=a))
    c = [(p, e) for p in ('T09', 'S09') for e in FOUR] + [('T12', 'dip16'), ('S12', 'dip16')]; more = pool([dict(labels=[f'{p}_V_{e}' for p, e in c[i::2]], runs=[(P(p, 'V'), EVENTS[e]) for p, e in c[i::2]], tend=20, dt=dt) for dt in (.001, .002, .0025, .005) for i in (0, 1)]); by = {(d['run'], d['dt']): d for d in more}
    for a, b in ((.002, .001), (.0025, .001), (.005, .002)):                         # plants with voltage control: not part of the approved check, reported only
        for p, e in c: x, y = by[f'{p}_V_{e}', a], by[f'{p}_V_{e}', b]; f, g = x['lowest'] - y['lowest'], 100 * (x['angle_change'] / y['angle_change'] - 1); rows.append(row('V4', f'{1000 * a:g} ms against {1000 * b:.0f} ms, {p} {e}, voltage control', f"lowest {x['lowest']:.5f} ({f:+.6f}) Hz, largest angle change {x['angle_change']:.3f} deg ({g:+.4f} %); trips {C.say(x['trip'])} against {C.say(y['trip'])}; the limits of the check would be {'met' if abs(f) < .005 and abs(g) < 1 else 'exceeded'}", 'reported', step=a, gap=g))
    save('V4', rows, summaries=res + more)


SIMS = dict(V5=check_simulink.RUNS + check_simulink.MORE + check_simulink.LATE, W2=check_simulink.FINE, W3=check_simulink.TRIPS, W5=check_simulink.MAIN, W6=check_simulink.HARD + check_simulink.LAGS)
def matlab(command):
    """Starts one MATLAB batch run with the project's setup; its output goes to matlab_<time>.txt in the results folder. Returns a function that waits for its end. The old Simulink files of these
    checks are deleted first, so that a run that is not saved cannot be replaced by an older one."""
    import check_simulink as C
    for l in [l for k, q in SIMS.items() if f"'{k}'" in command for l in q]: (OUT / f'sim_{l}.mat').unlink(missing_ok=True)
    f = OUT / f"matlab_{time.strftime('%m%d_%H%M%S')}.txt"; tools = (HERE.parent / 'tools').as_posix(); q = subprocess.Popen(['matlab', '-batch', f"addpath('{tools}'); thesis_setup; {command}"], stdout=open(f, 'w', encoding='utf-8'), stderr=subprocess.STDOUT); CHILDREN.append(q)
    def finish(): c = q.wait(); print(f'MATLAB: exit code {c}, output in {f.name}', flush=True); assert c == 0, 'MATLAB stopped with an error'
    return finish


def simulink(part, sim):
    """Simulink runs of one part: sim = True: start them; a function: they already run, wait for them; False: use the saved ones. Returns a function that waits."""
    return sim if callable(sim) else matlab(f"wc_checks('{part}')") if sim else lambda: None


def V5(sim=True):
    wait = simulink('V5', sim); e = ('loss400', 'loss6', 'dip16')
    J = [dict(labels=[f'{p}_Q_{x}' for x in e], runs=[(P(p), EVENTS[x]) for x in e], tend=60, keep='py') for p in ('T09', 'S09')]
    J += [dict(labels=[f'S09_V_{x}' for x in ('loss400', 'dip16')], runs=[(P('S09', 'V'), EVENTS[x]) for x in ('loss400', 'dip16')], tend=60, keep='py'), dict(labels=['T09_Q_pulse30', 'T09_Q_pulse16'], runs=[(P('T09'), None)] * 2, tend=20, signal='pulses', keep='py')]
    s = dict(EVENTS['dip16'], **export_data.SHALLOW)                              # reported only: a dip to 0.8 p.u. after which plant 16 trips late; 'free': the same with the slow voltage control not frozen above 1.1 p.u.
    J += [dict(labels=['S09_V_shallow'], runs=[(P('S09', 'V'), s)], opt=o, tend=60, keep=k) for o, k in (({}, 'py'), (dict(VUP=9.0), 'free'))]
    pool(J); wait(); save('V5', check_simulink.V5(row))


# ------------------------------------------------------------------ W1 to W6: true average, short circuit at bus 26
def version(commit):
    """gridv1.py as it was in a commit, as a module."""
    q = subprocess.run(['git', 'show', f'{commit}:04_Implementation/grid_v1/gridv1.py'], cwd=ROOT, capture_output=True, check=True).stdout; m = types.ModuleType('gridv1_' + commit); m.__file__ = str(HERE / 'gridv1.py'); exec(compile(q, f'gridv1.py at {commit}', 'exec'), m.__dict__); return m


def one_w1(a):
    part, mode, new, c = a; B, A = version(BEFORE), version(new) if new else N; ways = ((B, B.options() if part == 'a' else B.options(trip=dict(B.PRC029, mean=True))), (A, A.options(trip=A.LAG) if part == 'a' else A.options()))
    x, y = (M.Grid([(M.point(p, mode), M.EVENTS[e]) for p, e in c], o).run(5.0, .002) for M, o in ways); res = []
    for i, (p, e) in enumerate(c):
        d = abs(x['X'][i] - y['X'][i]); k = np.unravel_index(d.argmax(), d.shape); t = [[None if np.isnan(q) else float(q) for q in r['ext']['trip'][i]] for r in (x, y)]; first = min([q for r in t for q in r if q is not None], default=np.inf); res.append((part, mode, new, len(c), p, e, float(d.max()), N.STATE_NAMES[k[1]], t, float(d[x['t'] < first - 1e-9].max())))
    return res


def W1():
    c = [(p, e) for p in ('T09', 'S09') for e in FOUR]; J = [(p, m, DEFAULT_ONLY, c) for p in 'ab' for m in 'QV'] + [('a', m, None, c) for m in 'QV']
    J += [('b', m, None, c) for m in 'QV'] + [('b', m, None, [x]) for m in 'QV' for x in c]                              # each run alone: runs of one batch share the number of solution steps for the load voltages, so one trip at another moment changes all of them within load_tol (1e-6 p.u.)
    with Pool(WORKERS) as q: res = [r for y in q.map(one_w1, J, chunksize=1) for r in y]
    rows = []
    for a, m, n, size, p, e, g, s, t, h in res:
        first_way = a == 'b' and n is None and size > 1                              # first way of running (30 December, 03:46): its 16 rows missed the mark; kept in view, judged is the second way
        rows.append(row('W1', f"{'final code' if n is None else 'only the default changed'}, ({a}) {'lag' if a == 'a' else 'true average'}{', all eight runs in one batch' if first_way else ', each run alone' if a == 'b' and n is None else ''}, {p} {m} {e}", f"largest gap {g:.1e} ({s}); trips before {check_simulink.say(t[0])}, after {check_simulink.say(t[1])}" + (f'; until the first trip {h:.1e}' if any(x is not None for r in t for x in r) else ''), 'reported (first way of running, misses 1e-9)' if first_way else '1e-9', None if first_way else g < 1e-9, gap=g, gap_before_trip=h, stage='final' if n is None else 'default only'))
    save('W1', rows)


def by_hand(t, kind, T=1 / 60):
    """Average of the last cycle by hand: 1 plus the height times the part of the cycle that the signal has been changed. Step: 1.0 to 0.5 at t = 0. Pulse: 1.0 to 1.5 from 0 to 10 ms."""
    inside = lambda a, b: np.clip(np.minimum(t, b) - np.maximum(t - T, a), 0, None); return 1 - .5 * inside(0, 9e9) / T if kind == 'step' else 1 + .5 * inside(0, .010) / T


def W2(sim=True):
    wait = simulink('W2', sim); rows = []
    for dt in (.001, .002, .0025, .005):
        for kind in ('step', 'pulse'):
            t = np.arange(-20, 41) * dt; after = np.where(t < -1e-9, 1.0, .5) if kind == 'step' else np.where((t > -1e-9) & (t < .010 - 1e-9), 1.5, 1.0); before = np.r_[1.0, after[:-1]]                                     # both signals are flat between the steps, so just before a step they have the value of the step before
            A = N.Average(np.ones(1), 1 / 60, dt); mine = np.array([A.next(b * np.ones(1), a * np.ones(1))[0] for b, a in zip(before, after)]); B = N.Average(np.ones(1), 1 / 60, dt); old = np.array([B.next(a * np.ones(1), a * np.ones(1))[0] for a in after]); h = by_hand(t, kind)
            rows.append(row('W2', f"(a) {'voltage step 1.0 to 0.5 p.u.' if kind == 'step' else 'pulse of 10 ms, 1.0 to 1.5 p.u.'}, step {1000 * dt:g} ms", f'largest gap to the calculation by hand {abs(mine - h).max():.1e} p.u.; with the average of 29 December (straight lines through the jump) {abs(old - h).max():.4f}', '0.001 p.u.', abs(mine - h).max() < .001, gap=float(abs(mine - h).max()), old_gap=float(abs(old - h).max())))
    c = [(p, b) for b in (26, 16) for p in ('T09', 'S09')]; res = pool([dict(labels=[f'{p}_Q_fine{b}' for p, b in c], runs=[(P(p), EVENTS[f'short{b}']) for p, b in c], tend=1.3, dt=.0005, out=.0005, keep='py')] + [dict(labels=[f'{p}_Q_short{b}' for p, b in c], runs=[(P(p), EVENTS[f'short{b}']) for p, b in c], tend=1.3, dt=dt, out=dt, opt=dict(trip=N.WATCH)) for dt in (.0005, .001, .002, .0025, .005)])
    for i, (p, b) in enumerate(c): q = [res[4 * (k + 1) + i]['reading'] for k in range(5)]; rows.append(row('W2', f'(a) in the model, {p}, short circuit at bus {b}, protection off', 'highest average at steps of 0.5, 1, 2, 2.5 and 5 ms: ' + '; '.join(f"plant {u} " + ', '.join(f'{x[j][1]:.3f}' for x in q) for j, u in enumerate(N.PLANT_BUS)) + ' p.u.', 'reported', highest=[[x[j][1] for x in q] for j in (0, 1)]))
    wait(); save('W2', rows + check_simulink.W2(row))


def W3(sim=True):
    wait = simulink('W3', sim); rows = []; pool([dict(labels=[f'T09_Q_{w}'], runs=[(P('T09'), dict(kind='shunt', bus=16, b=b, t=1.0))], tend=8, dt=.001, out=.001, keep='py') for w, b in export_data.SHUNT.items()])
    for j, b, trip, want, why in table_runs(): rows.append(row('W3', f"plant {N.PLANT_BUS[j]}, {'reactance' if b > 0 else 'capacitor'} of {abs(b):g} p.u., Python", f"trip at {trip:.3f} s; calculated apart from the voltage: {want if want is None else round(want, 4)} s ({why})", 'reported', None, gap=None if want is None else trip - want))
    wait(); save('W3', check_simulink.W3(row) + rows)


def W4():
    C = check_simulink; c = [(p, m, e) for e in ('short26', 'dip16') for p in ('T09', 'S09') for m in 'QV']; res = pool([dict(labels=[f'{p}_{m}_{e}' for p, m, e in c[i::2]], runs=[(P(p, m), EVENTS[e]) for p, m, e in c[i::2]], tend=20, dt=dt) for dt in (.001, .002, .0025, .005) for i in (0, 1)]); by = {(d['run'], d['dt']): d for d in res}; rows = []
    for a, b in ((.002, .001), (.0025, .002), (.005, .002)):
        for p, m, e in c:
            x, y = by[f'{p}_{m}_{e}', a], by[f'{p}_{m}_{e}', b]; f, g = x['lowest'] - y['lowest'], 100 * (x['angle_change'] / y['angle_change'] - 1); same = [(q is None) == (r is None) for q, r in zip(x['trip'], y['trip'])]
            rows.append(row('W4', f'{1000 * a:g} ms against {1000 * b:g} ms, {p} {m} {e}', f"lowest {x['lowest']:.5f} ({f:+.6f}) Hz, largest angle change {x['angle_change']:.3f} deg ({g:+.4f} %); trips {C.say(x['trip'])} against {C.say(y['trip'])}; highest average plant 6 {x['reading'][0][1]:.4f}/{y['reading'][0][1]:.4f}, plant 16 {x['reading'][1][1]:.4f}/{y['reading'][1][1]:.4f}; out of step {x['out_of_step']}/{y['out_of_step']}", '0.005 Hz, 1 %, same trips', abs(f) < .005 and abs(g) < 1 and all(same), step=a, gap=g))
    save('W4', rows, summaries=res)


def W5(sim=True):
    wait = simulink('W5', sim); c = [l.split('_') for l in check_simulink.MAIN]; pool([dict(labels=['_'.join(x) for x in c[i::2]], runs=[(P(p, m), EVENTS[e]) for p, m, e in c[i::2]], tend=60, keep='py') for i in (0, 1)]); wait(); save('W5', check_simulink.W5(row))


def W6(sim=True):
    wait = simulink('W6', sim); pool([dict(labels=[f'{p}_Q_short16{x}' for p in ('T09', 'S09')], runs=[(P(p), EVENTS['short16']) for p in ('T09', 'S09')], opt=dict(trip=N.WATCH if x else N.PRC029), tend=60, keep='py') for x in ('', 'off')]); wait(); save('W6', check_simulink.W6(row))


TABLE = [(j, b) for j in (0, 1) for b in (100.0, 250.0, 1000.0, 5000.0, -12.0, -20.0)]
def table_runs():
    """Several rows of the protection table at both plants, Python only: reactances and capacitors of several sizes stay at the plant's bus; the trip is compared with table_trip()."""
    import check_simulink as C
    g = N.Grid([(P('T09'), dict(kind='shunt', bus=N.PLANT_BUS[j], b=b, t=1.0)) for j, b in TABLE]); r = g.run(4.6, .001, out=.001); res = []
    for i, (j, b) in enumerate(TABLE): w = abs(r['V'][i][:, g.mon + j]); res.append((j, b, float(r['ext']['trip'][i][j]), *C.table_trip(r['t'], w, N.PRC029)))
    return res


def V6():
    """(a) forced runs, and the extremes of all other runs; (b) is W3."""
    g = N.Grid([(P(p, m), None) for p, m, _ in FORCED]); X = g.x0.copy(); X[:, IX['speed']] += 8 * np.pi * np.array([c[2] for c in FORCED])[:, None] * g.on
    res = job(dict(labels=[f'{p}_{m}_{s:+d}' for p, m, s in FORCED], runs=[(P(p, m), None) for p, m, _ in FORCED], tend=3, signal='push', start=X))
    gap, used = two_ways(); rows = check_simulink.V6(row, res, N.options()); rows.insert(1, row('V6', '(a) second way of solving the load voltages', f"used {max(d['second_way'] for d in res)} times in the forced runs; largest gap between both ways at 80 moments of the dip and the short circuit {gap:.1e} p.u.", 'reported')); save('V6', rows)


def V7(again=False):
    import andes_check as A
    andes_data.main(); saved = [f'andes_{p}{x}.{k}' for p in ('T09', 'S09') for x in ('', '_half_step') for k in ('npz', 'json')]; w1 = OUT / 'W1.json'; same = (OLD / 'andes_input.json').read_bytes() == (OUT / 'andes_input.json').read_bytes(); held = w1.exists() and all(r['passed'] is not False for r in json.loads(w1.read_text(encoding='utf-8'))['rows'] if 'loss6' in r['case'])
    use = not again and same and held and all((OLD / f).exists() for f in saved); note = row('V7', 'ANDES runs', f"{'the saved runs of 29 December' if use else 'made now'}; input file {'the same as then' if same else 'changed'}; W1 for the loss of plant 6 {'holds' if held else 'does not hold or was not run'}", 'reported')
    res = pool([dict(labels=[f'{p}_{w}' for p in ('T09', 'S09')], runs=[(P(p), EVENTS['loss6']) for p in ('T09', 'S09')], opt=dict(hydro=False, pll=q), tend=60, keep='V7') for w, q in (('loop', N.BASE['pll']), ('noloop', None))])
    if use: [shutil.copy2(OLD / f, OUT / f) for f in saved]
    else:
        home = A.PYTHON.parents[1] / 'thesis_home'; home.mkdir(exist_ok=True); env = dict(os.environ, HOME=str(home), USERPROFILE=str(home))
        subprocess.run([str(A.PYTHON), str(HERE / 'andes_check.py'), 'prepare'], env=env, check=True); q = [subprocess.Popen([str(A.PYTHON), str(HERE / 'andes_check.py'), *a], env=env, stdout=open(OUT / f"andes_{'_'.join(a)}.txt", 'w', encoding='utf-8'), stderr=subprocess.STDOUT) for a in (('T09',), ('S09',), ('T09', '12', '0.005'), ('S09', '12', '0.005'))]; print('ANDES exit codes', [x.wait() for x in q])
    save('V7', [note] + A.compare(row, S))


ADVISOR = {'T09': (1.057, 8.80), 'S09': (1.055, 10.55), 'T12': (1.053, 9.98), 'T30': (1.053, 11.05)}
def push_test(change, p='T09', mode='Q', size=1e-5):
    """linear() against the model itself: a small random push of all moving states, 5 s. Returns the largest gap of all states, relative to the size of the state's own movement."""
    from scipy.linalg import expm
    g = N.Grid([(P(p, mode), None)], N.options(**change, load_tol=1e-12)); A, names = g.linear(); use = g.moving(); x0 = np.zeros(g.x0.shape[1]); x0[use] = size * np.random.default_rng(8601).uniform(-1, 1, use.sum()); r = g.run(5.0, .001, start=g.x0 + x0); y = r['X'][0][:, use] - g.x0[0][use]; step = expm(A * .01); z = [x0[use]]
    for _ in range(len(y) - 1): z.append(step @ z[-1])
    z = np.array(z); return float((abs(y - z).max(0) / abs(y).max()).max()), len(names)


LINEAR = {'version 1, dead band off': dict(dead_band=False), 'all parts off': N.ALL_OFF, 'without hydro governor': dict(dead_band=False, hydro=False), 'without constant-current loads': dict(dead_band=False, loads=False), 'without plant connection': dict(dead_band=False, connection=False), 'current follows the voltage at once': dict(dead_band=False, pll=None), 'version 1, voltage control': dict(dead_band=False)}


def one_v8(a):
    if len(a) == 1: g, k = push_test(LINEAR[a[0]], mode='V' if a[0].endswith('control') else 'Q'); return row('V8', f'linear() against the model: {a[0]}', f'largest gap {100 * g:.4f} % of the largest movement ({k} states)', 'reported')
    band, p, m = a; A, n = N.Grid([(P(p, m), None)], N.options(dead_band=band)).linear(); f, z, who = N.swings(A, n)[0]; judged = not band and m == 'Q' and p in ADVISOR; e = np.linalg.eigvals(A); far = f' (advisor {ADVISOR[p][0]:.3f} Hz, {ADVISOR[p][1]:.2f} %)' if judged else ''
    return row('V8', f"{p} {m}, dead band {'on' if band else 'off'}", f'least damped swing {f:.4f} Hz, {z:.3f} %{far}; {who}; {len(n)} states, largest real part {e.real.max():+.0e} per s', '0.005 Hz, 0.1 points' if judged else 'reported', abs(f - ADVISOR[p][0]) < .005 and abs(z - ADVISOR[p][1]) < .1 if judged else None, hz=f, damping=z)


def V8():
    with Pool(WORKERS) as q: save('V8', q.map(one_v8, [(name,) for name in LINEAR] + [(b, p, m) for b in (False, True) for p in ('T09', 'S09', 'T12', 'T30', 'S12') for m in 'QV'], chunksize=1))


def peaks(e):
    """Voltage at both plants after the end of a short circuit, step 0.5 ms, protection off: at the converters, at the 345 kV bus, and as the protection reads it with the average and with the old lag."""
    C = check_simulink; dt, rows = .0005, []; g = N.Grid([(P(p), EVENTS[e]) for p in ('T09', 'S09')], N.options(trip=N.WATCH)); r = g.run(1.6, dt, out=dt); k = r['t'] >= 1 + EVENTS[e]['length'] - 1e-9
    for i, p in enumerate(('T09', 'S09')):
        for j, b in enumerate(N.PLANT_BUS): v, w, a = abs(r['V'][i][:, 10 + j]), abs(r['V'][i][:, g.mon + j]), r['reading'][i][:, j]; ms = lambda u, x: 1000 * dt * (u[k] > x).sum(); rows.append(row('side', f'voltage after the event: {p} {e}, plant {b}', f"converters: peak {v[k].max():.2f} p.u., {ms(v, 1.2):.0f} ms above 1.2, {ms(v, 1.3):.0f} ms above 1.3; 345 kV bus: peak {w[k].max():.2f}, {ms(w, 1.2):.0f} ms above 1.2; the protection reads: average {a[k].max():.3f}, {ms(a, 1.2):.0f} ms above 1.2; old lag {C.lag(r['t'], w)[k].max():.3f}", 'reported'))
    return rows


def side():
    """Side runs, reported only: how much some assumptions matter for the dip and the main short circuit, the voltage peaks after the short circuits, and the old lag in the protection."""
    kinds = {'standard': {}, 'return 1 p.u. per second': dict(RRPWR=1.0), 'loads are impedances below 0.5 p.u.': dict(low_load=.5), 'loads are impedances below 0.7 p.u.': dict(low_load=.7)}; c = [(p, e) for p in ('T09', 'S09') for e in ('dip16', 'short26')]
    n = N.NET; kinds['collector value of the source taken on 100 MVA instead of the plant rating'] = dict(net=dict(n, rc=n['rc'] * N.RATED, xc=n['xc'] * N.RATED, bc=n['bc'] / N.RATED)); res = pool([dict(labels=[f'{p}_Q_{e}' for p, e in c], runs=[(P(p), EVENTS[e]) for p, e in c], opt=o, tend=20) for o in kinds.values()]); rows = []; say = check_simulink.say
    text = lambda d: f"largest angle change {d['angle_change']:.2f} deg, lowest {d['lowest']:.3f}, highest {d['highest']:.3f} Hz, out of step {d['out_of_step']}, trips {say(d['trip'])}, highest average {d['reading'][0][1]:.3f} / {d['reading'][1][1]:.3f} p.u."
    for i, k in enumerate(kinds): rows += [row('side', f"{k}: {d['run']}", text(d), 'reported') for d in res[4 * i:4 * i + 4]]
    kinds = {'standard': {}, 'temporary droop 0.42 (rule on the 1,200 MVA of the plant)': dict(hydro=dict(N.HYDRO, RT=.42)), 'temporary droop 0.46 (average of the source)': dict(hydro=dict(N.HYDRO, RT=.46))}; c = [('T09', 'loss400'), ('S09', 'loss400')]
    res = pool([dict(labels=[f'{p}_Q_{e}' for p, e in c], runs=[(P(p), EVENTS[e]) for p, e in c], opt=o, tend=30) for o in kinds.values()])
    for i, k in enumerate(kinds): rows += [row('side', f"{k}: {d['run']}", f"lowest {d['lowest']:.4f} Hz, largest angle change {d['angle_change']:.2f} deg", 'reported') for d in res[2 * i:2 * i + 2]]
    c = [(p, m, e) for e in ('short26', 'dip16', 'short16') for p in ('T09', 'S09') for m in 'QV']; res = pool([dict(labels=[f'{p}_{m}_{e}' for p, m, e in c], runs=[(P(p, m), EVENTS[e]) for p, m, e in c], opt=o, tend=20) for o in ({}, dict(trip=N.LAG))])
    for i, k in enumerate(('true average (the model)', 'old lag (comparison)')): rows += [row('side', f"{k}: {d['run']}", text(d), 'reported') for d in res[12 * i:12 * i + 12]]
    with Pool(2) as q: rows += [x for y in q.map(peaks, ('short26', 'short16')) for x in y]
    save('side', rows)


def random_points(n=96, seed=8601):
    """Each plant 50 to 100 %, load 90 to 110 %; in turn buses 35 and 36 off, plant mode, and the plant that loses 400 MW: twelve points for each of the eight combinations."""
    q = np.random.default_rng(seed); u = q.uniform([.5, .5, .9], [1, 1, 1.1], (n, 3)); return [(dict(name=f'R{i + 1:02d}', plant=(a, b), load=l, off=(35, 36) if i % 2 else (), mode='QV'[i // 2 % 2]), i // 4 % 2) for i, (a, b, l) in enumerate(u)]


close = lambda d: any(1.15 <= x[1] <= 1.25 for x in d['reading'])                    # the two programs differ by 0.01 to 0.03 p.u. there
first = lambda d: min([x for x in d.get('would_trip', d['trip']) if x is not None], default=None)
def late(d, end): t = first(d); return t is not None and t > end + .5               # a trip long after the end of the event: 'above 1.2 at once' acts within 0.05 s, the other rows of the table need at least 1 s
stuck = lambda d: max(d['converter_V_end']) > 1.1                                    # the slow voltage control is still frozen at the end of the run
SHORTS = {'short26': 'short circuit at bus 26, line 26-27 off', 'short2': 'short circuit at bus 2, line 2-3 off', 'short16': 'hard case: bus 16, line 16-17 off, with the trip', 'short16off': 'hard case: bus 16, line 16-17 off, protection switched off'}


def points():
    pts, no = [], []
    for p, j in random_points():
        try: bad = N.Grid([(p, None)]).start_problems(0)
        except RuntimeError as e: bad = [str(e)]
        no.append(dict(point=p['name'], reason=bad)) if bad else pts.append((p, j))
    part = [pts[i:i + 32] for i in range(0, len(pts), 32)]; J = [dict(labels=[f"{p['name']}_loss400" for p, _ in q], runs=[(p, dict(EVENTS['loss400'], plant=j)) for p, j in q], tend=60, out=.1) for q in part]
    J += [dict(labels=[f"{p['name']}_{e}" for p, _ in q], runs=[(p, EVENTS[e.replace('off', '')]) for p, _ in q], opt=dict(trip=N.WATCH) if e.endswith('off') else {}, tend=20, out=.1) for e in SHORTS for q in part]
    res = pool(J); info = {p['name']: dict(plant=list(p['plant']), load=p['load'], off=len(p['off']) > 0, mode=p['mode'], loses=N.PLANT_BUS[j]) for p, j in pts}
    for d in res: q = d['run'].split('_'); d.update(info[q[0]], point=q[0], event=q[1])
    rows = []
    for e in ['loss400', *SHORTS]:
        for off in (False, True):
            c = [d for d in res if d['event'] == e and d['off'] == off]; w, h, a = min(c, key=lambda d: d['lowest']), max(c, key=lambda d: d['highest']), max(c, key=lambda d: d['angle_change']); ang = [d['angle_change'] for d in c]; top = [max(d['reading'][j][1] for d in c) for j in (0, 1)]; n = lambda f: sum(f(d) for d in c)
            rows.append(row('96', f"{SHORTS.get(e, '400 MW loss')}, {'35 and 36 off' if off else 'all generators'}, {len(c)} points", f"trips: plant 6 at {n(lambda d: d['trip'][0] is not None)}, plant 16 at {n(lambda d: d['trip'][1] is not None)}; highest average {top[0]:.3f} / {top[1]:.3f} p.u.; largest angle change {min(ang):.1f} to {a['angle_change']:.1f} deg ({a['point']}), median {np.median(ang):.1f}; lowest {w['lowest']:.3f} Hz ({w['point']}), median {np.median([d['lowest'] for d in c]):.3f}; highest {h['highest']:.3f} Hz ({h['point']}); below 59.5 Hz: {n(lambda d: d['lowest'] < 59.5)}; out of step: {n(lambda d: d['out_of_step'] is not None)}; a valve reaches its limit: {n(lambda d: d['opening_of_limit'] > 1 - 1e-6)}; average between 1.15 and 1.25: {n(close)}, above 1.18: {n(lambda d: max(x[1] for x in d['reading']) > 1.18)}; a converter above 1.1 p.u. at the end: {n(stuck)}", 'reported' + ('; stop and ask if a plant trips or a generator loses synchronism' if e == 'short26' else '')))
    rows.append(row('96', 'points that cannot start', f"{len(no)}: {'; '.join(q['point'] + ' ' + str(q['reason'][0]) for q in no) or 'none'}", 'reported')); save('points', rows, runs=res, cannot_start=no)


VOLTS, LENGTHS = (.3, .4, .5, .6, .7, .8), (.10, .15, .25)
WAYS = {'the model': {}, 'voltage control frozen earlier (below 0.98 instead of 0.9 p.u.)': dict(VDIP=.98), 'voltage control never frozen': dict(VDIP=0, VUP=9), 'no extra reactive current in a dip': dict(KQV=0.0)}
def one_cause(a):
    way, mode, j, u, L = a; pts = [p for p, _ in random_points() if len(p['off']) and p['mode'] == mode]; g = N.Grid([(p, dict(kind='dip', plant=j, volt=u, length=L, t=1.0)) for p in pts], N.options(trip=N.WATCH, **WAYS[way])); r = g.run(1.4, .002, out=.002)
    k = int(np.argmin(abs(r['t'] - 1 - L))) - 1; i = N.STATE_NAMES.index(f'reactive plant {N.PLANT_BUS[j]}'); vf = N.STATE_NAMES.index(f'Vf plant {N.PLANT_BUS[j]}'); x = r['X']; n = int((~np.isnan(r['ext']['trip'])).any(1).sum())
    return row('dips', f"cause, {way}: bus {N.PLANT_BUS[j]}, {u:g} p.u. left, {L:.2f} s, mode {mode}, 35 and 36 off", f"trips at {n} of {len(pts)} points; highest average there {np.median(r['ext']['reading'][:, j, 1]):.3f} p.u.; voltage that the controls measure at the end of the dip {np.median(x[:, k, vf]):.3f} p.u.; reactive current command of the slow control {np.median(x[:, 0, i]):+.2f} before, {np.median(x[:, k, i]):+.2f} at the end of the dip (medians)", 'reported', trips=n)


LATE_WAYS = {'the model (frozen below 0.9 and above 1.1 p.u.)': {}, 'not frozen above 1.1 p.u.': dict(VUP=9.0), 'frozen below 0.8 and above 1.2 p.u. (default values of REEC_B in ANDES)': dict(VDIP=.8, VUP=1.2)}
def one_late(a):
    """Late trips: voltage control, 35 and 36 off, 24 points, 20 s, one setting changed. Diagnosis only: the model itself is not changed."""
    way, j, u, L, dt = a; pts = [p for p, _ in random_points() if len(p['off']) and p['mode'] == 'V']; g = N.Grid([(p, dict(kind='dip', plant=j, volt=u, length=L, t=1.0)) for p in pts], N.options(trip=N.WATCH, **LATE_WAYS[way])); r = g.run(20, dt, out=.1); f = np.nanmin(np.where(np.isnan(r['ext']['trip']), np.inf, r['ext']['trip']), 1); V = abs(r['V'][:, -1, 10:12]).max(1); q = r['X'][:, :, IX['reactive']][:, :, 1]; w = f[(f > 1.5 + L) & np.isfinite(f)]
    return row('dips', f'late trips, {way}: bus {N.PLANT_BUS[j]}, {u:g} p.u. left, {L:.2f} s, step {1000 * dt:g} ms', f"trips right after the dip at {(f <= 1.5 + L).sum()}, later at {len(w)} of {len(pts)} points{f' (from {w.min():.1f} to {w.max():.1f} s)' if len(w) else ''}; at 20 s a converter is above 1.1 p.u. at {(V > 1.1).sum()} points (highest {V.max():.3f}); reactive current command of the slow control of plant 16 {np.median(q[:, 0]):+.2f} before, {np.median(q[:, -1]):+.2f} at 20 s (medians)", 'reported', late=len(w), stuck=int((V > 1.1).sum()))


def dips():
    """Which dips make a plant trip? All 96 points, both plant buses, 20 s, 2.5 ms. (Up to the first full run: 3 s, as in the brief. That misses trips that come 9 to 19 s after the dip; found by the reviewer.) The protection is
    switched off, so that the highest average is seen without the effect of a trip; the first trip is the same with and without it. The dips of 0.15 s are run again with the protection on: same points, and does the second plant follow?"""
    pts = [p for p, _ in random_points()]; n = len(pts); case = [(j, u, L) for j in (0, 1) for u in VOLTS for L in LENGTHS]; again = [c for c in case if c[2] == .15]; runs = lambda cs, o: dict(labels=[p['name'] for _ in cs for p in pts], runs=[(p, dict(kind='dip', plant=j, volt=u, length=L, t=1.0)) for j, u, L in cs for p in pts], opt=o, tend=20, dt=.0025, out=.1); three = lambda c: [c[i:i + 3] for i in range(0, len(c), 3)]
    res = pool([runs(c, dict(trip=N.WATCH)) for c in three(case)] + [runs(c, {}) for c in three(again)]); real = {c: res[n * (len(case) + i):n * (len(case) + i + 1)] for i, c in enumerate(again)}; out, rows = [], []
    for i, (j, u, L) in enumerate(case):
        for p, d in zip(pts, res[n * i:n * i + n]): out.append(dict(point=p['name'], bus=N.PLANT_BUS[j], volt=u, length=L, mode=p['mode'], off=len(p['off']) > 0, plant=list(p['plant']), load=p['load'], would_trip=d['would_trip'], late=late(d, 1 + L), stuck=stuck(d), highest=[x[1] for x in d['reading']], at=d['reading_at'], long_high=d['long_high'], converter_V_end=d['converter_V_end'], angle_change=d['angle_change'], lowest=d['lowest'], out_of_step=d['out_of_step'], shunt=d['shunt']))
        o = out[-n:]; hit = [first(d | dict(trip=[])) is not None for d in o]; g = lambda m, off: f"{sum(h for h, d in zip(hit, o) if d['mode'] == m and d['off'] == off)} of {sum(d['mode'] == m and d['off'] == off for d in o)}"; more = ''
        if L == .15: q = real[j, u, L]; a, b = [first(d) for d in q], [first(d | dict(trip=[])) for d in o]; more = f"; protection on: {'the same first trips' if a == b else f'first trips differ at {sum(x != y for x, y in zip(a, b))} points'}, both plants trip at {sum(None not in d['trip'] for d in q)}, lowest {min(d['lowest'] for d in q):.3f} Hz, out of step {sum(d['out_of_step'] is not None for d in q)}"
        rows.append(row('dips', f'bus {N.PLANT_BUS[j]}, {u:g} p.u. left, {L:.2f} s', f"trips at {sum(hit)} of {n} points, {sum(d['late'] for d in o)} of them late (plant 6 at {sum(d['would_trip'][0] is not None for d in o)}, plant 16 at {sum(d['would_trip'][1] is not None for d in o)}); all generators Q {g('Q', False)}, V {g('V', False)}; 35 and 36 off Q {g('Q', True)}, V {g('V', True)}; highest average {max(d['highest'][0] for d in o):.3f} / {max(d['highest'][1] for d in o):.3f}; close cases {sum(any(1.15 <= x <= 1.25 for x in d['highest']) for d in o)}; a converter above 1.1 p.u. at 20 s at {sum(d['stuck'] for d in o)}, of them without a trip {sum(d['stuck'] and not h for d, h in zip(o, hit))}{more}", 'reported', trips=sum(hit)))
    for low, long in ((.3, .25), (.5, .25), (.5, .15), (.6, .15), (.7, .15)):                                             # shares for whole ranges; "near": a trip, or the average above 1.18, or above 1.08 for 1 s: 0.02 p.u. below the table
        c = [d for d in out if d['volt'] >= low and d['length'] <= long]; trip = lambda d: first(d | dict(trip=[])) is not None; near = lambda d: trip(d) or max(d['highest']) > 1.18 or max(d['long_high']) >= 1; groups = (('all', c), ('Q', [d for d in c if d['mode'] == 'Q']), ('V, all generators', [d for d in c if d['mode'] == 'V' and not d['off']]), ('V, 35 and 36 off', [d for d in c if d['mode'] == 'V' and d['off']])); per = lambda f: ', '.join(f'{name} {100 * np.mean([f(d) for d in q]):.1f} %' for name, q in groups)
        rows.append(row('dips', f'whole range {low:g} to {VOLTS[-1]:g} p.u., {LENGTHS[0]:.2f} to {long:.2f} s, {len(c)} dips', f"trips: {per(trip)}; late trips: {per(lambda d: d['late'])}; trip or within 0.02 p.u. of one: {per(near)}; converter above 1.1 p.u. at 20 s: {per(lambda d: d['stuck'])}; out of step: {sum(d['out_of_step'] is not None for d in c)}", 'reported'))
    shallow = [('V', 1, .5, .15), ('V', 1, .7, .15), ('V', 1, .8, .15), ('V', 0, .5, .15), ('V', 0, .7, .15), ('V', 0, .8, .25)]; deep = [(m, j, .3, .15) for m in 'QV' for j in (0, 1)]      # why? Diagnosis only: the model itself is not changed
    J = [(w, *c) for w in WAYS for c in (shallow if 'froz' in w else shallow + deep)]; K = [(w, *c, .0025) for w in LATE_WAYS for c in ((1, .8, .10), (1, .8, .15), (0, .8, .15), (1, .7, .15), (1, .6, .10))] + [(next(iter(LATE_WAYS)), 1, .8, .10, dt) for dt in (.002, .005)]
    with Pool(WORKERS) as q: b = q.map_async(one_late, K, chunksize=1); a = q.map_async(one_cause, J, chunksize=1); rows += a.get() + b.get()
    save('dips', rows, runs=out)


PLACES = [(1, 2), (1, 39), (2, 3), (2, 25), (3, 4), (3, 18), (4, 5), (4, 14), (5, 6), (5, 8), (6, 7), (6, 11), (7, 8), (8, 9), (9, 39), (10, 11), (10, 13), (13, 14), (14, 15), (15, 16), (16, 17), (16, 21), (16, 24), (17, 18), (17, 27), (21, 22), (22, 23), (23, 24), (25, 26), (26, 27), (26, 28), (26, 29), (28, 29)]
SECOND = [(25, (2, 25)), (23, (23, 24)), (29, (26, 29))]
def one_place(a):
    b, l = a; pts = [p for p, _ in random_points() if len(p['off']) and p['mode'] == 'V'][::2]; e = N.Grid([(p, dict(kind='short', bus=b, line=l, length=.1, t=1.0)) for p in pts], N.options(trip=N.WATCH)).run(20.0, .005, out=.1)['ext']; f = np.nanmin(np.where(np.isnan(e['trip']), np.inf, e['trip']), 1); n, w = int(np.isfinite(f).sum()), int((np.isfinite(f) & (f > 1.6)).sum()); top = e['reading'][:, :, 1].max(0)
    return max(top), row('places', f'short circuit at bus {b}, line {l[0]}-{l[1]} off, 12 points', f'trips at {n}, {w} of them late; highest average {top[0]:.3f} / {top[1]:.3f} p.u.; out of step {int((~np.isnan(e["sync"])).sum())}', 'reported', trips=n, highest=top.tolist())


def places():
    """Added on 30 December after the first run of the 96 points, because plant 16 trips at 2 points after a short circuit at bus 2. Which other places leave both plants on? All lines between 345 kV buses whose loss does not
    split the grid, both ends, at the 12 points that trip most easily (voltage control, 35 and 36 off, every second one), 20 s, 5 ms; then three candidates at all 96 points, 20 s, 2.5 ms, protection on."""
    with Pool(WORKERS) as q: rows = [r for _, r in sorted(q.map(one_place, [(b, l) for l in PLACES for b in l if b != 39], chunksize=2), key=lambda x: x[0])]
    pts = [p for p, _ in random_points()]; res = pool([dict(labels=[f"{p['name']}_bus{b}" for p in pts[i:i + 32]], runs=[(p, dict(kind='short', bus=b, line=l, length=.1, t=1.0)) for p in pts[i:i + 32]], tend=20, dt=.0025, out=.1) for b, l in SECOND for i in range(0, 96, 32)])
    for i, (b, l) in enumerate(SECOND):
        for off in (False, True): c = [d for d, p in zip(res[96 * i:96 * i + 96], pts) if (len(p['off']) > 0) == off]; ang = [d['angle_change'] for d in c]; top = [max(d['reading'][j][1] for d in c) for j in (0, 1)]; rows.append(row('places', f"bus {b}, line {l[0]}-{l[1]} off, {'35 and 36 off' if off else 'all generators'}, 48 points", f"trips: plant 6 at {sum(d['trip'][0] is not None for d in c)}, plant 16 at {sum(d['trip'][1] is not None for d in c)}, of them late {sum(late(d, 1.1) for d in c)}; highest average {top[0]:.3f} / {top[1]:.3f} p.u.; average between 1.15 and 1.25 at {sum(close(d) for d in c)}, above 1.18 at {sum(max(x[1] for x in d['reading']) > 1.18 for d in c)}; largest angle change {min(ang):.1f} to {max(ang):.1f} deg, median {np.median(ang):.1f}; lowest {min(d['lowest'] for d in c):.3f} Hz; out of step {sum(d['out_of_step'] is not None for d in c)}", 'reported'))
    save('places', rows, runs=res)


def one_time(a):
    """Computing time of whole 20 s runs, per run. Events in equal thirds: 400 MW loss, dip, short circuit. (The first version scaled up a short stretch, which in batches ended before the event: far too fast.)"""
    B, dt = a; e = [EVENTS[k] for k in ('loss400', 'dip16', 'short26')]; g = N.Grid([(P(('T09', 'S09')[i // 3 % 2]), e[i % 3]) for i in range(B)]); t = time.time(); g.run(20.0, dt, out=.02); return (time.time() - t) / B


def timing():
    rows = []
    for dt, batches in ((.002, (64,)), (.0025, (64, 256)), (.005, (64,))):
        one = one_time((3, dt)) * 3; rows.append(row('time', f'3 runs of 20 s together, one process, step {1000 * dt:g} ms', f'{one:.1f} s', 'reported', seconds=one, batch=3, dt=dt))
        one = one_time((1, dt)); rows.append(row('time', f'20 s run alone, step {1000 * dt:g} ms', f'{one:.1f} s', 'reported', seconds=one, batch=1, dt=dt))
        with Pool(4) as q:
            for B in batches:
                s = float(np.mean(q.map(one_time, [(B, dt)] * 4, chunksize=1))); rows.append(row('time', f'batches of {B}, four processes, step {1000 * dt:g} ms, whole 20 s', f'{s:.2f} s per run in one process; {4 * 3600 / s:.0f} runs per hour', 'reported', seconds=s, per_hour=4 * 3600 / s, batch=B, dt=dt))
    save('timing', rows)


def stop_children():
    for q in CHILDREN:
        if q.poll() is None: subprocess.run(['taskkill', '/T', '/F', '/PID', str(q.pid)], stdout=subprocess.DEVNULL)


OLD_CHECKS = [f'V{i}' for i in range(1, 9)]; ALL = [f'W{i}' for i in range(1, 7)] + OLD_CHECKS + ['points', 'places', 'dips', 'side', 'timing', 'plots', 'report']
if __name__ == '__main__':
    import atexit; atexit.register(stop_children)
    words = sys.argv[1:]; todo = [x for a in words if a not in ('nosim', 'andes') for x in (OLD_CHECKS if a == 'W7' else [a])]; full = not todo; assert set(todo) <= set(ALL), f'unknown part, use {ALL}'; sim = 'nosim' not in words; before, t0, started = code(), time.time(), time.strftime('%Y-%m-%d %H:%M:%S')
    if full or any(k in todo for k in ('W2', 'W3', 'W5', 'W6', 'V5')): export_data.main(); before = code()
    if full:                                                                    # all in one: the Simulink runs and the long V3 work beside the other checks; the comparisons come after them; the computing times are measured alone, last
        done = matlab(' '.join(f"wc_checks('{k}');" for k in ('W2', 'W3', 'W5', 'W6', 'V5'))) if sim else False; WORKERS = 3; v3 = subprocess.Popen([sys.executable, '-X', 'utf8', str(HERE / 'run_checks.py'), 'V3']); CHILDREN.append(v3); sim = done; todo = ['W1', 'V1', 'V2', 'W4', 'V4', 'V8', 'V7', 'dips', 'points', 'places', 'side', 'W2', 'W3', 'W5', 'W6', 'V5', 'V6', 'timing', 'plots', 'report']
    stopped = []
    for k in todo:
        t = time.time()
        try:
            if full and k == 'V6': assert v3.wait() == 0, 'V3 stopped with an error'
            if k in ('W2', 'W3', 'W5', 'W6', 'V5'): globals()[k](sim)
            elif k == 'V7': V7('andes' in words)
            elif k in ('plots', 'report'): __import__(k).main()
            else: globals()[k]()
        except Exception: import traceback; traceback.print_exc(); stopped.append(k)           # the other parts go on; the old result of this part must not stay
        if k in stopped: (OUT / f'{k}.json').unlink(missing_ok=True); print(f'!!! {k} stopped with an error', flush=True)
        print(f'--- {k}: {time.time() - t:.0f} s', flush=True)
    if full:
        (OUT / 'full_run.json').write_text(json.dumps(dict(started=started, finished=time.strftime('%Y-%m-%d %H:%M:%S'), code_unchanged_during_run=before == code(), parts_stopped_with_an_error=stopped, files=before), indent=1)); print(f'full run {started}, {(time.time() - t0) / 60:.0f} minutes; files unchanged during the run: {before == code()}'); report.main()
    if stopped: sys.exit(f'stopped with an error: {stopped}')
