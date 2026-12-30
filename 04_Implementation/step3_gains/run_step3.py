"""Step 3: gain searches and the comparison that decides. Rules: 06_Documenttaion/renewable_plan.md, section 1 (committed before any search).
Run: python run_step3.py A B C D E   (stages; each saves its result and is skipped if already there)
 A best gain at every design point   B the one gain of every range and of the side case   C design points again from the one gains
 D best gain at every test point     E costs of all controllers, room, scheduling, side case, voltage-control test
STEP3_LIMIT=6 repeats everything with doubled gain limits (own result files)."""
import csv, json, os, pickle, sys, time
from multiprocessing import Pool
import numpy as np
import points as P, lq
sys.stdout.reconfigure(encoding='utf-8')
LIM = float(os.environ.get('STEP3_LIMIT', 3.0)); TAG = '' if LIM == 3 else f'_limit{LIM:g}'; SETS = list(P.RANGES) + ['side']


def save(name, obj): np.savez_compressed(P.OUT / f'{name}{TAG}.npz', blob=np.frombuffer(pickle.dumps(obj), dtype=np.uint8))
def load(name):
    f = P.OUT / f'{name}{TAG}.npz'; return pickle.loads(np.load(f)['blob'].tobytes()) if f.exists() else None
def nodes(s): return P.design(1.0, True) if s == 'side' else P.design(s)
def one_nodes(s): return P.side_design() if s == 'side' else P.design(s)
def centre(s): return P.key(.5, .5, 1.0, s == 'side')
def avg(A, s): return np.mean([A[k]['K'] for k in one_nodes(s) if A[k] is not None], 0)
def grid_gain(A, keys, lev, a, b, l): return None if any(A[k] is None for k in keys) else P.blend({k[:3]: A[k]['K'] for k in keys}, lev, a, b, l)
def rng_seed(*a): return np.random.SeedSequence([909, *a])


def point_task(job):
    """One per-point search. extra: named starting gains besides the standard ones (std)."""
    k, extra, seed, std = job; M = P.build(k)
    if M is None: return k, None
    shape = (5, len(M['sig'])); Z = np.zeros(shape); J0 = lq.cost(M, Z, False); Jl, Kl = lq.lqr(M)
    starts = dict(zero=Z, lqr=Kl, random=lq.random_gain([M], shape, 909)) if std else {}; starts.update(extra)
    r = lq.search([M], [1 / J0], starts, LIM, rng_seed(*seed)); z, s = lq.safety(M, r['K'])
    r.update(J0=J0, J=r['f'] * J0, Jlqr=Jl, damping=z, slowest=s, pss=lq.safety(M, Z), residual=M['residual']); return k, r


def one_task(job):
    """One starting gain of a one-gain search over the design points keys, weights 1 / (N x best cost)."""
    s, name, K0, keys, best, seed, mu = job; Ms = [P.build(k) for k in keys]; w = [1 / (len(keys) * b) for b in best]
    if isinstance(K0, str): K0 = lq.lqr(P.build(centre(s)))[1] if K0 == 'lqr' else lq.random_gain(Ms, (5, len(Ms[0]['sig'])), 909)
    K, f, n, rs = lq.run(Ms, w, K0, LIM, np.random.default_rng(rng_seed(*seed)), mu); raw = sum(wi * lq.cost(M, K, False) for M, wi in zip(Ms, w))
    return s, name, dict(K=K, f=raw, fpen=f, evals=n, restarts=rs, safe=all(lq.is_safe(M, K) for M in Ms))


def merge(old, new):
    """Keep the better of two results of the same search; results of all starts are kept for the agreement figure."""
    by = dict(old['by_start']); by.update(new['by_start']); b = dict(new if new['J'] < old['J'] else old); b['by_start'] = by; v = sorted(by.values())
    b['gap'] = (v[1] - v[0]) / v[0]; b['evals'] = old['evals'] + new['evals']; return b


def one_gain(pool, A, sets, starts_of, rnd):
    """One-gain searches for the given sets; starts run in parallel. Repeated with a penalty if the best breaks a safety limit at a design point."""
    out = {}; ev = {s: 0 for s in sets}
    for mu in (0.0, 10.0, 100.0, 1e3, 1e4, 1e5, 1e6):
        todo = [s for s in sets if s not in out]; jobs = []
        for s in todo:
            keys = [k for k in one_nodes(s) if A[k] is not None]; best = [A[k]['J'] for k in keys]
            for j, (name, K0) in enumerate(starts_of(s).items()): jobs.append((s, name, K0, keys, best, (2, rnd, SETS.index(s), j), mu))
        res = {}
        for s, name, r in pool.imap_unordered(one_task, jobs): res.setdefault(s, {})[name] = r; ev[s] += r['evals']
        for s in todo:
            if not res[s][min(res[s], key=lambda k: res[s][k]['fpen'])]['safe'] and mu < 1e6: starts_prev[s] = {k: r['K'] for k, r in res[s].items()}; continue
            use = {k: r for k, r in res[s].items() if r['safe']} or res[s]; b = min(use, key=lambda k: use[k]['f']); v = sorted(r['f'] for r in use.values())
            out[s] = dict(K=use[b]['K'], f=use[b]['f'], best=b, by_start={k: r['f'] for k, r in use.items()}, gap=(v[1] - v[0]) / v[0] if len(v) > 1 else float('nan'), restarts={k: r['restarts'] for k, r in res[s].items()},
                          safe=bool(use[b]['safe']), penalty=mu, evals=ev[s], at_limit=bool((abs(use[b]['K']) >= LIM * (1 - lq.BIND)).any()))
        if len(out) == len(sets): break
        starts_of = lambda s: starts_prev[s]
    return out


starts_prev = {}


def stage_A(pool):
    keys = sorted({k for s in SETS for k in nodes(s)}); t = time.time()
    A = dict(pool.imap_unordered(point_task, [(k, {}, (1, i), True) for i, k in enumerate(keys)])); save('A', A)
    sys.stdout.flush(); print(f'A: {len(A)} design points, {sum(v is None for v in A.values())} without a solution, {time.time() - t:.0f} s')


def stage_B(pool):
    A = load('A'); t = time.time()
    B = one_gain(pool, A, SETS, lambda s: dict(zero=0 * avg(A, s), lqr='lqr', random='random', average=avg(A, s)), 0)
    save('B', B); print(f'B: one gain of {len(B)} sets, {time.time() - t:.0f} s')


def stage_C(pool):
    """Design points again, starting from the one gains; if a best cost improves by more than 0.1 %, the one gain of that set is found again."""
    A, B = load('A'), load('B'); t = time.time(); log = []
    for rnd in range(1, 4):
        jobs = [(k, {f'one {s}': B[s]['K'] for s in SETS if k in nodes(s)}, (3, rnd, i), False) for i, k in enumerate(sorted(A)) if A[k] is not None]
        better = set()
        for k, r in pool.imap_unordered(point_task, jobs):
            if (A[k]['J'] - r['J']) / A[k]['J'] > lq.RESTART: better.add(k)
            A[k] = merge(A[k], r)
        again = [s for s in SETS if better & set(one_nodes(s))]; log.append(dict(round=rnd, improved=len(better), sets_again=[str(s) for s in again]))
        if not again: break
        B.update(one_gain(pool, A, again, lambda s: dict(previous=B[s]['K'], average=avg(A, s)), rnd))
    save('A2', A); save('B2', B); save('C_log', log); print(f'C: {log}, {time.time() - t:.0f} s')


def stage_D(pool):
    B = load('B2'); t = time.time(); jobs = [((s, i), k, {'one': B[s]['K']}) for s in P.RANGES for i, k in enumerate(P.test(s))] + [(('side', i), k, {'one': B['side']['K']}) for i, k in zip(P.SIDE, P.side_test())]
    ids = {(j[1], str(j[0][0])): j[0] for j in jobs}; res = pool.imap_unordered(point_task_d, [(k, e, (4, n), True, str(i[0])) for n, (i, k, e) in enumerate(jobs)])
    Dd = {ids[(k, s)]: r for (k, s), r in res}; save('D', Dd); print(f'D: {len(Dd)} test points, {sum(v is None for v in Dd.values())} without a solution, {time.time() - t:.0f} s')


def point_task_d(job):
    k, r = point_task(job[:4]); return (k, job[4]), r


def gains_at(s, i, A, B, Dd):
    """The five controllers at test point i of set s (main case)."""
    a, b, l = P.test(s)[i][:3]; g = dict(pss=0 * B[s]['K'], nominal=(A.get(P.key(0, 0, 1.0)) or {}).get('K'), one=B[s]['K'], scheduled=grid_gain(A, P.design(s), P.levels(s), a, b, l), best=Dd[(s, i)]['K'])
    return {n: K for n, K in g.items() if K is not None}


def judge(M, K):
    J = lq.cost(M, K, False); z, sl = lq.safety(M, K); return dict(J=J, damping=z, slowest=sl, safe=bool(np.isfinite(J) and z >= lq.ZETA and sl <= lq.SLOW))


def stage_E(pool):
    A, B, Dd = load('A2'), load('B2'), load('D'); R = {}; rows = []
    for s in P.RANGES:
        for i, k in enumerate(P.test(s)):
            if Dd[(s, i)] is None or not Dd[(s, i)]['safe']: rows.append(dict(set=s, point=f'T{i + 1:02d}', kept=False)); continue
            M = P.build(k); g = gains_at(s, i, A, B, Dd); j = {n: judge(M, K) for n, K in g.items()}; r = dict(set=s, point=f'T{i + 1:02d}', plant6_pct=100 * k[0], plant16_pct=100 * k[1], load_pct=100 * k[2], kept=True, J_pss=j['pss']['J'])
            for n in j: r[f'cost_{n}'] = j[n]['J'] / j['pss']['J']; r[f'safe_{n}'] = j[n]['safe']; r[f'damping_{n}'] = j[n]['damping']; r[f'slowest_{n}'] = j[n]['slowest']
            r.update(cost_lqr=Dd[(s, i)]['Jlqr'] / j['pss']['J'], room=1 - j['best']['J'] / j['one']['J'], left=1 - j['best']['J'] / j['scheduled']['J'] if 'scheduled' in j else np.nan, gap_best=Dd[(s, i)]['gap'], largest_entry=float(abs(g['best']).max())); rows.append(r)
        cen = [judge(M, K)['safe'] for k in P.centres(s) for M, K in [(P.build(k), grid_gain(A, P.design(s), P.levels(s), *k[:3]))] if M is not None and K is not None]
        R[str(s)] = dict(scheduled_safe_at_centres=f'{sum(cen)}/{len(cen)}')
    # side case
    names = P.build(P.key(.5, .5, 1.0))['names']; side_names = P.build(P.key(.5, .5, 1.0, True))['names']; col = [names.index(n) for n in side_names]; srows = []
    for i, k in zip(P.SIDE, P.side_test()):
        r = dict(point=f'S{i + 1:02d}', plant6_pct=100 * k[0], plant16_pct=100 * k[1], load_pct=100 * k[2], kept=Dd[('side', i)] is not None and Dd[('side', i)]['safe'])
        if not r['kept']: srows.append(r); continue
        M = P.build(k); g = {n + ' (main, unchanged)': K[:, col] for n, K in gains_at(1.0, i, A, B, Dd).items() if n != 'pss'} if Dd.get((1.0, i)) is not None else {}
        g.update(pss=np.zeros((5, len(col))), one=B['side']['K'], scheduled=grid_gain(A, P.design(1.0, True), P.levels(1.0), *k[:3]), best=Dd[('side', i)]['K']); g = {n: K for n, K in g.items() if K is not None}
        j = {n: judge(M, K) for n, K in g.items()}
        for n in j: r[f'cost_{n}'] = j[n]['J'] / j['pss']['J']; r[f'safe_{n}'] = j[n]['safe']
        r.update(room=1 - j['best']['J'] / j['one']['J'], left=1 - j['best']['J'] / j['scheduled']['J'] if 'scheduled' in j else np.nan, gap_best=Dd[('side', i)]['gap'], cost_lqr=Dd[('side', i)]['Jlqr'] / j['pss']['J']); srows.append(r)
    # found gains at the test points with voltage control (no new search)
    vrows = []
    for i, k in enumerate(P.test(1.0)):
        M = P.build(P.key(*k[:3], False, True))
        if M is None or Dd[(1.0, i)] is None: vrows.append(dict(point=f'T{i + 1:02d}', kept=False)); continue
        j = {n: judge(M, K) for n, K in gains_at(1.0, i, A, B, Dd).items()}; r = dict(point=f'T{i + 1:02d}', kept=True)
        for n in j: r[f'cost_{n}'] = j[n]['J'] / j['pss']['J']; r[f'safe_{n}'] = j[n]['safe']
        r.update(room=1 - j['best']['J'] / j['one']['J'], left=1 - j['best']['J'] / j['scheduled']['J'] if 'scheduled' in j else np.nan); vrows.append(r)
    for name, X in (('test_points', rows), ('side_points', srows), ('voltage_control_points', vrows)):
        keys = list(max(X, key=len)); f = open(P.OUT / f'{name}{TAG}.csv', 'w', newline='', encoding='utf-8'); w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(X); f.close()
    # summary
    def stats(X, ctrl):
        K = [r for r in X if r['kept']]; o = dict(points=len(X), kept=len(K), left_out=[r['point'] for r in X if not r['kept']], room_avg=float(np.mean([r['room'] for r in K])), room_median=float(np.median([r['room'] for r in K])), room_max=float(max(r['room'] for r in K)), room_max_point=max(K, key=lambda r: r['room'])['point'],
                                                 left_avg=float(np.mean([r['left'] for r in K])), left_max=float(max(r['left'] for r in K)), left_max_point=max(K, key=lambda r: r['left'])['point'], left_min=float(min(r['left'] for r in K)), room_min=float(min(r['room'] for r in K)), points_room_above_10pct=[r['point'] for r in K if r['room'] > .10])
        for n in ctrl:
            if all(f'cost_{n}' in r for r in K):
                c = np.array([r[f'cost_{n}'] for r in K]); o[f'cost_{n}'] = float(c[np.isfinite(c)].mean()) if np.isfinite(c).any() else None; o[f'unstable_{n}'] = [r['point'] for r, x in zip(K, c) if not np.isfinite(x)]; o[f'unsafe_{n}'] = [r['point'] for r in K if not r[f'safe_{n}']]
        return o
    ctrl = ['pss', 'nominal', 'one', 'scheduled', 'best']
    for s in P.RANGES: R[str(s)].update(stats([r for r in rows if r['set'] == s], ctrl), cost_lqr=float(np.mean([r['cost_lqr'] for r in rows if r['set'] == s and r['kept']])))
    R['side'] = stats(srows, sorted({c[5:] for r in srows for c in r if c.startswith('cost_') and c != 'cost_lqr'})); R['voltage_control'] = stats(vrows, ctrl)
    R['design_without_solution'] = [str(k) for k, v in A.items() if v is None]
    allr = {**{f'design {k}': v for k, v in A.items() if v}, **{f'one gain {k}': v for k, v in B.items()}, **{f'test {k}': v for k, v in Dd.items() if v}}
    gaps = np.array([v['gap'] for v in allr.values()]); fin = {k: v for k, v in allr.items() if np.isfinite(v['gap'])}; worst = max(fin, key=lambda k: fin[k]['gap'])
    R['searches'] = dict(number=len(allr), gap_median=float(np.nanmedian(gaps)), gap_max=float(np.nanmax(gaps)), gap_max_search=worst, above_1pct=[k for k, v in allr.items() if v['gap'] > lq.AGREE], above_0p1pct=len([k for k, v in allr.items() if v['gap'] > 1e-3]), no_second_safe_result=[k for k, v in allr.items() if not np.isfinite(v['gap'])], evaluations=int(sum(v['evals'] for v in allr.values())),
                         with_penalty=[k for k, v in allr.items() if v.get('penalty')], unsafe=[k for k, v in allr.items() if not v['safe']], at_limit=[k for k, v in allr.items() if v['at_limit']], largest_entry=float(max(abs(v['K']).max() for v in allr.values())),
                         restarts_max=int(max(max(v['restarts'].values()) for v in allr.values() if 'restarts' in v)), design_rounds=load('C_log'))
    R['limit'] = LIM; R['shift_left_in_A'] = float(max(P.build(k)['shift'] for k in P.test(1.0)[:3])); (P.OUT / f'summary{TAG}.json').write_text(json.dumps(R, indent=1), encoding='utf-8')
    save('gains', dict(design=A, one=B, test=Dd, signal_names=names, side_signal_names=side_names, units='rows: exciter inputs of buses 30, 31, 32, 33, 38 (p.u.); columns: speeds (rad/s) then angle differences to bus 39 (rad)'))
    for s in list(map(str, P.RANGES)) + ['side', 'voltage_control']:
        q = R[s]; print(f"{s:>16}: kept {q['kept']}/{q['points']} | room avg {100 * q['room_avg']:.2f} %, max {100 * q['room_max']:.2f} % ({q['room_max_point']}) | left by scheduling avg {100 * q['left_avg']:.2f} %, max {100 * q['left_max']:.2f} % | costs " + ', '.join(f"{k[5:]} {v:.4f}" for k, v in q.items() if k.startswith('cost_') and v is not None) + ' | unsafe: ' + (', '.join(f"{k[7:]} {len(v)}" for k, v in q.items() if k.startswith('unsafe_') and v) or 'none') + ' | unstable: ' + (', '.join(f"{k[9:]} {len(v)}" for k, v in q.items() if k.startswith('unstable_') and v) or 'none'))
    q = R['searches']; print(f"searches: {q['number']}, gap between the two lowest results: median {100 * q['gap_median']:.4f} %, largest {100 * q['gap_max']:.4f} % ({q['gap_max_search']}), above 1 %: {q['above_1pct']}, without a second safe result: {q['no_second_safe_result']} | at a gain limit: {q['at_limit']} | largest entry {q['largest_entry']:.3f} | with penalty: {q['with_penalty']} | unsafe: {q['unsafe']}")


if __name__ == '__main__':
    with Pool(4) as pool:
        for st in sys.argv[1:]:
            done = dict(A='A', B='B', C='B2', D='D').get(st)
            if done and load(done) is not None: print(st, 'already done'); continue
            globals()['stage_' + st](pool)
