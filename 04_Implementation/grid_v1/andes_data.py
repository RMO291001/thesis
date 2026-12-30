"""Writes the operating points and all data for the ANDES comparison (V7) to andes_input.json in the results folder. Runs in the project's Python, not in ANDES's.
The hydro governor is replaced by a steam governor on the same rating, in our model too (options(hydro=False)): ANDES's own hydro governor has other equations."""
import json
import numpy as np
import gridv1 as N
from paths import OUT


def main():
    d, o, out = N._d, N.options(hydro=False), {}
    for name in ('T09', 'S09'):
        g = N.Grid([(N.point(name), None)], o); pf = g.pf[0]; V, b = pf['V'], pf['bus']
        out[name] = dict(V=abs(V).tolist(), angle=np.angle(V).tolist(), Pload=b[:, 5].tolist(), Qload=b[:, 6].tolist(), gshunt=b[:, 7].tolist(), bshunt=b[:, 8].tolist(), Pgen=pf['Sg'].real.tolist(), Qgen=pf['Sg'].imag.tolist(), off=list(pf['off']), Efd=g.Efd0[0].tolist(),
                         terminal=dict(P=(g.P[0] * N.RATED).tolist(), Q=(g.Q[0] * N.RATED).tolist(), V=g.vm[0].tolist(), angle=g.x0[0][N.IX['pll']].tolist()))
    n = o['net']; out['data'] = dict(line=d['line'].tolist(), mac=d['mac_con'].tolist(), exc=d['exc_con'].tolist(), pss=d['pss_con'].tolist(), D39=o['D39'], governor={k: o[k] for k in ('R', 'T1', 'T2', 'T3', 'VMIN')}, rating_MVA=(N.RATING * 1000).tolist(), responds=N.RESPONDS.tolist(), dead_band_pu=o['dead_band'] / 60, net=n,
                                     rated=N.RATED * 100, plant_bus=list(N.PLANT_BUS), **{k: o[k] for k in ('EMAX', 'EMIN', 'PMAX', 'PMIN', 'IMAX', 'TG', 'TRV', 'TIQ', 'VDIP', 'VUP', 'KQV', 'DB', 'RRPWR')})
    (OUT / 'andes_input.json').write_text(json.dumps(out), encoding='utf-8'); print('andes_input.json written')


if __name__ == '__main__': main()
