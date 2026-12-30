"""Grid model version 1 (D-063, D-073): 39-bus grid with two solar plants, nine PSS and exciters; many runs at once.
Plan: 06_Documenttaion/pss_drl_plan.md, sections 1 and 1.7. Values, sources and confidence: PARAMETERS.md. Base: step4_grid/grid4.py (accepted, unchanged).
Data and power flow come from step2_points/grid.py (neDataPST.m, 84 and 32.3 Mvar at buses 7 and 16).

Seven parts, each with its own switch; version 1 (all on) is the default:
    options()                       version 1
    options(hydro=False)            version 1 without the hydro governor
    options(**ALL_OFF)              the step 4 grid
    options(RRPWR=1.0)              any other value changed (here: slow return of the solar power)

States of one run: ten machines x (angle rad, speed rad/s, Eq', Ed', pss1, pss2, pss3, Efd, valve, turbine), then two plants x (measured voltage, reactive
control, active current, reactive current, loop angle rad, loop integral rad/s): 112. With the hydro governor one more, the last: gate of the plant at bus 30;
its 'valve' is then the slow part of the governor and its 'turbine' the state of the water column.
Machine order: buses 30 to 39. Speeds are deviations from 60 Hz in electrical rad/s, angles are electrical. Machine base: 1,000 MVA for all ten.
Currents of a plant are per unit of the part that is still connected."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'step2_points'))
import grid as G

W0, RATED, PLANT_BUS = G.W0, G.RATED, G.PLANT_BUS                             # RATED: each plant, in 100 MVA
BUS, PB = np.arange(29, 39), np.array(PLANT_BUS) - 1                          # positions of the machine buses and of the plants' grid buses
_d = G.data(); LOADS = np.where(_d['bus'][:, 5] != 0)[0]
NAMES = ('angle', 'speed', 'Eqp', 'Edp', 'pss1', 'pss2', 'pss3', 'Efd', 'valve', 'turbine'); PLANT = ('Vf', 'reactive', 'Ip', 'Iq', 'pll', 'pll_int')
IX = {s: slice(10 * i, 10 * i + 10) for i, s in enumerate(NAMES)}; IX.update({s: slice(100 + 2 * i, 102 + 2 * i) for i, s in enumerate(PLANT)}); NX = 112; GATE = 112
STATE_NAMES = [f'{s} bus {30 + i}' for s in NAMES for i in range(10)] + [f'{s} plant {b}' for s in PLANT for b in PLANT_BUS] + ['gate bus 30']

# ---------------------------------------------------------------- values of the step 4 grid
BASE = dict(R=.05, T1=.5, T2=2.5, T3=7.5, VMIN=0.0,                                                     # governor and steam turbine (TGOV1, set S)
            EMAX=5.64, EMIN=-4.53, PMAX=5.0, PMIN=-5.0,                                                 # exciter and PSS limits
            IMAX=G.IMAX, TG=G.TG, TRV=G.TRV, TIQ=G.TIQ, KVP=G.KVP, KVI=G.KVI, pll=(60.0, 1400.0),       # solar plants
            VDIP=.9, VUP=1.1, KQV=2.0, DB=.1, RRPWR=10.0, EXTRA=.3,
            low_load=.3)                                                                                # below this voltage a constant-current load is an impedance (ASSUMPTION)
# ---------------------------------------------------------------- the seven parts of version 1
RATING = np.array([1200, 560, 870, 950, 540, 690, 800, 620, 880, 5000]) / 1000                          # turbine ratings, buses 30 to 39, in 1,000 MVA
RESPONDS = np.array([1, 0, 0, 1, 1, 0, 1, 0, 0, .5])                                                    # share with governor: none at the nuclear buses, half at bus 39
HYDRO = dict(RT=.35, TR=6.3, TW=1.3, TG=.5)                                                             # temporary droop, its time, water time, gate servo
NET = dict(xm=.09, rc=.011, xc=.027, bc=.069, xu=.06)                                                   # main transformer, collector, unit transformers; plant rating
PRC029 = dict(over=((1.2, 0.0), (1.1, 1.0)), under=((.9, 6.0), (.7, 3.0), (.5, 1.2), (.25, .32)), window=1 / 60, mean=True)   # voltage above/below, seconds until the trip; mean: true average over the last `window` seconds (D-073)
WATCH = dict(PRC029, act=False)                                                                         # protection switched off: 'trip' is then only the time at which it would have tripped
LAG = dict(PRC029, mean=False)                                                                          # comparison only: first-order lag with this time constant, the first version of 29 December 2026
PARTS = {'bus39': (dict(D39=0.0), dict(D39=None)),                                                      # part: (on, off)
         'by_type': (dict(gain=RATING * RESPONDS, VMAX=np.where(RESPONDS > 0, 1.05 * RATING, 1.05)), dict(gain=np.ones(10), VMAX=np.full(10, 1.05))),
         'dead_band': (dict(dead_band=.036), dict(dead_band=0.0)),
         'hydro': (dict(hydro=HYDRO), dict(hydro=None)),
         'loads': (dict(load_I=1.0), dict(load_I=0.0)),
         'connection': (dict(net=NET), dict(net=None)),
         'protection': (dict(trip=PRC029), dict(trip=None))}
ALL_OFF = {k: False for k in PARTS}
SHORT = 1e4                                                                                             # susceptance of a short circuit, p.u. on 100 MVA
EVENTS = {'loss400': dict(kind='loss', plant=0, MW=400, t=1.0), 'loss6': dict(kind='loss', plant=0, share=1.0, t=1.0),        # events of the checks (D-063, D-073)
          'dip16': dict(kind='dip', plant=1, volt=.5, length=.15, t=1.0), 'short16': dict(kind='short', bus=16, line=(16, 17), length=.1, t=1.0),       # short16: hard case, plant 16 trips
          'short26': dict(kind='short', bus=26, line=(26, 27), length=.1, t=1.0),                                                        # the main short circuit
          'short2': dict(kind='short', bus=2, line=(2, 3), length=.1, t=1.0)}                                                            # candidate for a second place, Python only


def options(**change):
    """Option set of version 1. A part's name with True or False switches it; any other name or value changes a value, e.g. dead_band=.017, RRPWR=1.0.
    load_tol: how exactly the load voltages are solved (p.u.). Check only: pll=None lets the plant current follow the voltage angle at once, as ANDES does."""
    o = dict(BASE, load_tol=1e-6)
    for k, (on, off) in PARTS.items():
        if k in change and not isinstance(change[k], bool): assert k in on, f'{k} can only be switched with True or False'; o.update(on); continue                  # dead_band and hydro are also names of values
        o.update(on if change.pop(k, True) else off)
    unknown = set(change) - set(o); assert not unknown, f'unknown option {unknown}'; return dict(o, **change)


# ---------------------------------------------------------------- operating points
SHARE = np.zeros(39); SHARE[29:] = G.flow(_d)['Sg'][29:].real                                           # generator outputs without solar power
U = np.random.default_rng(5151).uniform([0, 0, .9], [1, 1, 1.1], (30, 3))                               # step 2's test points


def point(name, mode='Q'):
    """T01..T30 of step 2; S.. = the same with the generators at buses 35 and 36 disconnected. mode: Q constant reactive power, V voltage control.
    A free point: dict(name, plant=(share, share), load, off=(), mode), optional pss_out=(bus, ...)."""
    a, b, l = U[int(name[1:]) - 1]; return dict(name=name, plant=(a, b), load=l, off=(35, 36) if name[0] == 'S' else (), mode=mode)


def power_flow(p):
    vset = [abs(G.flow(_d, p['load'], (0, 0), (), SHARE)['V'][j]) for j in PB] if p['mode'] == 'V' else None
    pf = G.flow(_d, p['load'], tuple(np.array(p['plant']) * RATED), p['off'], SHARE, vset)
    if not pf['ok']: raise RuntimeError(f"no power-flow solution at {p['name']}")
    return pf


class Average:
    """True average of a voltage over the last `window` seconds. Between two time steps the voltage is a straight line; where it jumps (event, trip), the values just before and just after are both used."""

    def __init__(self, first, window, dt):
        w = window / dt; m = int(np.ceil(w - 1e-9)); part = np.minimum(1, w - np.arange(m)); self.w_end, self.w_start = part * (1 - part / 2) / w, part ** 2 / 2 / w       # the last m steps, newest first; the oldest counts only in part
        self.end = np.repeat(first[None], m, 0); self.start, self.now = self.end.copy(), first                                                                         # voltage at the end and at the start of these steps; now: start of the coming step

    def next(self, before, after):
        """Reading one time step later. before, after: voltage just before and just after this moment."""
        self.end, self.start, self.now = np.concatenate([before[None], self.end[:-1]]), np.concatenate([self.now[None], self.start[:-1]]), after
        return np.tensordot(self.w_end, self.end, 1) + np.tensordot(self.w_start, self.start, 1)


class Grid:
    """runs: list of (point, event). Events (t = 1 s if not given):
    None
    dict(kind='loss', plant=0|1, MW=400)  or share=0..1      part of a plant disconnected at once; MW counts at the 345 kV bus before the event
    dict(kind='dip', plant=0|1, volt=.5, length=.15)          reactance to earth at the plant's grid bus; b=... gives its susceptance directly
    dict(kind='short', bus=26, line=(26, 27), length=.1)      short circuit, cleared by switching the line off
    dict(kind='shunt', bus=16, b=...)                         check only: reactance (b > 0) or capacitor (b < 0) to earth that stays"""
    PER_RUN = ('x0', 'on', 'Pref', 'Vref', 'Efd0', 'P', 'Q', 'vm', 'volt', 'V0L', 'PL', 'KP', 'kbs', 'kbd', 's0')

    def __init__(self, runs, opt=None):
        self.runs, self.o, B = runs, dict(opt or options()), len(runs); m, e, p = _d['mac_con'], _d['exc_con'], _d['pss_con']; assert (m[:, 4] == 0).all(), 'armature resistance is taken as zero'
        self.xd, self.xdp, self.Tdo, self.xq, self.xqp, self.H = (m[:, c] for c in (5, 6, 8, 10, 11, 15)); self.D = m[:, 16].copy(); self.size = m[:, 2] / G.M.SB
        if self.o['D39'] is not None: self.D[9] = self.o['D39']
        self.has_q = m[:, 18] == 3; self.Tqo = np.where(self.has_q, m[:, 13], 1.0); self.has_e = np.arange(10) < 9                       # no T'qo at bus 30; no exciter and PSS at bus 39
        z = lambda a, c: np.r_[a[:, c], 1.0]; self.KA, self.TA = z(e, 5) * self.has_e, z(e, 6); self.KP0, self.Tw, self.T1, self.T2, self.T3, self.T4 = (z(p, c) for c in (2, 3, 4, 5, 6, 7)); self.KP0 = self.KP0 * self.has_e
        self.bs, self.bd = (1 / self.xdp + 1 / self.xqp) / 2, (1 / self.xdp - 1 / self.xqp) / 2
        self.nL = len(LOADS) if self.o['load_I'] else 0; self.mon = 12 + self.nL                                                            # nodes in use: machines, plants, loads, grid buses 6 and 16
        self.terminal = np.array([41, 44]) if self.o['net'] else PB; self.node = np.r_[BUS, self.terminal, LOADS[:self.nL], PB]
        cache = {}; keys = [repr(sorted((k, str(v)) for k, v in r[0].items())) for r in runs]
        for k, r in zip(keys, runs):
            if k not in cache: cache[k] = self._start(r[0])
        c = [cache[k] for k in keys]
        for s in ('x0', 'on', 'Pref', 'Vref', 'Efd0', 'P', 'Q', 'vm', 'volt', 'V0L', 'PL', 'KP'): setattr(self, s, np.stack([x[s] for x in c]))
        self.pf = [x['pf'] for x in c]; self.kbs, self.kbd = self.on * self.size * self.bs, self.on * self.size * self.bd; self.weight = self.on * self.H * self.size
        self.start_grid = np.stack([abs(q['V'][PB]) for q in self.pf]); self.s0 = np.ones((B, 2)); self.s1 = self.s0.copy()                  # s: connected share of each plant
        self.Z0 = np.stack([x['Z'] for x in c]); self.Z1, self.Z2 = self.Z0.copy(), self.Z0.copy(); self.t_on, self.t_off, self.shunt = np.full(B, np.inf), np.full(B, np.inf), np.zeros(B)
        for i, (_, ev) in enumerate(runs):
            if ev: self._event(i, ev, c[i]['Yn'])

    # ------------------------------------------------------------ start and events
    def _reduce(self, Yn):
        """Impedances between the nodes in use."""
        return np.linalg.inv(Yn)[np.ix_(self.node, self.node)]

    def _start(self, p):
        """Power flow, network and resting state of one operating point."""
        o, k = self.o, self.size; pf = power_flow(p); on = np.array([b + 1 not in p['off'] for b in BUS]).astype(float); V = pf['V']
        Yn = pf['Y'] + np.diag((pf['bus'][:, 5] - 1j * pf['bus'][:, 6]) / abs(V) ** 2); extra = np.setdiff1d(np.where(abs(pf['Sg']) > 1e-8)[0], BUS)      # loads as impedances; the constant-current part is added in network()
        Yn[extra, extra] -= pf['Sg'][extra].conj() / abs(V[extra]) ** 2; Yn[BUS, BUS] += -1j * on * k * self.bs                                      # the source at bus 29, as in step 2; machines
        Vt, St = V[PB], pf['plant'] + 1j * pf['qplant']                                                                                               # voltage and power at the terminals of the converters
        if o['net']:                                                                    # grid bus - main transformer - collector (pi) - unit transformers - terminals; nodes 39 to 44
            n = o['net']; Y = np.zeros((45, 45), complex); Y[:39, :39] = Yn; ym, yc, yu, yb = RATED / (1j * n['xm']), RATED / (n['rc'] + 1j * n['xc']), RATED / (1j * n['xu']), 1j * n['bc'] / 2 * RATED
            for q in range(2):
                a, n1, n2, n3 = PB[q], 39 + 3 * q, 40 + 3 * q, 41 + 3 * q
                for f, t, y in ((a, n1, ym), (n1, n2, yc), (n2, n3, yu)): Y[f, f] += y; Y[t, t] += y; Y[f, t] -= y; Y[t, f] -= y
                Y[n1, n1] += yb; Y[n2, n2] += yb
            Yn = Y; I = (St / Vt).conj(); V1 = Vt + I / ym; I = I + yb * V1; V2 = V1 + I / yc; I = I + yb * V2; Vt = V2 + I / yu; St = Vt * I.conj()
        I = (pf['Sg'][BUS] / V[BUS]).conj() / k; dl = np.angle(V[BUS] + 1j * self.xq * I) * on; v, i = V[BUS] * np.exp(-1j * dl), I * np.exp(-1j * dl); vq, vd, iq, id_ = v.real, -v.imag, i.real, -i.imag
        Eq, Ed = (vq + self.xdp * id_) * on, (vd - self.xqp * iq) * on * self.has_q; Efd = Eq + (self.xd - self.xdp) * id_ * on; Pm = (vd * id_ + vq * iq) * on
        x = np.zeros(NX + (1 if o['hydro'] else 0)); vm = abs(Vt); P, Q = St.real / RATED, St.imag / RATED
        for s, val in dict(angle=dl, Eqp=Eq, Edp=Ed, Efd=Efd, valve=Pm, turbine=Pm, Vf=vm, reactive=Q / vm, Ip=P / vm, Iq=Q / vm, pll=np.angle(Vt)).items(): x[IX[s]] = val
        if o['hydro']: x[IX['valve']][0], x[IX['turbine']][0], x[GATE] = (1 - o['R'] / o['hydro']['RT']) * Pm[0], 3 * Pm[0], Pm[0]
        KP = self.KP0 * np.array([b + 1 not in p.get('pss_out', ()) for b in BUS]); Vref = abs(V[BUS]) + np.where(self.KA > 0, Efd / np.where(self.KA > 0, self.KA, 1), 0)
        return dict(x0=x, on=on, Pref=Pm, Vref=Vref, Efd0=Efd, P=P, Q=Q, vm=vm, volt=np.array([c == 'V' for c in pf['control']]), KP=KP, V0L=abs(V[LOADS]), PL=pf['bus'][LOADS, 5], Z=self._reduce(Yn), Yn=Yn, pf=pf)

    def _event(self, i, ev, Yn):
        self.t_on[i] = ev.get('t', 1.0); kind = ev['kind']; j = ev.get('plant')
        if kind == 'loss': self.s1[i, j] = 1 - (ev['MW'] / 100 / self.pf[i]['plant'][j] if 'MW' in ev else ev.get('share', 1.0)); assert -1e-12 < self.s1[i, j] < 1, 'the plant does not give this much power'; return
        at = PB[j] if kind == 'dip' else ev['bus'] - 1

        def with_shunt(b): Y = Yn.copy(); Y[at, at] += -1j * b; return self._reduce(Y)
        if kind == 'dip' and 'b' not in ev:                                             # size of the reactance: the grid bus has the voltage 'volt' in the first instant
            one = self._pick(i); gap = lambda lb: abs(one.network(one.x0, with_shunt(np.exp(lb))[None], one.s0)[0][0, self.mon + j]) - ev['volt']; b = np.exp(brentq(gap, np.log(1e-2), np.log(1e5), xtol=1e-12))
        else: b = SHORT if kind == 'short' else ev['b']
        self.shunt[i] = b; self.Z1[i] = with_shunt(b)
        if kind != 'shunt': self.t_off[i] = self.t_on[i] + ev['length']
        if kind == 'short' and ev.get('line'):
            row = [r for r in _d['line'] if {int(r[0]), int(r[1])} == set(ev['line'])]; assert len(row) == 1, 'line not found'; two = np.ix_([int(row[0][0]) - 1, int(row[0][1]) - 1], [int(row[0][0]) - 1, int(row[0][1]) - 1])
            Y = Yn.copy(); Y[two] -= G.M.ybus(np.array(row))[two]; self.Z2[i] = self._reduce(Y)

    def _pick(self, i, copies=1):
        """The same grid with run i only, `copies` times, without its event."""
        g = object.__new__(Grid); g.__dict__.update(self.__dict__); g.__dict__.pop('VL', None); g.__dict__.pop('Jload', None); g.o = dict(self.o)
        for s in self.PER_RUN: setattr(g, s, np.repeat(getattr(self, s)[i:i + 1], copies, 0))
        return g

    def start_problems(self, i):
        """Limits that the start point of run i already passes: list of (bus, 'field' or 'valve', needed value, limit). Empty = the point can start."""
        on = self.on[i] > 0; o = self.o
        return [(30 + b, 'field', float(self.Efd0[i, b]), o['EMAX']) for b in range(9) if on[b] and self.Efd0[i, b] > o['EMAX']] + [(30 + b, 'valve', float(self.Pref[i, b]), float(o['VMAX'][b])) for b in range(10) if on[b] and self.Pref[i, b] > o['VMAX'][b] + 1e-9]

    # ------------------------------------------------------------ network
    def network(self, X, Z, s):
        """Voltages at the nodes in use, solved exactly. Returns them with the rotor frame factors and the plant currents (network frame, 100 MVA)."""
        if not self.nL: return self._solve(X, Z, s, None)
        part, V0 = self.o['load_I'], self.V0L; VL = getattr(self, 'VL', None); VL = V0 + 0j if VL is None or VL.shape != V0.shape else VL; load = slice(12, 12 + self.nL)
        for it in range(60):                                                            # constant-current loads: Newton steps with a stored matrix, renewed when they get slow
            a = np.maximum(abs(VL), self.o['low_load']); extra = self.PL * VL * (1 / V0 ** 2 - (part / (V0 * a) + (1 - part) / V0 ** 2)); r = self._solve(X, Z, s, extra); d = r[0][:, load] - VL
            if abs(d).max() < self.o['load_tol']: self.VL = VL; return r
            J = getattr(self, 'Jload', None)
            if J is None or len(J) != len(VL) or it in (4, 12, 30): J = self.Jload = self._load_matrix(Z, VL)
            q = (J @ np.concatenate([d.real, d.imag], 1)[:, :, None])[:, :, 0]; VL = VL + q[:, :self.nL] + 1j * q[:, self.nL:]
        VL = VL.copy()                                                                  # second way, for voltages far below normal (generators out of step), where the steps jump across the corner at low_load
        for i in np.where(abs(d).max(1) >= self.o['load_tol'])[0]: VL[i] = self._load_newton(i, X, Z, s, VL[i])
        a = np.maximum(abs(VL), self.o['low_load']); r = self._solve(X, Z, s, self.PL * VL * (1 / V0 ** 2 - (part / (V0 * a) + (1 - part) / V0 ** 2)))
        if abs(r[0][:, load] - VL).max() < self.o['load_tol']: self.VL, self.second_way = VL, getattr(self, 'second_way', 0) + 1; return r
        raise ArithmeticError('load voltages not solved (a solver failure, not grid instability)')

    def _load_newton(self, i, X, Z, s, V):
        """Load voltages of run i: the same equations, solved by Newton steps with the exact slope and shortened steps. First from the last voltages; if that fails, from the
        solution with impedance loads, by lowering the corner step by step to low_load."""
        n, k, part = self.nL, slice(12, 12 + self.nL), self.o['load_I']; g = self._pick(i, 2 * n + 1); I = np.concatenate([np.zeros((1, n)), np.eye(n), 1j * np.eye(n)]).astype(complex); y = g._solve(np.repeat(X[i:i + 1], 2 * n + 1, 0), np.repeat(Z[i:i + 1], 2 * n + 1, 0), np.repeat(s[i:i + 1], 2 * n + 1, 0), I)[0][:, k]
        two = lambda c: np.concatenate([c.real, c.imag], -1); b = two(y[0]); H = (two(y[1:]) - b).T; P, V0 = self.PL[i], self.V0L[i]                       # voltages = b + H x load currents

        def gap(v, low, slope=False):
            u = v[:n] + 1j * v[n:]; w = abs(u); a = np.maximum(w, low); c = P * part * (1 / V0 ** 2 - 1 / (V0 * a)); F = v - b - H @ two(c * u)
            if not slope: return abs(F).max()
            q = np.where(w > low, P * part / (V0 * a ** 3), 0); x, y = u.real, u.imag; D = np.block([[np.diag(c + q * x * x), np.diag(q * x * y)], [np.diag(q * x * y), np.diag(c + q * y * y)]]); return F, np.eye(2 * n) - H @ D

        def newton(v, low):
            for _ in range(60):
                F, J = gap(v, low, True); e = abs(F).max()
                if e < .01 * self.o['load_tol']: return v
                step = np.linalg.solve(J, F); h = 1.0
                while h > 1e-4 and gap(v - h * step, low) > (1 - .1 * h) * e: h /= 2
                v = v - h * step
            return None
        low = self.o['low_load']; v = newton(two(V), low)
        if v is None:
            v = two(y[0])
            for q in np.geomspace(max(1.5, 2 * low), low, 40):
                new = newton(v, q); v = v if new is None else new
            if new is None: raise ArithmeticError('load voltages not solved (a solver failure, not grid instability)')
        return v[:n] + 1j * v[n:]

    def _load_matrix(self, Z, VL):
        """Inverse of (1 - network x slope of the load current); only the speed of the solution depends on it, not its value."""
        part, n, k = self.o['load_I'], self.nL, slice(12, 12 + self.nL); K = Z[:, k, k]; av = np.maximum(abs(VL), self.o['low_load']); x, y = VL.real / av, VL.imag / av; c1, c2 = self.PL / self.V0L ** 2 * part, self.PL * part / self.V0L
        a, b, d = c1 - c2 / av * (1 - x * x), c2 / av * x * y, c1 - c2 / av * (1 - y * y); kr, ki = K.real, K.imag; col = lambda q: q[:, None, :]
        return np.linalg.inv(np.eye(2 * n) - np.concatenate([np.concatenate([kr * col(a) - ki * col(b), kr * col(b) - ki * col(d)], 2), np.concatenate([ki * col(a) + kr * col(b), ki * col(b) + kr * col(d)], 2)], 1))

    def _solve(self, X, Z, s, extra):
        """Machines behind x'd and x'q (different values, so real and imaginary parts are solved together), plants as currents, extra: load currents."""
        ej = np.exp(1j * X[:, IX['angle']]); E = (X[:, IX['Eqp']] - 1j * X[:, IX['Edp']]) * ej; m = 1j * self.kbd * ej * ej; J = -1j * self.kbs * E - m * E.conj(); B = len(X); r = np.arange(20)
        M = Z[:, :10, :10] * m[:, None, :]; A = np.empty((B, 20, 20)); A[:, :10, :10] = -M.real; A[:, :10, 10:] = -M.imag; A[:, 10:, :10] = -M.imag; A[:, 10:, 10:] = M.real; A[:, r, r] += 1

        def solve(I):                                                                   # I: (B, 12, n) currents of machines and plants
            c = Z[:, :, :12] @ I + (0 if extra is None else Z[:, :, 12:12 + self.nL] @ extra[:, :, None]); y = np.linalg.solve(A, np.concatenate([c[:, :10].real, c[:, :10].imag], 1)); Vg = y[:, :10] + 1j * y[:, 10:]
            return np.concatenate([Vg, c[:, 10:] + Z[:, 10:, :10] @ (m[:, :, None] * Vg.conj())], 1)
        cur = RATED * s * (X[:, IX['Ip']] - 1j * X[:, IX['Iq']])
        if self.o['pll']: Ip = cur * np.exp(1j * X[:, IX['pll']]); return solve(np.concatenate([J, Ip], 1)[:, :, None])[:, :, 0], ej, Ip
        # check only (ANDES): the current follows the voltage angle at once; Newton on the two plant voltages
        I = np.zeros((B, 12, 5), complex); I[:, :10, 0] = J; I[:, 10, 1] = 1; I[:, 10, 2] = 1j; I[:, 11, 3] = 1; I[:, 11, 4] = 1j; load, extra = extra, None; L = solve(I)[:, :, 1:]; extra = load; base = solve(I[:, :, :1])[:, :, 0]
        two = lambda c: np.stack([c.real, c.imag], 2).reshape(B, 4); H = np.empty((B, 4, 4)); H[:, 0::2], H[:, 1::2] = L[:, 10:12].real, L[:, 10:12].imag; b = two(base[:, 10:12]); V = base[:, 10:12]; V = np.where(abs(V) > .2, V, self.vm * np.exp(1j * X[:, IX['pll']]))
        for _ in range(50):
            v = abs(V); n = V / v; Ip = cur * n; q = two(Ip); g = two(V) - b - (H @ q[:, :, None])[:, :, 0]
            if abs(g).max() < 1e-12: return base + (L @ q[:, :, None])[:, :, 0], ej, Ip
            K = np.zeros((B, 4, 4))
            for j in range(2):
                a, nr, ni, w = cur[:, j], n[:, j].real, n[:, j].imag, v[:, j]; d11, d12, d22 = (1 - nr * nr) / w, -nr * ni / w, (1 - ni * ni) / w
                K[:, 2 * j, 2 * j], K[:, 2 * j, 2 * j + 1] = a.real * d11 - a.imag * d12, a.real * d12 - a.imag * d22; K[:, 2 * j + 1, 2 * j], K[:, 2 * j + 1, 2 * j + 1] = a.imag * d11 + a.real * d12, a.imag * d12 + a.real * d22
            y = two(V) - np.linalg.solve(np.eye(4) - H @ K, g[:, :, None])[:, :, 0]; V = y[:, 0::2] + 1j * y[:, 1::2]
        raise ArithmeticError('plant voltages not solved (a solver failure, not grid instability)')

    # ------------------------------------------------------------ equations
    def rhs(self, X, Z, s, ue=0.0, uq=0.0, full=False):
        """dX/dt. ue: extra exciter input (p.u. voltage, ten machines); uq: extra reactive current command (p.u. of rating, two plants)."""
        o = self.o; dX = np.zeros_like(X); get = lambda k: X[:, IX[k]]; w = get('speed') / W0; Eq, Ed = get('Eqp'), get('Edp'); efd = np.where(self.has_e, np.clip(get('Efd'), o['EMIN'], o['EMAX']), get('Efd'))
        V, ej, Ipl = self.network(X, Z, s); v = V[:, :10] / ej; vq, vd = v.real, -v.imag; Id, Iq = (Eq - vq) / self.xdp, (vd - Ed) / self.xqp; Pe = (vd * Id + vq * Iq) * self.on
        # governors: dead band without a step, valve with limits, steam turbine with reheater
        band = o['dead_band'] / 60; ask = self.Pref - (w - np.clip(w, -band, band)) / o['R'] * o['gain']; vl, tb = np.clip(get('valve'), o['VMIN'], o['VMAX']), get('turbine')
        Pm = tb + o['T2'] / o['T3'] * (vl - tb); dv = (ask - vl) / o['T1']; dv = np.where(((vl >= o['VMAX']) & (dv > 0)) | ((vl <= o['VMIN']) & (dv < 0)), 0, dv); dX[:, IX['valve']] = dv * self.on; dX[:, IX['turbine']] = (vl - tb) / o['T3'] * self.on
        if o['hydro']:                                                                  # bus 30: gate = (1 + TR s) / (1 + TR RT/R s) / (1 + TG s) x ask; power = (1 - TW s) / (1 + TW s / 2) x gate
            h = o['hydro']; r = o['R'] / h['RT']; on = self.on[:, 0]; slow, water, top = X[:, IX['valve'].start], X[:, IX['turbine'].start], o['VMAX'][0]; y = np.clip(X[:, GATE], o['VMIN'], top); dy = (r * ask[:, 0] + slow - y) / h['TG']
            dX[:, GATE] = np.where(((y >= top) & (dy > 0)) | ((y <= o['VMIN']) & (dy < 0)), 0, dy) * on; dX[:, IX['valve'].start] = ((1 - r) * ask[:, 0] - slow) / (h['TR'] / r) * on; dX[:, IX['turbine'].start] = (3 * y - water) / (.5 * h['TW']) * on; Pm[:, 0] = water - 2 * y
        # machines
        dX[:, IX['angle']] = get('speed'); dX[:, IX['speed']] = W0 * (Pm - Pe - self.D * w) / (2 * self.H) * self.on
        dX[:, IX['Eqp']] = (efd - Eq - (self.xd - self.xdp) * Id) / self.Tdo * self.on; dX[:, IX['Edp']] = (-Ed + (self.xq - self.xqp) * Iq) / self.Tqo * self.on * self.has_q
        # PSS and exciters
        on = self.on * self.has_e; r1, r2 = self.T1 / self.T2, self.T3 / self.T4; v1 = self.KP * w - get('pss1'); v2 = r1 * v1 + get('pss2'); v3 = np.clip(r2 * v2 + get('pss3'), o['PMIN'], o['PMAX'])
        dX[:, IX['pss1']], dX[:, IX['pss2']], dX[:, IX['pss3']] = v1 / self.Tw * on, ((1 - r1) * v1 - get('pss2')) / self.T2 * on, ((1 - r2) * v2 - get('pss3')) / self.T4 * on
        de = (self.KA * (self.Vref - abs(V[:, :10]) + v3 + ue) - efd) / self.TA; dX[:, IX['Efd']] = np.where(((efd >= o['EMAX']) & (de > 0)) | ((efd <= o['EMIN']) & (de < 0)), 0, de) * on
        # solar plants: constant power, reactive power or voltage control, extra reactive current in a dip, reactive current first, limited return of the active current
        Vp = V[:, 10:12]; vf, r, ip, iq = (get(k) for k in ('Vf', 'reactive', 'Ip', 'Iq')); err = self.vm - vf; low = np.maximum(vf, .01); top = o['IMAX']
        iqc = r + np.where(self.volt, o['KVP'] * err, 0) + np.clip(uq, -o['EXTRA'], o['EXTRA']) + o['KQV'] * (err - np.clip(err, -o['DB'], o['DB'])); iqc = np.clip(iqc, -top, top); ipc = np.minimum(self.P / low, np.sqrt(np.maximum(top ** 2 - iqc ** 2, 0)))
        dr = np.where(self.volt, o['KVI'] * err, (self.Q / low - r) / o['TIQ']); dr = np.where((vf < o['VDIP']) | (vf > o['VUP']), 0, dr); dr = np.where(self.volt & (((r >= top) & (dr > 0)) | ((r <= -top) & (dr < 0))), 0, dr)
        dX[:, IX['Vf']], dX[:, IX['reactive']], dX[:, IX['Ip']], dX[:, IX['Iq']] = (abs(Vp) - vf) / o['TRV'], dr, np.minimum((ipc - ip) / o['TG'], o['RRPWR']), (iqc - iq) / o['TG']
        if o['pll']: e = (Vp * np.exp(-1j * get('pll'))).imag; dX[:, IX['pll']] = o['pll'][0] * e + get('pll_int'); dX[:, IX['pll_int']] = o['pll'][1] * e
        return (dX, dict(V=V, Pe=Pe, Pm=Pm * self.on, pss=v3 * on, plant_power=Vp * Ipl.conj(), pll_speed=dX[:, IX['pll']])) if full else dX

    def clip(self, X):
        """States that must not pass their limits are held there after every step."""
        o = self.o; X[:, IX['Efd']] = np.where(self.has_e, np.clip(X[:, IX['Efd']], o['EMIN'], o['EMAX']), X[:, IX['Efd']]); X[:, IX['valve']] = np.clip(X[:, IX['valve']], o['VMIN'], o['VMAX'])
        if o['hydro']: X[:, GATE] = np.clip(X[:, GATE], o['VMIN'], o['VMAX'][0])
        return X

    def opening(self, X):
        """Valve or gate position of the ten governors (1,000 MVA)."""
        v = X[..., IX['valve']].copy()
        if self.o['hydro']: v[..., 0] = X[..., GATE]
        return v

    def frequency(self, X):
        """Average speed (Hz deviation) of the connected machines, weighted by inertia."""
        return (X[:, IX['speed']] * self.weight).sum(1) / self.weight.sum(1) / 2 / np.pi

    # ------------------------------------------------------------ time runs
    def run(self, tend=20.0, dt=.002, out=.01, signal=None, hold=.02, start=None):
        """Fixed-step Runge-Kutta. signal(t, X, V) -> (ue, uq), held for `hold` seconds. Events fall on whole steps. start: other starting states.
        Returns the series every `out` seconds (X, V, Pe, Pm, pss, plant_power, pll_speed, reading = voltage that the protection reads, t, f) and in 'ext' the extremes over every step."""
        whole = lambda x: abs(x - round(x)) < 1e-6; assert whole(out / dt) and whole(hold / dt) and all(whole(t / dt) for t in np.r_[self.t_on, self.t_off] if np.isfinite(t)), 'the time step does not fit the event, output or command times'
        n, every, nh = int(round(tend / dt)), int(round(out / dt)), max(1, int(round(hold / dt))); X = (self.x0 if start is None else start).copy(); B = len(X); Z, s = self.Z0.copy(), self.s0.copy(); t_on, t_off = np.round(self.t_on / dt), np.round(self.t_off / dt); ue, uq = np.zeros((B, 10)), np.zeros((B, 2))
        rec = {k: [] for k in ('X', 'V', 'Pe', 'Pm', 'pss', 'plant_power', 'pll_speed', 'reading')}; on = self.on > 0; nan = lambda a: np.where(on, a, np.nan); wide = lambda a: np.nanmax(nan(a), 1) - np.nanmin(nan(a), 1); lowhigh = lambda *shape: np.stack([np.full(shape, np.inf), np.full(shape, -np.inf)], -1)
        ext = dict(low=np.full(B, np.inf), high=np.full(B, -np.inf), speed=lowhigh(B, 10), spread=np.zeros(B), spread_change=np.zeros(B), Efd=lowhigh(B, 10), pss=lowhigh(B, 10), opening=lowhigh(B, 10), current=np.zeros((B, 2)), sync=np.full(B, np.nan), grid_voltage=lowhigh(B, 2), reading=lowhigh(B, 2), reading_at=np.zeros((B, 2)), trip=np.full((B, 2), np.nan))
        table = self.o['trip']; read = self.start_grid.copy(); clock = np.zeros((B, 2, 6)); rows = table and [(1, a, T) for a, T in table['over']] + [(-1, a, T) for a, T in table['under']]
        average = Average(read, table['window'], dt) if table and table.get('mean') else None

        def widen(key, val): ext[key][..., 0] = np.minimum(ext[key][..., 0], val); ext[key][..., 1] = np.maximum(ext[key][..., 1], val)
        for q in range(n + 1):
            a, b = q == t_on, q == t_off; before = None
            if average and (a | b).any(): keep = {k: self.__dict__.get(k) for k in ('VL', 'Jload')}; before = abs(self.network(X, Z, s)[0][:, self.mon:self.mon + 2]); self.__dict__.update(keep)       # voltage just before the event
            if a.any(): Z[a] = self.Z1[a]; s[a] = self.s1[a]
            if b.any(): Z[b] = self.Z2[b]
            if signal and q % nh == 0: ue, uq = signal(q * dt, X, self.network(X, Z, s)[0])
            k1, y = self.rhs(X, Z, s, ue, uq, full=True); vg = abs(y['V'][:, self.mon:self.mon + 2])
            if table:                                                                   # protection at the grid bus: average voltage of the last cycle (or, for comparison, a lag), one clock per row; a clock starts again when the voltage returns
                if average: read = average.next(vg if before is None else np.where((a | b)[:, None], before, vg), vg)
                else: read = read + dt / table['window'] * (vg - read)
                ext['reading_at'] = np.where(read > ext['reading'][..., 1], q * dt, ext['reading_at']); widen('reading', read); gone = np.zeros((B, 2), bool)
                for m, (side, level, T) in enumerate(rows): hit = side * (read - level) > 0; clock[:, :, m] = np.where(hit, clock[:, :, m] + dt, 0); gone |= hit & (clock[:, :, m] > T) & (s > 0)
                if not table.get('act', True): ext['trip'] = np.where(gone & np.isnan(ext['trip']), q * dt, ext['trip']); gone[:] = False
                if gone.any(): ext['trip'][gone] = q * dt; s = np.where(gone, 0.0, s); k1, y = self.rhs(X, Z, s, ue, uq, full=True); vg = abs(y['V'][:, self.mon:self.mon + 2])
                if average: average.now = vg
            y['reading'] = read; f = self.frequency(X); an = X[:, IX['angle']]; after = q >= np.where(np.isfinite(t_on), t_on, 0); ext['low'], ext['high'] = np.minimum(ext['low'], f), np.maximum(ext['high'], f)
            for key, val in (('speed', X[:, IX['speed']] / 2 / np.pi), ('Efd', X[:, IX['Efd']]), ('pss', y['pss']), ('opening', self.opening(X)), ('grid_voltage', vg)): widen(key, val)
            for key, val in (('spread', an), ('spread_change', an - self.x0[:, IX['angle']])): ext[key] = np.where(after, np.maximum(ext[key], wide(val)), ext[key])
            lost = np.isnan(ext['sync']) & (np.nanmax(abs(nan(an) - ((an * self.weight).sum(1) / self.weight.sum(1))[:, None]), 1) > np.pi); ext['sync'][lost] = q * dt; ext['current'] = np.maximum(ext['current'], np.hypot(X[:, IX['Ip']], X[:, IX['Iq']]) * (s > 0))
            if q % every == 0: rec['X'].append(X.copy()); [rec[k].append(y[k]) for k in y]
            if q == n: break
            k2 = self.rhs(X + dt / 2 * k1, Z, s, ue, uq); k3 = self.rhs(X + dt / 2 * k2, Z, s, ue, uq); k4 = self.rhs(X + dt * k3, Z, s, ue, uq); X = self.clip(X + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4))
            if not np.isfinite(X).all(): raise ArithmeticError(f'solver stopped at {q * dt:.3f} s (a solver failure, not grid instability)')
        r = {k: np.stack(v, 1) for k, v in rec.items()}; r['t'] = np.arange(len(rec['X'])) * out; r['f'] = np.stack([self.frequency(x) for x in rec['X']], 1); r['ext'] = ext; return r

    # ------------------------------------------------------------ linear model
    def moving(self, i=0):
        """Which states of run i can move at all, for the switches in use."""
        o, on, n = self.o, self.on[i] > 0, self.x0.shape[1]; use = np.zeros(n, bool); has = dict.fromkeys(NAMES, on); has.update(Edp=on & self.has_q, Efd=on & self.has_e, valve=on & (o['gain'] > 0), turbine=on & (o['gain'] > 0)); has.update(dict.fromkeys(('pss1', 'pss2', 'pss3'), on & (self.KP[i] > 0)))
        for s in NAMES: use[IX[s]] = has[s]
        for s in PLANT: use[IX[s]] = bool(o['pll']) or not s.startswith('pll')
        if o['hydro']: use[GATE] = on[0] and o['gain'][0] > 0
        return use

    def linear(self, i=0, step=1e-6):
        """State matrix of run i at rest and the names of its states, by central differences. All states are shifted; those that never move are left out, and
        an error is raised if one of them would be driven by a state that is kept (this is how a forgotten state, as the hydro gate in the exploration, shows)."""
        assert not self.start_problems(i), f'run {i} starts above a limit'; n = self.x0.shape[1]; g = self._pick(i, 2 * n); g.o['load_tol'] = 1e-12; X = g.x0.copy(); k = np.arange(n); X[k, k] += step; X[n + k, k] -= step
        F = g.rhs(X, np.repeat(self.Z0[i:i + 1], 2 * n, 0), g.s0); A = ((F[:n] - F[n:]) / (2 * step)).T; use = self.moving(i); driven = abs(A[np.ix_(~use, use)]).max(1, initial=0) > 1e-6
        assert not driven.any(), f'states left out although they move: {[STATE_NAMES[j] for j in np.where(~use)[0][driven]]}'
        return A[np.ix_(use, use)], [STATE_NAMES[j] for j in np.where(use)[0]]


def swings(A, names=None, band=(.2, 3.0)):
    """Swings of a state matrix between two frequencies: list of (Hz, damping %, the states that take part most), least damped first."""
    w, v = np.linalg.eig(A); L = np.linalg.inv(v); f = w.imag / 2 / np.pi
    return sorted([(float(f[i]), float(-100 * w[i].real / abs(w[i])), ', '.join(names[j] for j in np.argsort(-abs(v[:, i] * L[i]))[:2]) if names else '') for i in np.where((f > band[0]) & (f < band[1]))[0]], key=lambda c: c[1])
