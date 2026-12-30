"""V7: the same grid and data in ANDES 2.0.0; all of plant 6 lost at 1 s. Runs in ANDES's own Python environment, started by run_checks.py V7:
    python andes_check.py prepare | T09 | S09 [seconds] [step]      (60 s at 10 ms; the run of 12 s at 5 ms only tests ANDES's step)
Every dynamic equation is ANDES's own; only the start values of GENROU are corrected (its formulas assume x''d = x''q). Differences to our model: plan, section 2A.1."""
import json, os, sys, time
from pathlib import Path
import numpy as np
from paths import OUT
PYTHON = Path(os.environ.get('ANDES_PYTHON', 'C:/Users/ribbi/andes-env/Scripts/python.exe'))


def patch():
    from andes.models.synchronous import genrou as R
    first = R.GENROUModel.__init__

    def init(self, *a, **k):
        first(self, *a, **k); self._b.v_str = 'abs(_It) * (xd2 - xq)'; self.psi2q0.v_str = '-im(psi20_dq) - (xq2 - xd2) * re(It_dq)'; self.psi2.v_str = 'sqrt(psi2d0 ** 2 + psi2q0 ** 2)'
    R.GENROUModel.__init__ = init


def build(andes, D, p):
    ss = andes.System(default_config=True, no_output=True); d, V, w = D['data'], p['V'], p['terminal']; vn = 345.0; sn = d['rated']; z = 100 / sn
    c = ss.PQ.config; c.p2p, c.p2i, c.p2z, c.q2q, c.q2i, c.q2z = 0.0, 1.0, 0.0, 0.0, 0.0, 1.0                                                   # active power as constant current, reactive power as constant impedance
    for i in range(39): ss.add('Bus', idx=i + 1, name=f'bus {i + 1}', Vn=vn, v0=V[i], a0=p['angle'][i])
    for i in range(39):
        if p['Pload'][i] or p['Qload'][i]: ss.add('PQ', idx=f'load {i + 1}', bus=i + 1, Vn=vn, p0=p['Pload'][i], q0=p['Qload'][i], vmax=2.0, vmin=0.1)
        q = p['Qgen'][i] / V[i] ** 2 if i == 28 else 0.0                                                                                            # bus 29: fixed reactive supply without a machine
        if p['gshunt'][i] or p['bshunt'][i] or q: ss.add('Shunt', idx=f'shunt {i + 1}', bus=i + 1, Vn=vn, Sn=100.0, g=p['gshunt'][i], b=p['bshunt'][i] + q)
    line = lambda idx, a, b, r, x, bc=0.0, tap=1.0, t=0: ss.add('Line', idx=idx, bus1=a, bus2=b, Sn=100.0, Vn1=vn, Vn2=vn, r=r, x=x, b=bc, tap=tap, phi=0.0, trans=t)
    for k, r in enumerate(d['line']): line(f'line {k + 1}', int(r[0]), int(r[1]), r[2], r[3], r[4], r[5] or 1.0, 1 if r[5] else 0)
    gv = d['governor']
    for k, m in enumerate(d['mac']):
        b = int(m[1])
        if b in p['off']: continue
        kw = dict(idx=f'static {b}', bus=b, Sn=m[2], Vn=vn, p0=p['Pgen'][b - 1], q0=p['Qgen'][b - 1], v0=V[b - 1], qmax=99., qmin=-99., pmax=99., pmin=-99., ra=0.0, xs=m[6])
        ss.add('Slack', a0=p['angle'][b - 1], **kw) if b == 39 else ss.add('PV', **kw)
        q1 = m[11] if m[18] == 3 else m[10]                                                                                                         # bus 30: no rotor winding on the q-axis
        ss.add('GENROU', idx=f'gen {b}', bus=b, gen=f'static {b}', Sn=m[2], Vn=vn, fn=60.0, D=d['D39'] if b == 39 else m[16], M=2 * m[15], ra=m[4], xl=m[3], xd=m[5], xd1=m[6], xd2=m[6], xq=m[10], xq1=q1, xq2=q1, Td10=m[8], Td20=0.03, Tq10=m[13] or 1.0, Tq20=0.03, S10=0.0, S12=1.0)
        if d['responds'][b - 30]: ss.add('TGOV1NDB', idx=f'gov {b}', syn=f'gen {b}', Tn=d['rating_MVA'][b - 30], wref0=1.0, R=gv['R'] / d['responds'][b - 30], VMAX=1.05, VMIN=gv['VMIN'], T1=gv['T1'], T2=gv['T2'], T3=gv['T3'], Dt=0.0, dbL=-d['dead_band_pu'], dbU=d['dead_band_pu'])
        if b == 39: continue
        e, s = d['exc'][k], d['pss'][k]
        ss.add('SEXS', idx=f'exc {b}', syn=f'gen {b}', TATB=1.0, TB=1.0, K=e[5], TE=e[6], EMIN=d['EMIN'], EMAX=d['EMAX'])
        ss.add('IEEEST', idx=f'pss {b}', avr=f'exc {b}', MODE=1, A1=0, A2=0, A3=0, A4=0, A5=0, A6=0, T1=s[4], T2=s[5], T3=s[6], T4=s[7], T5=s[3], T6=s[3], KS=s[2], LSMAX=d['PMAX'], LSMIN=d['PMIN'], VCU=0, VCL=0)
    n = d['net']
    for j, b in enumerate(d['plant_bus']):                                                                                                          # grid bus - main transformer - collector - unit transformers - terminals; Rrpwr, Kqv, Iqh1, Iql1 are converted by hand as in step 4
        a = 100 * (j + 1); [ss.add('Bus', idx=a + q, name=f'plant {b} node {q}', Vn=vn, v0=w['V'][j], a0=w['angle'][j]) for q in (1, 2, 3)]
        line(f'main transformer {b}', b, a + 1, 0.0, n['xm'] * z); line(f'collector {b}', a + 1, a + 2, n['rc'] * z, n['xc'] * z, n['bc'] / z); line(f'unit transformers {b}', a + 2, a + 3, 0.0, n['xu'] * z)
        ss.add('PV', idx=f'plant {b}', bus=a + 3, Sn=sn, Vn=vn, p0=w['P'][j], q0=w['Q'][j], v0=w['V'][j], qmax=99., qmin=-99., pmax=99., pmin=-99., ra=0.0, xs=0.2)
        ss.add('REGCA1', idx=f'conv {b}', bus=a + 3, gen=f'plant {b}', Sn=sn, Tg=d['TG'], Rrpwr=d['RRPWR'] * sn / 100 * d['TG'], Brkpt=.9, Zerox=.4, Lvplsw=0, Lvpl1=1.22, Volim=1.2, Lvpnt1=.8, Lvpnt0=.4, Iolim=-1.5, Tfltr=.02, Khv=.7, Iqrmax=999., Iqrmin=-999., Accel=0.0)
        ss.add('REECB1', idx=f'ctrl {b}', reg=f'conv {b}', PFFLAG=0, VFLAG=0, QFLAG=0, PQFLAG=0, Vdip=d['VDIP'], Vup=d['VUP'], Trv=d['TRV'], dbd1=-d['DB'], dbd2=d['DB'], Kqv=d['KQV'] * sn / 100, Iqh1=d['IMAX'] * sn / 100, Iql1=-d['IMAX'] * sn / 100, Vref0=0.0, Tp=.02, Tiq=d['TIQ'], Imax=d['IMAX'], Tpord=.02, Kqp=0., Kqi=0., Kvp=0., Kvi=0.)
    return ss


def main(name, tend, step):
    import andes
    andes.config_logger(stream_level=30); D = json.loads((OUT / 'andes_input.json').read_text(encoding='utf-8')); p = D[name]; res = dict(point=name, andes=andes.__version__, tend=tend, step=step); name += '' if tend == 60 else '_half_step'
    for event in (False, True):
        ss = build(andes, D, p)
        if event: ss.add('Toggle', idx='loss of plant 6', model='REGCA1', dev='conv 6', t=1.0)
        ss.setup(); ss.PFlow.run()
        if not ss.PFlow.converged: raise SystemExit('power flow did not converge')
        v, a, ang = np.array(ss.Bus.v.v)[:39], np.array(ss.Bus.a.v)[:39], np.array(p['angle']); res['flow_voltage_gap'] = float(abs(v - p['V']).max()); res['flow_angle_gap_deg'] = float(np.degrees(abs((a - a[38]) - (ang - ang[38])).max()))
        c = ss.TDS.config; c.tf, c.tstep, c.fixt, c.shrinkt, c.no_tqdm = (tend if event else 5.0), step, 1, 1, 1; c.criteria = 0; t0 = time.time(); done = ss.TDS.run(); used = time.time() - t0
        t = np.array(ss.dae.ts.t); g = ss.GENROU; x = np.array(ss.dae.ts.x); y = np.array(ss.dae.ts.y); w, dl = x[:, g.omega.a], x[:, g.delta.a]; bus = [int(str(b)) for b in g.bus.v]
        res['event' if event else 'rest'] = dict(finished=bool(done), reached=float(t[-1]), steps=len(t), seconds=used, largest_speed_change_hz=float(60 * abs(w - w[0]).max()))
        if event:
            H, W, A, Pe = np.zeros(10), np.zeros((len(t), 10)), np.zeros((len(t), 10)), np.zeros((len(t), 10)); m = np.array(D['data']['mac'])
            for q, b in enumerate(bus): H[b - 30] = m[b - 30, 15] * m[b - 30, 2] / 100; W[:, b - 30] = 60 * (w[:, q] - 1); A[:, b - 30] = dl[:, q]
            Pe[:, [b - 30 for b in bus]] = y[:, g.Pe.a]; res['Efd_gap_at_start'] = float(max(abs(y[0, g.vf.a[q]] - p['Efd'][b - 30]) for q, b in enumerate(bus))); v = y[:, ss.Bus.v.a]
            np.savez_compressed(OUT / f'andes_{name}.npz', t=t, speed_hz=W, angle=A, weight=H, Pe=Pe, V=v[:, :39], plant_V=v[:, [41, 44]], governor_bus=[int(str(s).split()[-1]) for s in ss.TGOV1NDB.syn.v], valve=x[:, ss.TGOV1NDB.LAG_y.a])
    (OUT / f'andes_{name}.json').write_text(json.dumps(res, indent=1), encoding='utf-8'); print(json.dumps(res, indent=1))


def compare(row, S):
    """Table rows of V7. Runs in the project's Python."""
    rows = []
    for p in ('T09', 'S09'):
        z = np.load(OUT / f'andes_{p}.npz'); info = json.loads((OUT / f'andes_{p}.json').read_text()); t = z['t']; f = S.average(z['speed_hz'], z['weight']); g = np.arange(0, t[-1] + 1e-9, .01); grid = lambda a: np.stack([np.interp(g, t, c) for c in a.T], 1); sp = grid(z['speed_hz']); sw = S.swing_frequency(g, sp, z['weight'], 1.0)[0]; low, last = 60 + f.min(), 60 + f[-1]
        rows.append(row('V7', f'{p}: ANDES before the event', f"voltage gap {info['flow_voltage_gap']:.1e} p.u., largest movement in 5 s {info['rest']['largest_speed_change_hz']:.1e} Hz; run finished {info['event']['finished']}, {info['event']['reached']:.0f} s", 'reported'))
        for w, judged in (('loop', True), ('noloop', False)):
            o = np.load(OUT / f'V7_{p}_{w}.npz'); d = json.loads(str(o['summary'])); a, b, c = d['settled'] - last, d['lowest'] - low, 100 * (d['swing_hz'] / sw - 1); n = min(len(g), len(o['t'])); gap = abs(o['speed_Hz'][:n] - sp[:n]).max(); ok = abs(a) < .02 and abs(b) < .05 and abs(c) < 5 and info['event']['finished'] and info['event']['reached'] > 59.9
            rows.append(row('V7', f"{p}: our phase-locked loop {'on' if judged else 'off (like for like)'}", f"settled {d['settled']:.4f}/{last:.4f} Hz ({a:+.4f}); lowest {d['lowest']:.4f}/{low:.4f} ({b:+.4f}); swing {d['swing_hz']:.4f}/{sw:.4f} Hz ({c:+.2f} %); largest gap of any speed {gap:.4f} Hz", '0.02 Hz, 0.05 Hz, 5 %' + ('' if judged else ' (reported)'), ok if judged else None, met=bool(ok)))
        h = np.load(OUT / f'andes_{p}_half_step.npz'); q = np.arange(0, 12, .01); rows.append(row('V7', f'{p}: ANDES 10 ms against 5 ms, 12 s', f"average frequency differs by at most {abs(np.interp(q, t, f) - np.interp(q, h['t'], S.average(h['speed_hz'], h['weight']))).max():.1e} Hz", 'reported'))
    return rows


if __name__ == '__main__':
    patch()
    if sys.argv[1] == 'prepare': import andes; andes.System(default_config=True, no_output=True); print('ANDES', andes.__version__, 'model code ready')
    else: main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 60.0, float(sys.argv[3]) if len(sys.argv) > 3 else 0.01)
