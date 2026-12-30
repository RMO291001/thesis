"""Voltage dip (event c), ours against ANDES: reported only, no pass mark. Reads results/andes_*_dip.npz; same reactance in both.   python dip_compare.py"""
import json
import numpy as np, grid4 as N
OUT = N.HERE / 'results'


def main():
    D = json.loads((OUT / 'andes_input.json').read_text(encoding='utf-8')); res = []
    for p in ('T09', 'S09'):
        z = np.load(OUT / f'andes_{p}_dip.npz'); t = z['t']; keep = np.r_[True, np.diff(t) > 1e-9]; t = t[keep]
        for name, o in (('phase-locked loop on', N.FULL), ('loop off', dict(N.FULL, pll=None)), ('loop off, power divided by the unfiltered voltage as in ANDES', dict(N.FULL, pll=None, filtered_voltage=False))):
            g = N.Grid([(N.point(p, 'Q'), dict(kind='dip', plant=1, b=D[p]['shunt'], length=.15, t=1.0))], o); r = g.run(t[-1], .002, out=.002); T = r['t']; w = r['X'][0][:, N.IX['speed']] / 2 / np.pi; V = abs(r['V'][0]); on = g.on[0] > 0
            wa = np.stack([np.interp(T, t, c) for c in z['speed_hz'][keep].T], 1); va = np.stack([np.interp(T, t, z['V'][keep][:, b]) for b in N.PB], 1); clear = (abs(T - 1) > .005) & (abs(T - 1.15) > .005); fa, f = wa @ z['weight'] / z['weight'].sum(), r['f'][0]
            q = dict(point=p, ours=name, voltage_first_instant=(float(V[T.searchsorted(1.0 - 1e-9), 11]), float(np.interp(1.0002, t, z['V'][keep][:, 15]))), voltage_before_end=(float(np.interp(1.146, T, V[:, 11])), float(np.interp(1.146, t, z['V'][keep][:, 15]))), highest_speed_hz=(float(w[:, on].max()), float(wa[:, on].max())), highest_average_hz=(float(f.max()), float(fa.max())), largest_speed_gap_hz=float(abs(w - wa)[:, on].max()), largest_voltage_gap=float(abs(V[:, 10:] - va)[clear].max())); res.append(q)
            print(p, name, '\n   ours / ANDES:', '; '.join(f'{k} {v[0]:.4f} / {v[1]:.4f}' for k, v in q.items() if isinstance(v, tuple)), f"\n   largest gap: speed of any generator {q['largest_speed_gap_hz']:.4f} Hz, voltage at buses 6 and 16 {q['largest_voltage_gap']:.4f} p.u. (without 5 ms around each switching)")
    (OUT / 'dip_compare.json').write_text(json.dumps(res, indent=1), encoding='utf-8')


if __name__ == '__main__': main()
