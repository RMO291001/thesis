"""Writes the operating points and all data for the ANDES comparison (M5) to results/andes_input.json. Runs in the project's Python, not in ANDES's."""
import json
import numpy as np
import grid4 as N

if __name__ == '__main__':
    d, out = N._d, {}
    for name in ('T09', 'S09'):
        p = N.point(name, 'Q'); pf = N.power_flow(p); V, b = pf['V'], pf['bus']; g = N.Grid([(p, None)], N.FULL)
        out[name] = dict(V=abs(V).tolist(), angle=np.angle(V).tolist(), Pload=b[:, 5].tolist(), Qload=b[:, 6].tolist(), gshunt=b[:, 7].tolist(), bshunt=b[:, 8].tolist(), Pgen=pf['Sg'].real.tolist(), Qgen=pf['Sg'].imag.tolist(), plant=pf['plant'].tolist(), off=list(p['off']), Efd=g.Efd0[0].tolist(), angle_rotor=g.x0[0][:10].tolist(), Pm=g.Pref[0].tolist(), shunt=float(N.Grid([(p, dict(kind='dip', plant=1, volt=.5, length=.15, t=1.0))], N.FULL).shunt[0]))
    o = N.FULL; out['data'] = dict(line=d['line'].tolist(), mac=d['mac_con'].tolist(), exc=d['exc_con'].tolist(), pss=d['pss_con'].tolist(), governor=o['governor'], EMAX=o['EMAX'], EMIN=o['EMIN'], PMAX=o['PMAX'], PMIN=o['PMIN'], rated=N.RATED * 100, IMAX=o['IMAX'], TG=o['TG'], TRV=o['TRV'], TIQ=o['TIQ'], VDIP=o['VDIP'], VUP=o['VUP'], KQV=o['KQV'], DB=o['DB'], RRPWR=o['RRPWR'], plant_bus=[int(x) + 1 for x in N.PB])
    (N.HERE / 'results' / 'andes_input.json').write_text(json.dumps(out), encoding='utf-8'); print('andes_input.json written')
