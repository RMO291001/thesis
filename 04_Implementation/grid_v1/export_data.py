"""Writes all data, option values and operating points of gridv1.py to 04_Implementation/model/wc_data.json. Numbers reach the Simulink model only this way.
    python 04_Implementation/grid_v1/export_data.py [more point names, e.g. T05 S20]"""
import json, sys
from pathlib import Path
import numpy as np
import gridv1 as N
import hashlib
FILE = Path(__file__).resolve().parent.parent / 'model' / 'wc_data.json'
SHUNT = dict(low=30.0, high=-6.5, over=-10.0)                                                 # W3: susceptance (p.u. on 100 MVA) of the reactance and of the two capacitors that stay at bus 16. Found in Python at T09 before the Simulink runs: the average of the last cycle stays between two rows of the table until the trip (0.71 to 0.89 and 1.107 to 1.177 p.u.); with 'over' it passes 1.2
SHALLOW = dict(volt=.8, length=.10)                                                            # reported with V5: a dip at bus 16 after which plant 16 trips many seconds later (S09, voltage control)
plain = lambda x: x.tolist() if isinstance(x, np.ndarray) else x


def part(p):
    """The values of one part, on and off, in a form that MATLAB reads."""
    on, off = N.PARTS[p]; f = lambda d: {k: plain(v) for k, v in d.items() if v is not None}
    if p == 'protection': t = on['trip']; r = [(1, *q) for q in t['over']] + [(-1, *q) for q in t['under']]; return dict(on=dict(sign=[q[0] for q in r], level=[q[1] for q in r], time=[q[2] for q in r], window=t['window']))
    if p in ('hydro', 'connection'): return dict(on=next(iter(on.values())))
    if p == 'bus39': return dict(on=on, off=dict(D39=float(N._d['mac_con'][9, 16])))
    return dict(on=f(on), off=f(off))


def one(name, mode):
    """One operating point: loads, start voltages, start values of every machine and plant (plants with and without their own transformers), sizes of the test dip (version 1)."""
    p = N.point(name, mode); g = N.Grid([(p, None)]); d = N.Grid([(p, None)], N.options(connection=False)); pf = g.pf[0]; V, b, Sg = pf['V'], pf['bus'], pf['Sg']; on = g.on[0]; extra = np.setdiff1d(np.where(abs(Sg) > 1e-8)[0], N.BUS); b29 = np.zeros(39); b29[extra] = (Sg[extra] / abs(V[extra]) ** 2).imag
    I = np.where(on > 0, (Sg[N.BUS] / V[N.BUS]).conj() / g.size, 0); dip = [float(N.Grid([(p, dict(N.EVENTS['dip16'], plant=j))]).shunt[0]) for j in (0, 1)]; plants = lambda h: dict(P=h.P[0].tolist(), Q=h.Q[0].tolist(), Vref=h.vm[0].tolist(), angle_deg=np.degrees(h.x0[0][N.IX['pll']]).tolist())
    return dict(name=name, mode=mode, load=p['load'], off=list(p['off']), volt_control=[int(v) for v in g.volt[0]], plant_MW=(pf['plant'] * 100).tolist(), Vm=abs(V).tolist(), Va_deg=np.degrees(np.angle(V)).tolist(), Pload=b[:, 5].tolist(), Qload=b[:, 6].tolist(), Bextra=b29.tolist(), on=on.tolist(), Pgen=Sg[N.BUS].real.tolist(),
                rotor_deg=np.degrees(g.x0[0][:10]).tolist(), Efd0=g.Efd0[0].tolist(), Pm0=g.Pref[0].tolist(), Vref=g.Vref[0].tolist(), Im=abs(I).tolist(), Ia_deg=np.degrees(np.angle(I)).tolist(), plants=plants(g), plants_direct=plants(d), dip_b=dip)


def main(more=()):
    d, o, g = N._d, N.options(), N.Grid([(N.point('T09'), None)]); h = lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest(); names = dict.fromkeys(['T09', 'T12', 'T30', 'S09', 'S12', *more])
    out = dict(source=dict(gridv1=h(N.__file__), power_flow=h(N.G.__file__), neDataPST=h(N.G.M.DATA)), base=dict(S_MVA=N.G.M.SB, f_Hz=N.G.M.F0, V_kV=345.0, plant_MVA=N.RATED * 100, plant_bus=list(N.PLANT_BUS), gen_bus=[int(k) + 1 for k in N.BUS]), line=d['line'].tolist(), bus_shunt=d['bus'][:, 8].tolist(), load_bus=[int(k) + 1 for k in N.LOADS],
               machine=dict(size=(g.size * 100).tolist(), Xl=d['mac_con'][:, 3].tolist(), Xd=g.xd.tolist(), Xdp=g.xdp.tolist(), Tdo=g.Tdo.tolist(), Xq=g.xq.tolist(), Xqp=g.xqp.tolist(), Tqo=g.Tqo.tolist(), has_q=g.has_q.astype(int).tolist(), H=g.H.tolist(), D=d['mac_con'][:, 16].tolist(), KA=g.KA.tolist(), TA=g.TA.tolist(), KP=g.KP0.tolist(), Tw=g.Tw.tolist(), T1=g.T1.tolist(), T2=g.T2.tolist(), T3=g.T3.tolist(), T4=g.T4.tolist()),
               governor={k: o[k] for k in ('R', 'T1', 'T2', 'T3', 'VMIN')}, option={k: o[k] for k in ('EMAX', 'EMIN', 'PMAX', 'PMIN', 'IMAX', 'TG', 'TRV', 'TIQ', 'KVP', 'KVI', 'VDIP', 'VUP', 'KQV', 'DB', 'RRPWR', 'EXTRA', 'low_load')}, pll=list(o['pll']), parts={p: part(p) for p in N.PARTS}, events=dict(loss_MW=float(N.EVENTS['loss400']['MW']), dip_length=N.EVENTS['dip16']['length'], shallow=dict(SHALLOW, point='S09_V', b=float(N.Grid([(N.point('S09', 'V'), dict(N.EVENTS['dip16'], **SHALLOW))]).shunt[0])), short_b=N.SHORT, short={k: dict(bus=N.EVENTS[k]['bus'], line='-'.join(map(str, N.EVENTS[k]['line'])), length=N.EVENTS[k]['length']) for k in ('short26', 'short16')}), shunt=SHUNT, points={f'{n}_{m}': one(n, m) for n in names for m in 'QV'})
    text = json.dumps(out, indent=0)
    if not FILE.exists() or FILE.read_text(encoding='utf-8') != text: FILE.write_text(text, encoding='utf-8')
    print(f"{FILE.name}: {len(text)} characters, {len(out['points'])} points")


if __name__ == '__main__': main(sys.argv[1:])
