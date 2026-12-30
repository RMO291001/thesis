"""Observations for the choices before step D; no pass mark, no controller.   python observe.py
1. How often a random operating point of the planned ranges starts close to or above the largest valve position (power flow only, throwaway seed 99).
2. Voltage at bus 16 after the test dip, and how long exciters stay at a limit in the events of M4 (saved runs)."""
import json
import numpy as np
import grid4 as N
OUT = N.HERE / 'results'


def main():
    res = {}; size = N._d['mac_con'][:, 2] / 100
    for off in ((), (35, 36)):
        R = np.random.default_rng(99); top = []; none = 0; on = [k for k in range(10) if k + 30 not in off]
        for _ in range(300):
            a, b, l = R.uniform([.5, .5, .9], [1, 1, 1.1])
            try: pf = N.power_flow(dict(name='random', plant=(a, b), load=l, off=off, mode='Q')); top.append(max((pf['Sg'][N.BUS].real / size)[on]))
            except RuntimeError: none += 1
        top = np.array(top); d = dict(points=300, no_solution=none, start_above_0_95_pct=float(100 * np.mean(top > .95)), start_above_1_05_pct=float(100 * np.mean(top > 1.05)), highest_start=float(top.max())); res[f'buses off: {off}'] = d; print(off, d)
    res['events'] = []
    for f in sorted(OUT.glob('M4_[0-9].npz')):
        z = np.load(f)
        for i, l in enumerate(z['labels']):
            v, e = abs(z['V'][i][:, 11]), z['X'][i][:, N.IX['Efd']][:, :9]; after = z['t'] >= 1.15 - 1e-6; low, high = .01 * (e <= N.FULL['EMIN'] + 1e-5).sum(0), .01 * (e >= N.FULL['EMAX'] - 1e-5).sum(0)
            d = dict(run=str(l), highest_V16_after_1_15=float(v[after].max()), seconds_V16_above_1_1=float(.01 * (v[after] > 1.1).sum()), seconds_at_lower_limit={f'bus {30 + j}': round(float(low[j]), 2) for j in range(9) if low[j]}, seconds_at_upper_limit={f'bus {30 + j}': round(float(high[j]), 2) for j in range(9) if high[j]}); res['events'].append(d); print(d)
    res['exciter_range_over_gain'] = (N.FULL['EMAX'] - N.FULL['EMIN']) / 200; print('exciter range / gain', res['exciter_range_over_gain'], 'p.u.')
    (OUT / 'observe.json').write_text(json.dumps(res, indent=1), encoding='utf-8')


if __name__ == '__main__': main()
