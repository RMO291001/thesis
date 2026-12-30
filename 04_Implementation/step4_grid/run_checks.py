"""Checks M1 to M6 of brief B-003. Definitions: 06_Documenttaion/pss_drl_plan.md, section 2. One command reruns everything:
    python 04_Implementation/step4_grid/run_checks.py
Single parts: python run_checks.py M1 | modes | M2 | M3 | M4 | M5 | forced | extra | timing | report      (M5 needs ANDES 2.0.0 in C:/Users/ribbi/andes-env)"""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('OMP_NUM_THREADS', '1')
import hashlib, json, subprocess, sys, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from scipy.io import loadmat
from scipy.optimize import linear_sum_assignment
import grid4 as N, measure as S
sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent; OUT = HERE / 'results'; OUT.mkdir(exist_ok=True); ANDES = Path(os.environ.get('ANDES_PYTHON', 'C:/Users/ribbi/andes-env/Scripts/python.exe'))
LOSS, HALF, DIP = dict(kind='loss', plant=0, share=1.0, t=1.0), dict(kind='loss', plant=0, share=.5, t=1.0), dict(kind='dip', plant=1, volt=.5, length=.15, t=1.0); EVENTS = {'a': LOSS, 'b': HALF, 'c': DIP}
SETA = dict(N.FULL, governor=N.GOV_A)
save = lambda name, d: (OUT / f'{name}.json').write_text(json.dumps(d, indent=1), encoding='utf-8')


def code():
    """SHA-256 of every code file this model uses, so that results can be tied to the code that made them."""
    files = sorted(HERE.glob('*.py')) + [HERE.parent / 'step2_points/grid.py', HERE.parent / 'step1_rebuild/model39.py']; return {f'{f.parent.name}/{f.name}': hashlib.sha256(f.read_bytes()).hexdigest() for f in files}


def limits(r, i):
    """Extremes of one run (check M6), and how long it was at a limit is seen from them."""
    e = r['ext']; return dict(Efd=e['Efd'][i].tolist(), pss=e['pss'][i].tolist(), valve=e['valve'][i].tolist(), current=float(e['current'][i]))


def job(a):
    """One batch of runs: (labels, runs, options, seconds, step). Returns a small summary per run and the time used."""
    labels, runs, opt, tend, dt, keep = a; t0 = time.time(); g = N.Grid(runs, opt); r = g.run(tend, dt); used = time.time() - t0; res = []
    for i, l in enumerate(labels):
        e = r['ext']; f = r['f'][i]; last, move = S.settled(r['t'], f); W = g.on[i] * g.H * g.size; sp = r['X'][i][:, N.IX['speed']] / 2 / np.pi; ev = runs[i][1]; V = abs(r['V'][i][:, 10:]); pl = r['plant_power'][i].real
        d = dict(run=l, lowest=60 + float(e['low'][i]), lowest_one=60 + float(e['low_one'][i]), largest_change_one=float(max(abs(e['low_one'][i]), abs(e['high_one'][i]))), largest_angle_deg=float(np.degrees(e['spread'][i])), largest_angle_change_deg=float(np.degrees(e['spread_change'][i])), sync_lost_s=None if np.isnan(e['sync'][i]) else float(e['sync'][i]),
                 settled=60 + last, still_moving=move, Pe_rise=float((r['Pe'][i][-1] * g.size).sum() - (r['Pe'][i][0] * g.size).sum()), plant_start=pl[0].tolist(), plant_end=pl[-1].tolist(), valve_start_max=float(g.Pref[i].max()), lowest_plant_voltage=V.min(0).tolist(),
                 pll_speed_max=float(abs(r['pll_speed'][i]).max()), shunt=float(g.shunt[i]), R=opt['governor']['R'] if opt['governor'] else None, rating=(g.on[i] * g.size).tolist(), D=g.D.tolist(), limits=limits(r, i), seconds=used / len(labels), batch=len(labels), step=dt, tend=tend)
        if ev: d['swing_hz'], d['swing_peaks'], d['swing_at_edge'] = S.swing_frequency(r['t'], sp, W, ev['t'])
        res.append(d)
    if keep and keep.startswith(('M3', 'M4_1ms')): np.savez_compressed(OUT / f'{keep}.npz', labels=np.array(labels), t=r['t'][::5], f=r['f'][:, ::5], speed_hz=(r['X'][:, ::5, N.IX['speed']] / 2 / np.pi).astype(np.float32), angle=r['X'][:, ::5, N.IX['angle']].astype(np.float32), valve=r['X'][:, ::5, N.IX['valve']].astype(np.float32), Pe_total=(r['Pe'][:, ::5] * g.size).sum(2), on=g.on, weight=g.on * g.H * g.size)
    elif keep: np.savez_compressed(OUT / f'{keep}.npz', labels=np.array(labels), t=r['t'], X=r['X'].astype(np.float32), V=r['V'].astype(np.complex64), f=r['f'], Pe=r['Pe'].astype(np.float32), Pm=r['Pm'].astype(np.float32), pss=r['pss'].astype(np.float32), plant_power=r['plant_power'].astype(np.complex64), on=g.on, weight=g.on * g.H * g.size)
    return res


def batches(cases, opt, tend, dt, keep=None, size=4):
    """Split labelled cases into batches; a large batch costs little more time than a small one."""
    return [([c[0] for c in cases[i:i + size]], [c[1] for c in cases[i:i + size]], opt, tend, dt, f'{keep}_{i // size}' if keep else None) for i in range(0, len(cases), size)]


def M1():
    ref = loadmat(HERE.parent / 'step2_points/results/points.mat', simplify_cells=True)['points']; out = []
    for p in ('T09', 'T12', 'T30'):
        for mode in 'QV':
            pt = N.point(p, mode); A, names = N.Grid([(pt, None)], N.OFF).linear(); m = N.G.model(N._d, N.power_flow(pt)); B = ref[p]['A'] if mode == 'Q' else m['A']
            a, b = np.linalg.eigvals(A), np.linalg.eigvals(B); c = abs(a[:, None] - b[None, :]); i, j = linear_sum_assignment(c) if len(a) == len(b) else ([], []); gap = c[i, j]; rel = gap / abs(b[j]); ok = len(a) == len(b) and bool(np.all((rel <= .01) | (gap <= .001)))
            same = bool(sorted(names) == sorted(m['names'])); entry = float(abs(A[np.ix_([names.index(n) for n in m['names']], [names.index(n) for n in m['names']])] - B).max()) if same else None
            out.append(dict(point=p, mode=mode, states=len(a), states_ref=len(b), same_state_names=same, worst_rel_pct_of_those_above_0_1=float(100 * rel[abs(b[j]) > .1].max()), largest_gap=float(gap.max()), largest_gap_near_zero=float(gap[abs(b[j]) <= .1].max()) if (abs(b[j]) <= .1).any() else 0.0, largest_matrix_entry_gap=entry, passed=ok)); print('M1', out[-1])
    save('M1', out)


def modes():
    """Eigenvalues of the full model (all parts on) at rest; reported beside M1 to M6."""
    out = []
    for p in ('T09', 'T12', 'T30', 'S09', 'S12'):
        for mode in 'QV':
            A, names = N.Grid([(N.point(p, mode), None)], N.FULL).linear(); e = np.linalg.eigvals(A); e = e[np.argsort(-e.real)]; z = -e.real / np.maximum(abs(e), 1e-12); osc = [(round(float(x.real), 4), round(float(x.imag / 2 / np.pi), 4), round(float(100 * d), 2)) for x, d in zip(e, z) if x.imag > .1]
            out.append(dict(point=p, mode=mode, states=len(e), largest_real_parts=[round(float(x.real), 6) for x in e[:6]], unstable=int((e.real > 1e-6).sum()), least_damped=sorted(osc, key=lambda c: c[2])[:4])); print('modes', out[-1])
    save('modes', out)


def forced():
    """Code test of M6: all generators start 4 Hz too fast or too slow, with the largest extra commands. Not an event of the grid."""
    c = [(f'{p} {m} {sign:+d}', (N.point(p, m), None), sign) for p in ('T09', 'S09') for m in 'QV' for sign in (1, -1)]; g = N.Grid([x[1] for x in c], N.FULL); sg = np.array([x[2] for x in c])[:, None]; X = g.x0.copy(); X[:, N.IX['speed']] += 8 * np.pi * sg * g.on
    r = g.run(3.0, .002, signal=lambda t, X, V: (np.where(t < 1.5, 1.0, -1.0) * sg * np.ones((len(sg), 10)), np.where(t < 1.5, 9.0, -9.0) * sg * np.ones((len(sg), 2))), start=X); save('forced', [dict(run=x[0], limits=limits(r, i)) for i, x in enumerate(c)]); print('forced limits:', len(c), 'runs')


def jobs(stage):
    J = []; P = N.point
    if stage == 'M2':
        c = [(f'{p} {m}', (P(p, m), None)) for p in ('T09', 'T12', 'T30', 'S09', 'S12') for m in 'QV']; J = batches(c, N.FULL, 20, .002, 'M2', 10)
    if stage == 'M3':
        c = [(f'{p} {m} {e}', (P(p, m), EVENTS[e])) for e in 'ab' for p in ('T09', 'S09', 'T12', 'S12') for m in 'QV']; J = batches(c, N.FULL, 120, .002, 'M3', 16)
        d = [(f'{p} Q a | D = 0', (P(p, 'Q'), LOSS)) for p in ('T09', 'S09', 'T12', 'S12')]; J += batches(d, dict(N.FULL, D39=0.0), 120, .002, 'M3_D0', 8)
    if stage == 'extra':
        c = [(f'{p} Q a', (P(p, 'Q'), LOSS)) for p in ('T09', 'S09')]
        J = [([l + n for l, _ in c], [x for _, x in c], o, T, .002, None) for n, o, T in ((' | governor set A', SETA, 60), (' | no governors', dict(N.FULL, governor=None), 20), (' | loop 60, 200', dict(N.FULL, pll=(60., 200.)), 20), (' | loop 20, 400', dict(N.FULL, pll=(20., 400.)), 20), (' | active current first', dict(N.FULL, reactive_first=False), 20))]
        d = [(f'{p} {m} c', (P(p, m), DIP)) for p in ('T09', 'S09') for m in 'QV']; J += [([l + n for l, _ in d], [x for _, x in d], o, 20, .002, None) for n, o in ((' | loop 60, 200', dict(N.FULL, pll=(60., 200.))), (' | loop 20, 400', dict(N.FULL, pll=(20., 400.))), (' | active current first', dict(N.FULL, reactive_first=False)))]
    if stage == 'M4':
        c = [(f'{p} {m} {e}', (P(p, m), EVENTS[e])) for e in 'abc' for p in ('T09', 'S09') for m in 'QV']; J = batches(c, N.FULL, 20, .001, 'M4_1ms', 12) + batches(c, N.FULL, 20, .002, 'M4', 12)
    if stage == 'M5': J = [([f'{p} Q a' for p in ('T09', 'S09')], [(P(p, 'Q'), LOSS) for p in ('T09', 'S09')], o, 60, .002, k) for o, k in ((N.FULL, 'M5_loop'), (dict(N.FULL, pll=None), 'M5_noloop'))]
    return J


def runs(stages):
    """All time runs of the named checks in one pool of four processes, longest first."""
    t0 = time.time(); J = [(s, j) for s in stages for j in jobs(s)]; order = sorted(range(len(J)), key=lambda i: -J[i][1][3] / J[i][1][4])
    with Pool(4) as pool: R = dict(zip(order, pool.map(job, [J[i][1] for i in order], chunksize=1)))
    for s in stages: save(s if s != 'M5' else 'M5_ours', [x for i in range(len(J)) if J[i][0] == s for x in R[i]])
    print(f"{', '.join(stages)}: {sum(len(r) for r in R.values())} runs, {time.time() - t0:.0f} s")


def one_time(a):
    B, n = a; g = N.Grid([(N.point('T09', 'Q'), LOSS)] * B, N.FULL); t = time.time(); g.run(n * .002); return (time.time() - t) / n * 10000 / B


def timing():
    """Computing time of one 20 s run at 2 ms: alone, and in batches with four processes busy."""
    out = {'one run alone (s)': one_time((1, 1000))}
    with Pool(4) as pool:
        for B, n in ((16, 500), (64, 300), (256, 100)): s = float(np.mean(pool.map(one_time, [(B, n)] * 4, chunksize=1))); out[f'batch of {B}, per run in one process (s)'] = s; out[f'batch of {B}, runs per hour with four processes'] = 4 * 3600 / s
    save('timing', out); print(json.dumps(out, indent=1))


def andes():
    """The same grid in ANDES (own environment, own settings folder, so that nothing outside is changed)."""
    env = dict(os.environ); home = ANDES.parents[1] / 'thesis_home'; home.mkdir(exist_ok=True); env.update(HOME=str(home), USERPROFILE=str(home)); subprocess.run([sys.executable, str(HERE / 'andes_data.py')], check=True)
    subprocess.run([str(ANDES), str(HERE / 'andes_check.py'), 'prepare'], env=env, check=True)
    P = [subprocess.Popen([str(ANDES), str(HERE / 'andes_check.py'), *a], env=env, stdout=open(OUT / f'andes_{a[0]}{len(a)}.txt', 'w', encoding='utf-8'), stderr=subprocess.STDOUT) for a in (('T09',), ('S09',), ('T09', '12', '0.005'), ('S09', '12', '0.005'))]; print('ANDES exit codes', [p.wait() for p in P])
    P = [subprocess.Popen([str(ANDES), str(HERE / 'andes_check.py'), p, 'dip'], env=env, stdout=open(OUT / f'andes_{p}_dip.txt', 'w', encoding='utf-8'), stderr=subprocess.STDOUT) for p in ('T09', 'S09')]; print('ANDES exit codes, voltage dip (reported only)', [p.wait() for p in P]); import dip_compare; dip_compare.main()


if __name__ == '__main__':
    before, started = code(), time.strftime('%Y-%m-%d %H:%M:%S'); todo = sys.argv[1:] or ['M1', 'modes', 'forced', 'M2', 'M3', 'M4', 'M5', 'extra', 'timing', 'report']; sim = [s for s in todo if s in ('M2', 'M3', 'M4', 'M5', 'extra')]
    for s in todo:
        if s in ('M1', 'modes', 'forced', 'timing'): dict(M1=M1, modes=modes, forced=forced, timing=timing)[s]()
        elif s == 'report': import report; report.main()
        elif s == sim[0]:
            runs(sim)
            if 'M5' in sim: andes()
    if not sys.argv[1:]:
        import plots, observe; plots.main(); observe.main(); same = before == code(); save('code_sha256', dict(started=started, finished=time.strftime('%Y-%m-%d %H:%M:%S'), code_unchanged_during_run=same, files=before)); print('full run', started, 'to', time.strftime('%H:%M:%S'), '- code unchanged during the run:', same)
