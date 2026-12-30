"""39-bus grid with governors, limits, solar plants with current limit and phase-locked loop, loss of solar and voltage dips; many runs at once.
Plan, sources and values: 06_Documenttaion/pss_drl_plan.md, section 1. Data and power flow: step2_points/grid.py (neDataPST.m, 84 and 32.3 Mvar at buses 7 and 16).
Own equations, written new in complex form; step 2's linear models are the reference of check M1.

States of one run (112): ten machines x (angle rad, speed rad/s, Eq', Ed', pss1, pss2, pss3, Efd, valve, turbine), then two plants x (filtered voltage,
reactive control, active current, reactive current, loop angle rad, loop integral rad/s). Currents of a plant are per unit of the part still connected.
Machine order: buses 30 to 39. Speeds are deviations from 60 Hz in electrical rad/s; angles are electrical."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'step2_points'))
import grid as G

W0, RATED, NG = G.W0, G.RATED, 10
BUS = np.arange(29, 39); PB = np.array(G.PLANT_BUS) - 1; NODE = np.r_[BUS, PB]
NAMES = ('angle', 'speed', 'Eqp', 'Edp', 'pss1', 'pss2', 'pss3', 'Efd', 'valve', 'turbine'); PLANT = ('Vf', 'reactive', 'Ip', 'Iq', 'pll', 'pll_int')
IX = {s: slice(10 * i, 10 * i + 10) for i, s in enumerate(NAMES)}; IX.update({s: slice(100 + 2 * i, 102 + 2 * i) for i, s in enumerate(PLANT)}); NX = 112

GOV_S = dict(R=.05, T1=.5, T2=2.5, T3=7.5, VMAX=1.05, VMIN=0.0)          # typical values, plan 1.2
GOV_A = dict(R=.05, T1=.05, T2=1.0, T3=2.1, VMAX=1.05, VMIN=0.1)         # ANDES's 39-bus case, plan 1.2
FULL = dict(governor=GOV_S, exciter_limits=True, pss_limits=True, pll=(60.0, 1400.0), current_limit=True, reactive_first=True, dip_logic=True, D39=None,
            EMAX=5.64, EMIN=-4.53, PMAX=5.0, PMIN=-5.0, IMAX=G.IMAX, TG=G.TG, TRV=G.TRV, TIQ=G.TIQ, KVP=G.KVP, KVI=G.KVI, VDIP=.9, VUP=1.1, KQV=2.0, DB=.1, RRPWR=10.0, EXTRA=.3, filtered_voltage=True)
OFF = dict(FULL, governor=None, exciter_limits=False, pss_limits=False, pll=None, current_limit=False, dip_logic=False)      # step 2's equations

_d = G.data(); _b = G.flow(_d); SHARE = np.zeros(39); SHARE[29:] = _b['Sg'][29:].real
U = np.random.default_rng(5151).uniform([0, 0, .9], [1, 1, 1.1], (30, 3))                                                   # step 2's test points


def point(name, mode='Q'):
    """T01..T30 of step 2; S.. = the same with the generators at buses 35 and 36 disconnected. mode: Q constant reactive power, V voltage control."""
    a, b, l = U[int(name[1:]) - 1]; return dict(name=name, plant=(a, b), load=l, off=(35, 36) if name[0] == 'S' else (), mode=mode)


def power_flow(p):
    vset = None; pl = tuple(np.array(p['plant']) * RATED)
    if p['mode'] == 'V': q = G.flow(_d, p['load'], (0, 0), (), SHARE); vset = [abs(q['V'][j]) for j in PB]
    pf = G.flow(_d, p['load'], pl, p['off'], SHARE, vset)
    if not pf['ok']: raise RuntimeError(f"no power-flow solution at {p['name']}")
    return pf


class Grid:
    """runs: list of (point, event). event: None | dict(kind='loss', plant=0|1, share=1.0, t=1.0) | dict(kind='dip', plant=0|1, volt=.5, length=.15, t=1.0), or with b= the susceptance in place of volt."""

    def __init__(self, runs, opt=FULL):
        self.runs, self.o, B = runs, dict(opt), len(runs); m, e, p = _d['mac_con'], _d['exc_con'], _d['pss_con']; assert (m[:, 4] == 0).all(), 'armature resistance is taken as zero'
        self.xd, self.xdp, self.Tdo, self.xq, self.xqp, self.H = (m[:, c] for c in (5, 6, 8, 10, 11, 15)); self.D = m[:, 16].copy(); self.size = m[:, 2] / G.M.SB
        if self.o['D39'] is not None: self.D[9] = self.o['D39']
        self.has_q = m[:, 18] == 3; self.Tqo = np.where(self.has_q, m[:, 13], 1.0); self.has_e = np.arange(10) < 9
        z = lambda a, c: np.r_[a[:, c], 1.0]; self.KA, self.TA = z(e, 5) * self.has_e, z(e, 6); self.KP, self.Tw, self.T1, self.T2, self.T3, self.T4 = (z(p, c) for c in (2, 3, 4, 5, 6, 7)); self.KP = self.KP * self.has_e
        self.bs, self.bd = (1 / self.xdp + 1 / self.xqp) / 2, (1 / self.xdp - 1 / self.xqp) / 2
        cache = {}; keys = [repr(sorted((k, str(v)) for k, v in r[0].items())) for r in runs]
        for k, r in zip(keys, runs):
            if k not in cache: cache[k] = self._start(r[0])
        c = [cache[k] for k in keys]; st = lambda s: np.stack([x[s] for x in c]); self.x0, self.on, self.Pref, self.Vref, self.Efd0, self.P, self.Q, self.vm, self.volt = (st(s) for s in ('x0', 'on', 'Pm', 'Vref', 'Efd', 'P', 'Q', 'vm', 'volt'))
        self.pf = [x['pf'] for x in c]; self.kbs, self.kbd = self.on * self.size * self.bs, self.on * self.size * self.bd
        self.Z0 = st('Z'); self.Z1 = self.Z0.copy(); self.s0 = np.ones((B, 2)); self.s1 = self.s0.copy(); self.t_on, self.t_off = np.full(B, np.inf), np.full(B, np.inf); self.shunt = np.zeros(B)
        for i, (pt, ev) in enumerate(runs):
            if not ev: continue
            self.t_on[i] = ev.get('t', 1.0); j = ev['plant']
            if ev['kind'] == 'loss': self.s1[i, j] = 1 - ev.get('share', 1.0)
            else:                                                                       # reactance to earth at the plant's bus: voltage there = volt in the first instant
                self.t_off[i] = self.t_on[i] + ev['length']; Yn = c[i]['Yn']; one = self._pick(i)

                def Zb(lb): Y = Yn.copy(); Y[PB[j], PB[j]] += -1j * np.exp(lb); return np.linalg.inv(Y)[np.ix_(NODE, NODE)][None]
                gap = lambda lb: abs(one.network(one.x0, Zb(lb), one.s0)[0][0, 10 + j]) - ev['volt']; lb = np.log(ev['b']) if 'b' in ev else brentq(gap, np.log(1e-2), np.log(1e5), xtol=1e-12); self.shunt[i] = np.exp(lb); self.Z1[i] = Zb(lb)[0]

    def _pick(self, i):
        """The same grid with run i only and without its event."""
        g = object.__new__(Grid); g.__dict__.update(self.__dict__)
        for s in ('x0', 'on', 'Pref', 'Vref', 'Efd0', 'P', 'Q', 'vm', 'volt', 'kbs', 'kbd', 's0'): setattr(g, s, getattr(self, s)[i:i + 1])
        return g

    def _start(self, p):
        """Power flow, reduced network and resting state of one operating point."""
        pf = power_flow(p); on = np.array([b + 1 not in p['off'] for b in BUS]).astype(float); V = pf['V']; k = self.size
        Yn = pf['Y'] + np.diag((pf['bus'][:, 5] - 1j * pf['bus'][:, 6]) / abs(V) ** 2); extra = np.setdiff1d(np.where(abs(pf['Sg']) > 1e-8)[0], BUS); Yn[extra, extra] -= pf['Sg'][extra].conj() / abs(V[extra]) ** 2      # loads; bus 29
        Yn[BUS, BUS] += -1j * on * k * self.bs; Z = np.linalg.inv(Yn)[np.ix_(NODE, NODE)]
        I = (pf['Sg'][BUS] / V[BUS]).conj() / k; dl = np.angle(V[BUS] + 1j * self.xq * I) * on; v, i = V[BUS] * np.exp(-1j * dl), I * np.exp(-1j * dl); vq, vd, iq, id_ = v.real, -v.imag, i.real, -i.imag
        Eq, Ed = (vq + self.xdp * id_) * on, (vd - self.xqp * iq) * on * self.has_q; Efd = Eq + (self.xd - self.xdp) * id_ * on; Pm = (vd * id_ + vq * iq) * on
        x = np.zeros(NX); vm = abs(V[PB]); P, Q = pf['plant'] / RATED, pf['qplant'] / RATED
        for s, val in dict(angle=dl, Eqp=Eq, Edp=Ed, Efd=Efd, valve=Pm, turbine=Pm, Vf=vm, reactive=Q / vm, Ip=P / vm, Iq=Q / vm, pll=np.angle(V[PB])).items(): x[IX[s]] = val
        return dict(x0=x, on=on, Pm=Pm, Vref=abs(V[BUS]) + np.where(self.KA > 0, Efd / np.where(self.KA > 0, self.KA, 1), 0), Efd=Efd, P=P, Q=Q, vm=vm, volt=np.array([c == 'V' for c in pf['control']]), Z=Z, Yn=Yn, pf=pf)

    def network(self, X, Z, s):
        """Voltages at the ten machine buses and both plant buses, solved exactly. Returns V, rotor frame factor, plant currents (network frame, 100 MVA)."""
        ej = np.exp(1j * X[:, IX['angle']]); E = (X[:, IX['Eqp']] - 1j * X[:, IX['Edp']]) * ej; m = 1j * self.kbd * ej * ej; J = -1j * self.kbs * E - m * E.conj(); B = len(X)
        M = Z[:, :10, :10] * m[:, None, :]; A = np.empty((B, 20, 20)); A[:, :10, :10] = -M.real; A[:, :10, 10:] = -M.imag; A[:, 10:, :10] = -M.imag; A[:, 10:, 10:] = M.real; r = np.arange(20); A[:, r, r] += 1

        def solve(I):                                                                   # I: (B, 12, n) injected currents
            c = Z @ I; y = np.linalg.solve(A, np.concatenate([c[:, :10].real, c[:, :10].imag], 1)); Vg = y[:, :10] + 1j * y[:, 10:]; return np.concatenate([Vg, c[:, 10:] + Z[:, 10:, :10] @ (m[:, :, None] * Vg.conj())], 1)
        cur = RATED * s * (X[:, IX['Ip']] - 1j * X[:, IX['Iq']])
        if self.o['pll']:
            Ip = cur * np.exp(1j * X[:, IX['pll']]); return solve(np.concatenate([J, Ip], 1)[:, :, None])[:, :, 0], ej, Ip
        I = np.zeros((B, 12, 5), complex); I[:, :10, 0] = J; I[:, 10, 1] = 1; I[:, 10, 2] = 1j; I[:, 11, 3] = 1; I[:, 11, 4] = 1j; W = solve(I); base, L = W[:, :, 0], W[:, :, 1:]
        V = base[:, 10:]; guess = self.vm * np.exp(1j * X[:, IX['pll']]); V = np.where(abs(V) > .2, V, guess)                         # current follows the voltage angle: Newton on two complex voltages
        H = np.empty((B, 4, 4)); H[:, 0::2], H[:, 1::2] = L[:, 10:].real, L[:, 10:].imag; b = np.empty((B, 4)); b[:, 0::2], b[:, 1::2] = base[:, 10:].real, base[:, 10:].imag
        for it in range(50):
            v = abs(V); n = V / v; Ip = cur * n; q = np.empty((B, 4)); q[:, 0::2], q[:, 1::2] = Ip.real, Ip.imag; y = np.empty((B, 4)); y[:, 0::2], y[:, 1::2] = V.real, V.imag
            g = y - b - (H @ q[:, :, None])[:, :, 0]
            if abs(g).max() < 1e-12: break
            K = np.zeros((B, 4, 4))
            for j in range(2):
                a, nr, ni, w = cur[:, j], n[:, j].real, n[:, j].imag, v[:, j]; d11, d12, d22 = (1 - nr * nr) / w, -nr * ni / w, (1 - ni * ni) / w
                K[:, 2 * j, 2 * j], K[:, 2 * j, 2 * j + 1] = a.real * d11 - a.imag * d12, a.real * d12 - a.imag * d22; K[:, 2 * j + 1, 2 * j], K[:, 2 * j + 1, 2 * j + 1] = a.imag * d11 + a.real * d12, a.imag * d12 + a.real * d22
            y = y - np.linalg.solve(np.eye(4) - H @ K, g[:, :, None])[:, :, 0]; V = y[:, 0::2] + 1j * y[:, 1::2]
        else: raise ArithmeticError('plant voltages not solved')
        return base + (L @ q[:, :, None])[:, :, 0], ej, Ip

    def rhs(self, X, Z, s, ue=0.0, uq=0.0, full=False):
        """dX/dt. ue: extra exciter input (p.u. voltage, ten machines); uq: extra reactive current command (p.u. of rating, two plants)."""
        o = self.o; dX = np.zeros_like(X); w = X[:, IX['speed']] / W0; Eq, Ed = X[:, IX['Eqp']], X[:, IX['Edp']]; efd = X[:, IX['Efd']]
        if o['exciter_limits']: efd = np.where(self.has_e, np.clip(efd, o['EMIN'], o['EMAX']), efd)
        V, ej, Ipl = self.network(X, Z, s); v = V[:, :10] / ej; vq, vd = v.real, -v.imag; Id, Iq = (Eq - vq) / self.xdp, (vd - Ed) / self.xqp; Pe = (vd * Id + vq * Iq) * self.on
        # governor and turbine (TGOV1)
        gv = o['governor']; Pm = self.Pref
        if gv:
            vl, tb = np.clip(X[:, IX['valve']], gv['VMIN'], gv['VMAX']), X[:, IX['turbine']]; Pm = tb + gv['T2'] / gv['T3'] * (vl - tb); dv = (self.Pref - w / gv['R'] - vl) / gv['T1']
            dv = np.where(((vl >= gv['VMAX']) & (dv > 0)) | ((vl <= gv['VMIN']) & (dv < 0)), 0, dv); dX[:, IX['valve']] = dv * self.on; dX[:, IX['turbine']] = (vl - tb) / gv['T3'] * self.on
        # machine
        dX[:, IX['angle']] = X[:, IX['speed']]; dX[:, IX['speed']] = W0 * (Pm - Pe - self.D * w) / (2 * self.H) * self.on
        dX[:, IX['Eqp']] = (efd - Eq - (self.xd - self.xdp) * Id) / self.Tdo * self.on; dX[:, IX['Edp']] = (-Ed + (self.xq - self.xqp) * Iq) / self.Tqo * self.on * self.has_q
        # stabiliser and exciter
        on = self.on * self.has_e; v1 = self.KP * w - X[:, IX['pss1']]; r1, r2 = self.T1 / self.T2, self.T3 / self.T4; v2 = r1 * v1 + X[:, IX['pss2']]; v3 = r2 * v2 + X[:, IX['pss3']]
        dX[:, IX['pss1']], dX[:, IX['pss2']], dX[:, IX['pss3']] = v1 / self.Tw * on, ((1 - r1) * v1 - X[:, IX['pss2']]) / self.T2 * on, ((1 - r2) * v2 - X[:, IX['pss3']]) / self.T4 * on
        if o['pss_limits']: v3 = np.clip(v3, o['PMIN'], o['PMAX'])
        de = (self.KA * (self.Vref - abs(V[:, :10]) + v3 + ue) - efd) / self.TA
        if o['exciter_limits']: de = np.where(((efd >= o['EMAX']) & (de > 0)) | ((efd <= o['EMIN']) & (de < 0)), 0, de)
        dX[:, IX['Efd']] = de * on
        # plants
        Vp = V[:, 10:]; vf, r, ip, iq = (X[:, IX[k]] for k in ('Vf', 'reactive', 'Ip', 'Iq')); err = self.vm - vf; low = np.maximum(vf if o['filtered_voltage'] else abs(Vp), .01); ipc = self.P / low; dr = np.where(self.volt, o['KVI'] * err, (self.Q / low - r) / o['TIQ'])
        uq = np.clip(uq, -o['EXTRA'], o['EXTRA']); iqc = r + np.where(self.volt, o['KVP'] * err, 0) + uq; top = np.inf
        if o['dip_logic']: iqc = iqc + o['KQV'] * (err - np.clip(err, -o['DB'], o['DB'])); dr = np.where((vf < o['VDIP']) | (vf > o['VUP']), 0, dr)
        if o['current_limit']:
            if o['reactive_first']: top = o['IMAX']; iqc = np.clip(iqc, -top, top); ipc = np.minimum(ipc, np.sqrt(np.maximum(top ** 2 - iqc ** 2, 0)))
            else: ipc = np.minimum(ipc, o['IMAX']); top = np.sqrt(np.maximum(o['IMAX'] ** 2 - ipc ** 2, 0)); iqc = np.clip(iqc, -top, top)
            dr = np.where(self.volt & (((r >= top) & (dr > 0)) | ((r <= -top) & (dr < 0))), 0, dr)
        dip = (ipc - ip) / o['TG']
        if o['dip_logic']: dip = np.minimum(dip, o['RRPWR'])
        dX[:, IX['Vf']], dX[:, IX['reactive']], dX[:, IX['Ip']], dX[:, IX['Iq']] = (abs(Vp) - vf) / o['TRV'], dr, dip, (iqc - iq) / o['TG']
        if o['pll']: e = (Vp * np.exp(-1j * X[:, IX['pll']])).imag; dX[:, IX['pll']] = o['pll'][0] * e + X[:, IX['pll_int']]; dX[:, IX['pll_int']] = o['pll'][1] * e
        if full: return dX, dict(V=V, Pe=Pe, Pm=Pm * self.on, pss=v3 * on, plant_power=Vp * Ipl.conj(), pll_speed=dX[:, IX['pll']])
        return dX

    def clip(self, X):
        """States that must not pass their limits are held there after every step."""
        o = self.o
        if o['exciter_limits']: X[:, IX['Efd']] = np.where(self.has_e, np.clip(X[:, IX['Efd']], o['EMIN'], o['EMAX']), X[:, IX['Efd']])
        if o['governor']: X[:, IX['valve']] = np.clip(X[:, IX['valve']], o['governor']['VMIN'], o['governor']['VMAX'])
        return X

    def frequency(self, X):
        """Average speed (Hz deviation) of the connected machines, weighted by inertia."""
        h = self.on * self.H * self.size; return (X[:, IX['speed']] * h).sum(1) / h.sum(1) / 2 / np.pi

    def run(self, tend=20.0, dt=.002, out=.01, signal=None, hold=.02, start=None):
        """Fixed-step Runge-Kutta. signal(t, X, V) -> (ue, uq), held for `hold` seconds. Events fall on whole steps. Extremes are taken at every step. start: other starting states."""
        n, every = int(round(tend / dt)), int(round(out / dt)); X = (self.x0 if start is None else start).copy(); B = len(X); Z, s = self.Z0.copy(), self.s0.copy(); non, noff = np.round(self.t_on / dt), np.round(self.t_off / dt); ue = np.zeros((B, 10)); uq = np.zeros((B, 2)); nh = max(1, int(round(hold / dt)))
        rec = {k: [] for k in ('X', 'V', 'Pe', 'Pm', 'pss', 'plant_power', 'pll_speed')}; ext = dict(low=np.full(B, np.inf), low_one=np.full(B, np.inf), high_one=np.full(B, -np.inf), spread=np.zeros(B), spread_change=np.zeros(B), Efd=np.zeros((B, 2)), pss=np.zeros((B, 2)), valve=np.zeros((B, 2)), current=np.zeros(B), sync=np.full(B, np.nan))
        ext['Efd'][:, 0] = ext['pss'][:, 0] = ext['valve'][:, 0] = np.inf; ext['Efd'][:, 1] = ext['pss'][:, 1] = ext['valve'][:, 1] = -np.inf; h = self.on * self.H * self.size; on = self.on > 0; nan = lambda a: np.where(on, a, np.nan)
        for q in range(n + 1):
            a, b = q == non, q == noff
            if a.any(): Z[a] = self.Z1[a]; s[a] = self.s1[a]
            if b.any(): Z[b] = self.Z0[b]
            if signal and q % nh == 0: ue, uq = signal(q * dt, X, self.network(X, Z, s)[0])
            k1, y = self.rhs(X, Z, s, ue, uq, full=True); w = X[:, IX['speed']] / 2 / np.pi; f = self.frequency(X); an = X[:, IX['angle']]; av = (an * h).sum(1) / h.sum(1)
            ext['low'] = np.minimum(ext['low'], f); ext['low_one'] = np.minimum(ext['low_one'], np.nanmin(nan(w), 1)); ext['high_one'] = np.maximum(ext['high_one'], np.nanmax(nan(w), 1)); after = q >= np.where(np.isfinite(non), non, 0); da = an - self.x0[:, IX['angle']]
            for key, val in (('spread', an), ('spread_change', da)): ext[key] = np.where(after, np.maximum(ext[key], np.nanmax(nan(val), 1) - np.nanmin(nan(val), 1)), ext[key])
            lost = np.isnan(ext['sync']) & (np.nanmax(abs(nan(an) - av[:, None]), 1) > np.pi); ext['sync'][lost] = q * dt
            for key, val in (('Efd', X[:, IX['Efd']][:, :9]), ('pss', y['pss'][:, :9]), ('valve', X[:, IX['valve']])): c = on[:, :val.shape[1]]; ext[key][:, 0] = np.minimum(ext[key][:, 0], np.where(c, val, np.inf).min(1)); ext[key][:, 1] = np.maximum(ext[key][:, 1], np.where(c, val, -np.inf).max(1))
            ext['current'] = np.maximum(ext['current'], (np.hypot(X[:, IX['Ip']], X[:, IX['Iq']]) * (s > 0)).max(1))
            if q % every == 0:
                rec['X'].append(X.copy()); [rec[k].append(y[k]) for k in y]
            if q == n: break
            k2 = self.rhs(X + dt / 2 * k1, Z, s, ue, uq); k3 = self.rhs(X + dt / 2 * k2, Z, s, ue, uq); k4 = self.rhs(X + dt * k3, Z, s, ue, uq); X = self.clip(X + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4))
            if not np.isfinite(X).all(): raise ArithmeticError(f'solver stopped at {q * dt:.3f} s (this is a solver failure, not grid instability)')
        r = {k: np.stack(v, 1) for k, v in rec.items()}; r['t'] = np.arange(len(rec['X'])) * out; r['f'] = np.stack([self.frequency(x) for x in rec['X']], 1); r['ext'] = ext; return r

    def linear(self, step=1e-6):
        """State matrix of the first run at rest, by central differences, for the states that are in use."""
        o = self.o; use = np.zeros(NX, bool); on = self.on[0] > 0; e = on & self.has_e
        for s in NAMES: use[IX[s]] = on & (self.has_q if s == 'Edp' else True) if s in ('angle', 'speed', 'Eqp', 'Edp') else (on & bool(o['governor']) if s in ('valve', 'turbine') else e)
        for s in PLANT: use[IX[s]] = bool(o['pll']) if s.startswith('pll') else True
        k = np.where(use)[0]; X = np.repeat(self.x0[:1], 2 * len(k), 0); X[np.arange(len(k)), k] += step; X[len(k) + np.arange(len(k)), k] -= step; g = self._pick(0); n = len(X)
        for s in ('on', 'Pref', 'Vref', 'Efd0', 'P', 'Q', 'vm', 'volt', 'kbs', 'kbd'): setattr(g, s, np.repeat(getattr(g, s), n, 0))
        F = g.rhs(X, np.repeat(self.Z0[:1], n, 0), np.ones((n, 2))); names = [f'{s} bus {30 + i}' for s in NAMES for i in range(10)] + [f'{s} plant {G.PLANT_BUS[i]}' for s in PLANT for i in range(2)]
        return ((F[:len(k)] - F[len(k):]) / (2 * step))[:, k].T, [names[i] for i in k]
