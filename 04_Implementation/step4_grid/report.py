"""Reads the saved results of run_checks.py and applies the pass marks of brief B-003, section 6. Writes results/checks.json and results/checks.txt."""
import json
import numpy as np
import grid4 as N, measure as S
OUT = N.HERE / 'results'; J = lambda n: json.loads((OUT / f'{n}.json').read_text(encoding='utf-8')) if (OUT / f'{n}.json').exists() else None; TOL = 1e-6


def main():
    L, V = [], {}; say = lambda s='': (L.append(s), print(s)); ok = lambda b: 'PASS' if b else 'FAIL'; o = N.FULL
    m = J('M1')
    if m:
        V['M1'] = all(x['passed'] for x in m); say(f"M1 {ok(V['M1'])}: new parts off against step 2 (limit 1 % or 0.001 per second)")
        for x in m: say(f"   {x['point']} {x['mode']}: {x['states']} against {x['states_ref']} eigenvalues, largest gap {x['largest_gap']:.2e} per second, {x['worst_rel_pct_of_those_above_0_1']:.2e} % for those above 0.1; near zero {x['largest_gap_near_zero']:.2e} per second {ok(x['passed'])}")
    m = J('M2')
    if m: V['M2'] = all(x['largest_change_one'] < .001 for x in m); say(f"M2 {ok(V['M2'])}: no event, 20 s, largest change of any generator (limit 0.001 Hz): " + ', '.join(f"{x['run']} {x['largest_change_one']:.1e}" for x in m))
    m = J('M3')
    if m:
        rows = []
        for x in m:
            rate, D = np.array(x['rating']), np.array(x['D']); f = S.droop(x['Pe_rise'], x['R'], rate, D); lost = sum(a - b for a, b in zip(x['plant_start'], x['plant_end'])); at = x['limits']['valve'][1] >= o['governor']['VMAX'] - TOL; dev = x['settled'] - 60
            rows.append(dict(run=x['run'], settled_change=dev, formula=f, gap_pct=100 * (dev / f - 1), imbalance_MW=100 * x['Pe_rise'], lost_solar_MW=100 * lost, formula_with_lost_solar=S.droop(lost, x['R'], rate, D), formula_without_D=S.droop(x['Pe_rise'], x['R'], rate, 0 * D), governor_at_limit=bool(at), still_moving=x['still_moving'], sync_lost=x['sync_lost_s'], zero_D=x['D'][9] == 0))
        use = [r for r in rows if not r['governor_at_limit'] and r['still_moving'] < 1e-4 and r['sync_lost'] is None]; V['M3'] = any(r['zero_D'] for r in use) and any(not r['zero_D'] for r in use) and all(abs(r['gap_pct']) < 5 for r in use); say(f"M3 {ok(V['M3'])}: settled frequency against the droop formula (limit 5 %); {len(use)} of {len(rows)} runs count")
        for r in rows: say(f"   {r['run']}: {r['settled_change']:+.4f} Hz, formula {r['formula']:+.4f} ({r['gap_pct']:+.2f} %); imbalance {r['imbalance_MW']:.0f} MW, solar lost {r['lost_solar_MW']:.0f} MW (formula with it {r['formula_with_lost_solar']:+.4f}); without the damping of bus 39 {r['formula_without_D']:+.4f}; governor at limit {r['governor_at_limit']}; moves {r['still_moving']:.1e} Hz in the last 5 s")
        V['M3_rows'] = rows
    m = J('M4')
    if m:
        A = {(x['run'], x['step']): x for x in m}; rows = [(k, 1000 * abs(A[k, .002]['lowest'] - A[k, .001]['lowest']), 100 * abs(A[k, .002]['largest_angle_deg'] / A[k, .001]['largest_angle_deg'] - 1), 100 * abs(A[k, .002]['largest_angle_change_deg'] / A[k, .001]['largest_angle_change_deg'] - 1), A[k, .002], A[k, .001]) for k in sorted({x['run'] for x in m}, key=lambda s: (s[-1], s))]
        V['M4'] = all(a < 5 and b < 1 and c < 1 and x['sync_lost_s'] is None and y['sync_lost_s'] is None for _, a, b, c, x, y in rows); say(f"M4 {ok(V['M4'])}: 2 ms against 1 ms (limits 0.005 Hz and 1 %)")
        for k, a, b, c, x, y in rows: say(f"   {k}: lowest frequency {x['lowest']:.4f} Hz, change {a / 1000:.1e} Hz; largest angle difference {x['largest_angle_deg']:.2f} deg, change {b:.1e} %; its largest move from the start {x['largest_angle_change_deg']:.2f} deg, change {c:.1e} %; lowest single generator {x['lowest_one']:.4f} Hz; lowest plant voltages {x['lowest_plant_voltage'][0]:.3f}, {x['lowest_plant_voltage'][1]:.3f}; loss of synchronism {x['sync_lost_s']} / {y['sync_lost_s']}")
    ours = J('M5_ours')
    if ours and (OUT / 'andes_T09.npz').exists() and (OUT / 'andes_S09.npz').exists():
        rows = []
        for p in ('T09', 'S09'):
            z = np.load(OUT / f'andes_{p}.npz'); t = z['t']; f = S.average(z['speed_hz'], z['weight']); g = np.arange(0, t[-1] + 1e-9, .01); sp = np.stack([np.interp(g, t, c) for c in z['speed_hz'].T], 1); sw, pk, edge = S.swing_frequency(g, sp, z['weight'], 1.0); st, mv = S.settled(t, f)
            for x, name in zip([x for x in ours if x['run'] == f'{p} Q a'], ('with phase-locked loop', 'loop off')):
                r = dict(run=p, ours=name, settled=(x['settled'], 60 + st), lowest=(x['lowest'], 60 + float(f.min())), swing=(x['swing_hz'], sw), peaks=(x['swing_peaks'], pk), at_edge=(x['swing_at_edge'], edge), still_moving=(x['still_moving'], mv)); r['passed'] = bool(not edge and not x['swing_at_edge'] and abs(r['settled'][0] - r['settled'][1]) < .02 and abs(r['lowest'][0] - r['lowest'][1]) < .05 and abs(r['swing'][0] / r['swing'][1] - 1) < .05); rows.append(r)
        V['M5'] = all(r['passed'] for r in rows); say(f"M5 {ok(V['M5'])}: loss of all of plant 6, ours against ANDES (limits 0.02 Hz, 0.05 Hz, 5 %)")
        for r in rows: say(f"   {r['run']} {r['ours']}: settled {r['settled'][0]:.4f} / {r['settled'][1]:.4f} Hz; lowest {r['lowest'][0]:.4f} / {r['lowest'][1]:.4f} Hz; main swing {r['swing'][0]:.4f} / {r['swing'][1]:.4f} Hz ({100 * (r['swing'][0] / r['swing'][1] - 1):+.2f} %) {ok(r['passed'])}; peaks {r['peaks']}; moves in the last 5 s {r['still_moving'][0]:.1e} / {r['still_moving'][1]:.1e} Hz")
        V['M5_rows'] = rows
    for p in ('T09', 'S09'):
        if (OUT / f'andes_{p}_half_step.npz').exists():
            a, b = np.load(OUT / f'andes_{p}.npz'), np.load(OUT / f'andes_{p}_half_step.npz'); fa, fb = (S.average(z['speed_hz'], z['weight']) for z in (a, b)); g = np.arange(0, 12, .01); say(f"   ANDES's own step at {p}, 10 ms against 5 ms over 12 s: average frequency differs by at most {abs(np.interp(g, a['t'], fa) - np.interp(g, b['t'], fb)).max():.1e} Hz")
    m = J('dip_compare')
    if m:
        say('Voltage dip in ANDES, same reactance (reported only), ours / ANDES:')
        for r in m: say(f"   {r['point']} {r['ours']}: first instant {r['voltage_first_instant'][0]:.4f} / {r['voltage_first_instant'][1]:.4f} p.u.; just before the end {r['voltage_before_end'][0]:.4f} / {r['voltage_before_end'][1]:.4f}; highest speed {r['highest_speed_hz'][0]:+.4f} / {r['highest_speed_hz'][1]:+.4f} Hz; largest gaps {r['largest_speed_gap_hz']:.4f} Hz, {r['largest_voltage_gap']:.4f} p.u.")
    al = [(s, x) for s in ('M2', 'M3', 'M4', 'M5_ours', 'extra') for x in (J(s) or [])]
    if al:
        full = [x for s, x in al if s != 'extra']; fo = [dict(limits=x['limits']) for x in (J('forced') or [])]; real = full; full = full + fo; e = lambda k, f, i: f(x['limits'][k][i] for x in full); cur = max(x['limits']['current'] for x in full); gv = o['governor']
        V['M6'] = bool(e('Efd', min, 0) >= o['EMIN'] - TOL and e('Efd', max, 1) <= o['EMAX'] + TOL and e('pss', min, 0) >= o['PMIN'] - TOL and e('pss', max, 1) <= o['PMAX'] + TOL and e('valve', min, 0) >= gv['VMIN'] - TOL and e('valve', max, 1) <= gv['VMAX'] + TOL and cur <= o['IMAX'] + TOL)
        say(f"M6 {ok(V['M6'])}: {len(real)} runs and {len(fo)} forced ones, together: exciter {e('Efd', min, 0):.3f} to {e('Efd', max, 1):.3f} (limits {o['EMIN']}, {o['EMAX']}); PSS {e('pss', min, 0):.3f} to {e('pss', max, 1):.3f} (limits {o['PMIN']}, {o['PMAX']}); valve {e('valve', min, 0):.4f} to {e('valve', max, 1):.4f} (limits {gv['VMIN']}, {gv['VMAX']}); plant current up to {cur:.7f} (limit {o['IMAX']})")
        full = real; say(f"   the runs of M2 to M5 alone: exciter {e('Efd', min, 0):.3f} to {e('Efd', max, 1):.3f}; PSS {e('pss', min, 0):.3f} to {e('pss', max, 1):.3f}; valve {e('valve', min, 0):.4f} to {e('valve', max, 1):.4f}; plant current up to {max(x['limits']['current'] for x in real):.7f}")
        for x in J('modes') or []: say(f"   full model at rest, {x['point']} {x['mode']}: {x['states']} states, {x['unstable']} unstable; largest real parts {x['largest_real_parts'][:4]}; least damped (real part, Hz, damping %) {x['least_damped'][:3]}")
        say('Side runs, decide nothing:'); [say(f"   {x['run']}: lowest {x['lowest']:.4f}, end {x['settled']:.4f} Hz (moves {x['still_moving']:.1e}), largest angle difference {x['largest_angle_deg']:.1f} deg, loss of synchronism {x['sync_lost_s']}, lowest plant voltages {x['lowest_plant_voltage'][0]:.3f} {x['lowest_plant_voltage'][1]:.3f}") for s, x in al if s == 'extra']
        tm = J('timing')
        if tm: say('Computing time of one 20 s run at 2 ms: ' + '; '.join(f'{k} {v:,.2f}' if v < 100 else f'{k} {v:,.0f}' for k, v in tm.items()))
    (OUT / 'checks.json').write_text(json.dumps(V, indent=1), encoding='utf-8'); (OUT / 'checks.txt').write_text('\n'.join(L) + '\n', encoding='utf-8')


if __name__ == '__main__': main()
