"""Step 1: build every version and reading, compare with neData.mat (rules in README.md), save models and tables.
Run from anywhere: python 04_Implementation/step1_rebuild/run_step1.py"""
import json, sys
from datetime import datetime
import numpy as np
from scipy.io import loadmat, savemat
from scipy.linalg import expm
from scipy.optimize import linear_sum_assignment
import model39 as M
sys.stdout.reconfigure(encoding='utf-8')
OUT = M.Path(__file__).resolve().parent / 'results'; OUT.mkdir(exist_ok=True)
full = lambda x: np.asarray(x.toarray() if hasattr(x, 'toarray') else x, float)
R = loadmat(M.ROOT / '05_Thesis_Knowledge/Paper2_data/neData.mat'); AR, B1R, B2R = (full(R[k]) for k in ('A', 'B1', 'B2'))
TAB = [(-.6347, 3.7672, .16614, .59956, {10}, set(range(1, 10))), (-.7738, 6.7684, .11358, 1.0772, {1, 8}, {2, 3, 4, 5, 6, 7, 9, 10}),
       (-1.1310, 5.7304, .19364, .91202, {1, 2, 3, 8, 9}, {4, 5, 6, 7}), (-1.1467, 5.9095, .19049, .94052, {4, 5, 6, 7, 9}, {2, 3}),
       (-1.5219, 5.8923, .25009, .93778, {4, 5}, {6, 7})]
SPEED = np.array([1, 8, 16, 24, 32, 40, 48, 56, 64, 72])                    # 0-based, same order in both models


def modes(A):
    """The five published modes, rules of check_modes.py."""
    w, V = np.linalg.eig(A); rows = []
    for re_, im, z, f, g1, g2 in TAB:
        i = np.argmin(abs(w - complex(re_, im))); e = w[i]; gap = max(abs(e.real - re_), abs(e.imag - im))
        zc, fc = -e.real / abs(e), e.imag / 2 / np.pi; s = V[SPEED, i]; a = s / s[np.argmax(abs(s))]
        side = {g: a[g - 1].real > 0 for g in range(1, 11)}; maj = lambda G: sum(side[g] for g in G) > len(G) / 2
        p3 = all(side[g] == maj(G) for G in (g1, g2) for g in G) and maj(g1) != maj(g2)
        ok = gap <= 1.01e-4 and abs(zc - z) <= 1.5e-5 and abs(fc - f) <= (1.5e-4 if f > 1 else 1.5e-5) and p3
        rows.append(dict(published=[re_, im], found=[round(float(e.real), 5), round(float(e.imag), 5)], gap=float(gap), groups=bool(p3), ok=bool(ok)))
    return rows


def eigen(A):
    """All 75 eigenvalues, paired by smallest total distance."""
    a, b = np.linalg.eigvals(A), np.linalg.eigvals(AR)
    if len(a) != len(b): return None
    i, j = linear_sum_assignment(abs(b[:, None] - a[None, :])); gap = abs(b[i] - a[j]); near = abs(b[i]) < 0.1
    rel = gap / np.maximum(abs(b[i]), 1e-300); ok = np.where(near, gap <= 1e-3, rel <= 0.01); k = np.argmax(np.where(near, 0, rel))
    return dict(passed=int(ok.sum()), n_near_zero=int(near.sum()), worst_near_zero_gap=float(gap[near].max()) if near.any() else 0.0,
                worst_rel_pct=float(100 * rel[k]), worst_at=[round(float(b[i][k].real), 4), round(float(b[i][k].imag), 4)], worst_abs_gap=float(gap.max()))


def matrices(m):
    """Largest entry differences after rescaling the rebuilt states (README). Reported only."""
    s = np.ones(len(m['names']))
    for g in range(10):
        s[m['idx']['Eqp', g]] = (m['xd'][g] - m['xl'][g]) / (m['xd'][g] - m['xdp'][g])
        if m['has_q'][g]: s[m['idx']['Edp', g]] = -(m['xq'][g] - m['xl'][g]) / (m['xq'][g] - m['xqp'][g])
        if g < 9: s[m['idx']['Efd', g]] = 1 / m['KA'][g]
    As, Bs = m['A'] * s[:, None] / s[None, :], m['B2'] * s[:, None]; out = {}
    for nm, X, Y in (('A', As, AR), ('B1', Bs, B1R), ('B2', Bs, B2R)):
        d = abs(X - Y); i = np.unravel_index(d.argmax(), d.shape); big = abs(Y) > 1e-3 * abs(Y).max()
        out[nm] = dict(largest_abs=float(d.max()), at=[m['names'][i[0]], m['names'][i[1]] if nm == 'A' else f'input {i[1] + 1}'],
                       rebuilt=float(X[i]), reference=float(Y[i]), size_of_largest_entry=float(abs(Y).max()),
                       largest_rel_pct_of_entries_above_0p1pct=float(100 * (d[big] / abs(Y[big])).max()), frobenius_rel_pct=float(100 * np.linalg.norm(X - Y) / np.linalg.norm(Y)))
    return out, As, Bs


def transfer(m):
    """Input to speeds and angle differences at five frequencies. Independent of how states are scaled, so it tests the gain and the control input together."""
    C = np.zeros((19, 75)); C[np.arange(10), SPEED] = 1; C[np.arange(10, 19), SPEED[:9] - 1] = 1; C[10:, SPEED[9] - 1] = -1; g = []
    for w in (.5, 2, 6, 20, 60):
        X, Y = C @ np.linalg.solve(1j * w * np.eye(75) - m['A'], m['B2']), C @ np.linalg.solve(1j * w * np.eye(75) - AR, B2R); g.append(float(np.linalg.norm(X - Y) / np.linalg.norm(Y)))
    return dict(rad_per_s=[.5, 2, 6, 20, 60], rel_gap=g, worst=max(g))


def response(A):
    """PSS alone from the Phase 1 start (speeds of generators 1-10, Hz), 0-20 s, 0.02 s steps: largest differences from neData.mat."""
    f0 = loadmat(M.ROOT / '04_Implementation/phase1_pss_baseline/results/reference_curves.mat')['f6'][:, 0]
    x0 = np.zeros(75); x0[SPEED] = 2 * np.pi * f0; X, Y, P, Q = x0, x0, expm(A * .02), expm(AR * .02); dw = da = hw = ha = 0.0
    for _ in range(1000):
        X, Y = P @ X, Q @ Y; w, v = X[SPEED] / 2 / np.pi, Y[SPEED] / 2 / np.pi
        a, b = X[SPEED[:9] - 1] - X[SPEED[9] - 1], Y[SPEED[:9] - 1] - Y[SPEED[9] - 1]
        dw, da, hw, ha = max(dw, abs(w - v).max()), max(da, abs(a - b).max()), max(hw, abs(v).max()), max(ha, abs(b).max())
    return dict(speed_gap_Hz=float(dw), speed_peak_Hz=float(hw), angle_gap_rad=float(da), angle_peak_rad=float(ha))


def case(tag, d, div, reading='first', pf_opt={}, mod_opt={}):
    pf = M.power_flow(d, div, **pf_opt); r = dict(tag=tag, reading=reading, load_div=div, power_flow_ok=pf['ok'])
    if not pf['ok']: r['verdict'] = 'no power-flow solution'; return r, None
    m = M.build(d, pf, **mod_opt); b = d['bus']; dv = abs(pf['V']) - b[:, 1]
    da = np.degrees(np.angle(pf['V'] * np.exp(-1j * np.radians(b[:, 2])))); da -= da[38]; k = abs(dv).argmax()
    r['voltages'] = dict(largest_gap_pu=float(abs(dv).max()), at_bus=int(k + 1), rms_gap_pu=float(np.sqrt((dv ** 2).mean())), lowest_pu=float(abs(pf['V']).min()),
                         largest_angle_gap_deg=float(abs(da).max()), outside_reactive_limits=pf['outside_q_limits'])
    r['states'] = len(m['names']); r['start_residual'] = m['residual']; r['modes'] = modes(m['A']); r['modes_ok'] = sum(q['ok'] for q in r['modes'])
    r['eig'] = eigen(m['A']); r['matrices'], As, Bs = matrices(m); r['response'] = response(m['A']); r['transfer'] = transfer(m)
    r['verdict'] = 'PASS' if r['modes_ok'] == 5 and r['eig']['passed'] == 75 else 'FAIL'
    savemat(OUT / f'model_{tag}.mat', dict(A=m['A'], B1=m['B1'], B2=m['B2'], A_flux=As, B2_flux=Bs, state_names=np.array(m['names'], object), V=pf['V'], S_gen=pf['Sg'],
            units='angle rad (electrical), speed rad/s, Eqp Edp Efd p.u. on the machine base, PSS states p.u.; input p.u. at the exciter summing point; A_flux and B2_flux: rescaled states, README',
            source='neDataPST.m, model39.py', created=datetime.now().isoformat(timespec='seconds')), do_compression=True)
    return r, m


def show(r):
    if 'eig' not in r: print(f"{r['tag']}: {r['verdict']}"); return
    e, v, x = r['eig'], r['voltages'], r['response']
    print(f"\n{r['tag']} | reading: {r['reading']} | loads / {r['load_div']:g} -> {r['verdict']}")
    print(f"  modes {r['modes_ok']}/5 | " + ' | '.join(f"{q['found'][0]:.4f} +/- j{q['found'][1]:.4f} (gap {q['gap']:.5f})" for q in r['modes']))
    print(f"  eigenvalues {e['passed']}/75 | worst {e['worst_rel_pct']:.4g} % at {e['worst_at']} | near zero: {e['n_near_zero']}, worst gap {e['worst_near_zero_gap']:.2g}")
    for k, q in r['matrices'].items(): print(f"  {k}: largest gap {q['largest_abs']:.4g} at {q['at']} ({q['rebuilt']:.5g} against {q['reference']:.5g}; largest entry {q['size_of_largest_entry']:.4g}) | overall {q['frobenius_rel_pct']:.3g} %")
    print(f"  input to speeds and angle differences, 0.5 to 60 rad/s: worst relative gap {r['transfer']['worst']:.2g} (the B gaps above cannot see the exciter gain, this can)")
    print(f"  response: speed gap {x['speed_gap_Hz']:.2g} of {x['speed_peak_Hz']:.3g} Hz | angle gap {x['angle_gap_rad']:.2g} of {x['angle_peak_rad']:.3g} rad")
    print(f"  voltages: largest gap {v['largest_gap_pu']:.4f} at bus {v['at_bus']}, rms {v['rms_gap_pu']:.4f}, angle {v['largest_angle_gap_deg']:.2f} deg, lowest {v['lowest_pu']:.3f}")


# (tag, load divisor, reading in words, power-flow options, model options)
FIRST = 'first reading (README)'
CASES = [('printed', 1, FIRST, {}, {}), ('tenth', 10, FIRST, {}, {})]
# Run after the first reading had passed, only to see whether the comparison can tell readings apart. Never used to choose.
WHY = {'gain1': ('exciter gain 1 instead of 200', 'the impression in an earlier version of the plan that neData.mat does not follow the gain', {}, dict(exc_gain=1.0)),
       'xqp': ("x'q set equal to x'd for every machine with a q-axis winding", "switched-off option in PST's mac_tra.m", {}, dict(stator='xqp_eq_xdp')),
       'bus29': ('bus 29 as an ordinary load bus', 'it has no generator, although its type in the file is 2', dict(bus29_pv=False), {}),
       'tap': ('transformer tap on the second bus of the line row', 'the other common convention', dict(tap_on='to'), {})}
CASES += [(f'{v}_{k}', q, why, po, mo) for k, (why, _, po, mo) in WHY.items() for v, q in (('printed', 1), ('tenth', 10))]


def table(res):
    """results/readings.md: every reading tried, including those that fail."""
    o = ['# Every reading tried', '', '_Written by `run_step1.py`. The first two rows were fixed before the first comparison; the others were run afterwards to test the comparison, not to choose a reading._', '',
         '| Run | Reactive loads at buses 7 and 16 | Reading | Reason or source | Modes | Eigenvalues | Largest gap | Result |', '|---|---|---|---|---|---|---|---|']
    for r in res:
        src = 'README, table of the first reading' if r['reading'] == FIRST else next(v[1] for v in WHY.values() if v[0] == r['reading'])
        q = (f"{r['modes_ok']}/5 | {r['eig']['passed']}/75 | {r['eig']['worst_rel_pct']:.2g} %") if 'eig' in r else '- | - | -'
        o.append(f"| {r['tag']} | {'as printed' if r['load_div'] == 1 else 'divided by ten'} | {r['reading']} | {src} | {q} | {r['verdict']} |")
    (OUT / 'readings.md').write_text('\n'.join(o) + '\n', encoding='utf-8')

if __name__ == '__main__':
    d = M.read_data(); res = []
    for tag, div, why, po, mo in CASES:
        r, _ = case(tag, d, div, why, po, mo); res.append(r); show(r)
    table(res)
    (OUT / 'step1_results.json').write_text(json.dumps(res, indent=1), encoding='utf-8')
