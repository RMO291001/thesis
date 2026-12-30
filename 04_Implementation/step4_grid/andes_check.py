"""M5: the same grid and data in ANDES 2.0.0; all of plant 6 lost at 1 s. Runs in ANDES's own Python environment.
    python andes_check.py T09 dip | S09 dip         voltage dip of event (c), reported only; ANDES's low- and high-voltage current cuts are moved out of the way, because ours has none
    python andes_check.py prepare | T09 | S09 [seconds] [step]      (60 s at 10 ms; the run of 12 s at 5 ms only tests ANDES's step)
Only the start values of GENROU are corrected (its formulas assume x''d = x''q); every dynamic equation is ANDES's own."""
import json, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; OUT = HERE / 'results'


def patch():
    from andes.models.synchronous import genrou as R
    first = R.GENROUModel.__init__

    def init(self, *a, **k):
        first(self, *a, **k); self._b.v_str = 'abs(_It) * (xd2 - xq)'; self.psi2q0.v_str = '-im(psi20_dq) - (xq2 - xd2) * re(It_dq)'; self.psi2.v_str = 'sqrt(psi2d0 ** 2 + psi2q0 ** 2)'
    R.GENROUModel.__init__ = init


def build(andes, D, p, dip=False):
    ss = andes.System(default_config=True, no_output=True); d, V = D['data'], p['V']; vn = 345.0; off = set(p['off']); sn = d['rated']
    for i in range(39): ss.add('Bus', idx=i + 1, name=f'bus {i + 1}', Vn=vn, v0=V[i], a0=p['angle'][i])
    for i in range(39):
        if p['Pload'][i] or p['Qload'][i]: ss.add('PQ', idx=f'load {i + 1}', bus=i + 1, Vn=vn, p0=p['Pload'][i], q0=p['Qload'][i], vmax=2.0, vmin=0.1)
        q = p['Qgen'][i] / V[i] ** 2 if i == 28 else 0.0                                                       # bus 29: fixed reactive supply without a machine
        if p['gshunt'][i] or p['bshunt'][i] or q: ss.add('Shunt', idx=f'shunt {i + 1}', bus=i + 1, Vn=vn, Sn=100.0, g=p['gshunt'][i], b=p['bshunt'][i] + q)
    for k, r in enumerate(d['line']): ss.add('Line', idx=f'line {k + 1}', bus1=int(r[0]), bus2=int(r[1]), Sn=100.0, Vn1=vn, Vn2=vn, r=r[2], x=r[3], b=r[4], tap=r[5] or 1.0, phi=0.0, trans=1 if r[5] else 0)
    gv = d['governor']
    for k, m in enumerate(d['mac']):
        b = int(m[1])
        if b in off: continue
        kw = dict(idx=f'static {b}', bus=b, Sn=m[2], Vn=vn, p0=p['Pgen'][b - 1], q0=p['Qgen'][b - 1], v0=V[b - 1], qmax=99., qmin=-99., pmax=99., pmin=-99., ra=0.0, xs=m[6])
        ss.add('Slack', a0=p['angle'][b - 1], **kw) if b == 39 else ss.add('PV', **kw)
        q1 = m[11] if m[18] == 3 else m[10]                                                                     # bus 30: no rotor winding on the q-axis
        ss.add('GENROU', idx=f'gen {b}', bus=b, gen=f'static {b}', Sn=m[2], Vn=vn, fn=60.0, D=m[16], M=2 * m[15], ra=m[4], xl=m[3], xd=m[5], xd1=m[6], xd2=m[6], xq=m[10], xq1=q1, xq2=q1, Td10=m[8], Td20=0.03, Tq10=m[13] or 1.0, Tq20=0.03, S10=0.0, S12=1.0)
        ss.add('TGOV1N', idx=f'gov {b}', syn=f'gen {b}', Tn=m[2], wref0=1.0, R=gv['R'], VMAX=gv['VMAX'], VMIN=gv['VMIN'], T1=gv['T1'], T2=gv['T2'], T3=gv['T3'], Dt=0.0)
        if b == 39: continue
        e, s = d['exc'][k], d['pss'][k]
        ss.add('SEXS', idx=f'exc {b}', syn=f'gen {b}', TATB=1.0, TB=1.0, K=e[5], TE=e[6], EMIN=d['EMIN'], EMAX=d['EMAX'])
        ss.add('IEEEST', idx=f'pss {b}', avr=f'exc {b}', MODE=1, A1=0, A2=0, A3=0, A4=0, A5=0, A6=0, T1=s[4], T2=s[5], T3=s[6], T4=s[7], T5=s[3], T6=s[3], KS=s[2], LSMAX=d['PMAX'], LSMIN=d['PMIN'], VCU=0, VCL=0)
    for j, b in enumerate(d['plant_bus']):                                                                     # Rrpwr, Kqv, Iqh1, Iql1: ANDES does not convert them from the plant's rating to 100 MVA, so it is done here; it limits Tg x dIp/dt (discrete.py, check_eq), so Rrpwr is also multiplied by Tg
        ss.add('PV', idx=f'plant {b}', bus=b, Sn=sn, Vn=vn, p0=p['plant'][j], q0=0.0, v0=V[b - 1], qmax=99., qmin=-99., pmax=99., pmin=-99., ra=0.0, xs=0.2)
        ss.add('REGCA1', idx=f'conv {b}', bus=b, gen=f'plant {b}', Sn=sn, Tg=d['TG'], Rrpwr=d['RRPWR'] * sn / 100 * d['TG'], Brkpt=.9, Zerox=.4, Lvplsw=0, Lvpl1=1.22, Volim=2.0 if dip else 1.2, Lvpnt1=.02 if dip else .8, Lvpnt0=.01 if dip else .4, Iolim=-1.5, Tfltr=.02, Khv=.7, Iqrmax=999., Iqrmin=-999., Accel=0.0)
        ss.add('REECB1', idx=f'ctrl {b}', reg=f'conv {b}', PFFLAG=0, VFLAG=0, QFLAG=0, PQFLAG=0, Vdip=d['VDIP'], Vup=d['VUP'], Trv=d['TRV'], dbd1=-d['DB'], dbd2=d['DB'], Kqv=d['KQV'] * sn / 100, Iqh1=d['IMAX'] * sn / 100, Iql1=-d['IMAX'] * sn / 100, Vref0=0.0, Tp=.02, Tiq=d['TIQ'], Imax=d['IMAX'], Tpord=.02, Kqp=0., Kqi=0., Kvp=0., Kvi=0.)
    return ss


def main(name, tend, step, dip=False):
    import andes
    andes.config_logger(stream_level=30); D = json.loads((OUT / 'andes_input.json').read_text(encoding='utf-8')); p = D[name]; res = dict(point=name, andes=andes.__version__, tend=tend, step=step)
    name = name + '_dip' if dip else (name if tend == 60 else name + '_half_step')
    for event in ((True,) if dip else (False, True)):
        ss = build(andes, D, p, dip)
        if dip: ss.add('Fault', idx='dip', bus=16, tf=1.0, tc=1.15, rf=0.0, xf=1 / p['shunt'])
        elif event: ss.add('Toggle', idx='loss of plant 6', model='REGCA1', dev='conv 6', t=1.0)
        ss.setup(); ss.PFlow.run(); v = np.array(ss.Bus.v.v); a = np.array(ss.Bus.a.v); ang = np.array(p['angle'])
        if not ss.PFlow.converged: raise SystemExit('power flow did not converge')
        res['flow_voltage_gap'] = float(abs(v - p['V']).max()); res['flow_angle_gap_deg'] = float(np.degrees(abs((a - a[38]) - (ang - ang[38])).max()))
        c = ss.TDS.config; c.tf, c.tstep, c.fixt, c.shrinkt, c.no_tqdm = (tend if event else 5.0), step, 1, 1, 1; c.criteria = 0; t0 = time.time(); done = ss.TDS.run(); used = time.time() - t0
        t = np.array(ss.dae.ts.t); g = ss.GENROU; w = np.array(ss.dae.ts.x)[:, g.omega.a]; dl = np.array(ss.dae.ts.x)[:, g.delta.a]; y = np.array(ss.dae.ts.y); bus = [int(str(b)) for b in g.bus.v]
        tag = 'event' if event else 'rest'; res[tag] = dict(finished=bool(done), reached=float(t[-1]), steps=len(t), seconds=used, largest_speed_change_hz=float(60 * abs(w - w[0]).max()), largest_start_step=float(abs(np.array(ss.dae.ts.x)[1] - np.array(ss.dae.ts.x)[0]).max()))
        if event:
            H = np.zeros(10); W = np.zeros((len(t), 10)); A = np.zeros((len(t), 10)); m = np.array(D['data']['mac'])
            for q, b in enumerate(bus): H[b - 30] = m[b - 30, 15] * m[b - 30, 2] / 100; W[:, b - 30] = 60 * (w[:, q] - 1); A[:, b - 30] = dl[:, q]
            Pe = np.zeros((len(t), 10)); Pe[:, [b - 30 for b in bus]] = y[:, g.Pe.a]; res['Efd_gap_at_start'] = float(max(abs(y[0, g.vf.a[q]] - p['Efd'][b - 30]) for q, b in enumerate(bus)))
            np.savez_compressed(OUT / f'andes_{name}.npz', t=t, speed_hz=W, angle=A, weight=H, Pe=Pe, V=y[:, ss.Bus.v.a], plant_Ip=y[:, ss.REGCA1.Ipout.a] / D['data']['rated'] * 100, plant_Iq=y[:, ss.REGCA1.Iqout_x.a] / D['data']['rated'] * 100, valve=np.array(ss.dae.ts.x)[:, ss.TGOV1N.LAG_y.a])
    (OUT / f'andes_{name}.json').write_text(json.dumps(res, indent=1), encoding='utf-8'); print(json.dumps(res, indent=1))


if __name__ == '__main__':
    patch()
    if sys.argv[1] == 'prepare': import andes; andes.System(default_config=True, no_output=True); print('ANDES', andes.__version__, 'model code ready')
    elif sys.argv[2:] == ['dip']: main(sys.argv[1], 5.0, 0.002, True)
    else: main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 60.0, float(sys.argv[3]) if len(sys.argv) > 3 else 0.01)
