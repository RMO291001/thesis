"""39-bus linear model built only from neDataPST.m (own code, no toolbox). neData.mat is never opened here.

States per generator: angle (electrical rad), speed deviation (rad/s), Eq' (p.u.), [Ed' (p.u.)], PSS washout, PSS lead-lag 1,
PSS lead-lag 2, exciter output Efd (p.u.). Generators 1-10 are buses 30-39. Input u: exciter input of generators 1-9 (p.u.).
Machine quantities are on the machine base. Network equations are written in real numbers, so derivatives use the complex step.
"""
import re
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / '05_Thesis_Knowledge' / 'Paper2_data' / 'neDataPST.m'
SB, F0 = 100.0, 60.0
W0 = 2 * np.pi * F0


def read_data(path=DATA):
    """The numeric tables of the data file, plus the PSS constants defined as variables."""
    txt = re.sub(r'\.\.\.[^\n]*\n', ' ', path.read_text())                 # join continued rows
    txt = re.sub(r'%[^\n]*', '', txt)
    var = {k: float(v) for k, v in re.findall(r'\b(Tw|Tn1|Td1|Tn2|Td2|ymax|ymin)\s*=\s*(-?[\d.]+)', txt)}
    out = {}
    for name in ('bus', 'line', 'mac_con', 'exc_con', 'pss_con'):
        body = re.search(name + r'\s*=\s*\[(.*?)\]', txt, re.S).group(1)
        rows = [r.split() for r in re.split(r'[;\n]', body) if r.strip()]
        out[name] = np.array([[var[v] if v in var else float(v) for v in r] for r in rows])
    return out


def ybus(line, n=39, tap_on='from'):
    Y = np.zeros((n, n), complex)
    for r in line:
        f, t = int(r[0]) - 1, int(r[1]) - 1
        a = r[5] if r[5] else 1.0
        if tap_on == 'to':
            f, t = t, f
        y, c = 1 / (r[2] + 1j * r[3]), 0.5j * r[4]
        Y[f, f] += (y + c) / a ** 2; Y[t, t] += y + c; Y[f, t] -= y / a; Y[t, f] -= y / a
    return Y


def power_flow(d, load_div=1.0, tap_on='from', bus29_pv=True, tol=1e-12):
    """Newton power flow. load_div divides the reactive loads at buses 7 and 16. Reactive limits are checked, not enforced."""
    b = d['bus'].copy(); b[[6, 15], 6] /= load_div; kind = b[:, 9].astype(int).copy()
    if not bus29_pv: kind[28] = 3
    Y = ybus(d['line'], tap_on=tap_on) + np.diag(b[:, 7] + 1j * b[:, 8])
    S = b[:, 3] - b[:, 5] + 1j * (b[:, 4] - b[:, 6]); vm, va = b[:, 1].copy(), np.radians(b[:, 2])
    pv, pq = np.where(kind == 2)[0], np.where(kind == 3)[0]; pvpq = np.r_[pv, pq]
    for it in range(50):
        V = vm * np.exp(1j * va); I = Y @ V; mis = V * I.conj() - S
        g = np.r_[mis[pvpq].real, mis[pq].imag]
        if abs(g).max() < tol: break
        dVa = 1j * np.diag(V) @ (np.diag(I) - Y @ np.diag(V)).conj()
        dVm = np.diag(V) @ (Y @ np.diag(V / vm)).conj() + np.diag(I.conj()) @ np.diag(V / vm)
        J = np.block([[dVa[np.ix_(pvpq, pvpq)].real, dVm[np.ix_(pvpq, pq)].real],
                      [dVa[np.ix_(pq, pvpq)].imag, dVm[np.ix_(pq, pq)].imag]])
        s = np.linalg.solve(J, -g); va[pvpq] += s[:len(pvpq)]; vm[pq] += s[len(pvpq):]
    ok = bool(abs(g).max() < 1e-9); V = vm * np.exp(1j * va); Sg = V * (Y @ V).conj() + b[:, 5] + 1j * b[:, 6]
    lim = [int(k + 1) for k in np.where(kind != 3)[0] if not b[k, 11] - 1e-9 <= Sg[k].imag <= b[k, 10] + 1e-9]
    return dict(ok=ok, iterations=it, V=V, Sg=Sg, Y=Y, bus=b, kind=kind, outside_q_limits=lim)


def build(d, pf, stator='two_axis', exc_gain=None):
    """Linear model at the power-flow solution.
    stator: 'two_axis' x'q on the q-axis | 'xqp_eq_xdp' x'q replaced by x'd for every machine with a q-axis rotor winding
            (the switched-off option "make x'd=x'q" in PST's mac_tra.m)
    exc_gain: None = column 6 of exc_con."""
    m, e, p, V = d['mac_con'], d['exc_con'], d['pss_con'], pf['V']
    bus = m[:, 1].astype(int) - 1; k = m[:, 2] / SB; ra, xd, xdp, Tdo = m[:, 4], m[:, 5], m[:, 6], m[:, 8]
    xq, xqp, Tqo, H, D, typ = m[:, 10], m[:, 11].copy(), m[:, 13], m[:, 15], m[:, 16], m[:, 18].astype(int)
    has_q = typ == 3                                                        # type 2: no q-axis rotor winding
    if stator == 'xqp_eq_xdp': xqp[has_q] = xdp[has_q]
    xs = xqp                                                                # reactance on the q-axis of the stator equation
    KA, TA = e[:, 5].copy(), e[:, 6]
    if exc_gain is not None: KA[:] = exc_gain
    KP, Tw, T1, T2, T3, T4 = (p[:, c] for c in (2, 3, 4, 5, 6, 7))
    Yn = pf['Y'] + np.diag((pf['bus'][:, 5] - 1j * pf['bus'][:, 6]) / abs(V) ** 2)          # loads as admittance
    gen = np.zeros(39, bool); gen[bus] = True
    extra = np.where(~gen & (abs(pf['Sg']) > 1e-9))[0]                      # reactive supply at a bus without a machine
    Yn[extra, extra] -= (pf['Sg'][extra]).conj() / abs(V[extra]) ** 2
    # start values
    I = (pf['Sg'][bus] / V[bus]).conj() / k; Vt = V[bus]
    delta = np.angle(Vt + (ra + 1j * xq) * I)
    dq = lambda z, dl: (z.real * np.sin(dl) - z.imag * np.cos(dl), z.real * np.cos(dl) + z.imag * np.sin(dl))
    (vd, vq), (id_, iq) = dq(Vt, delta), dq(I, delta)
    Eq = vq + ra * iq + xdp * id_; Ed = vd + ra * id_ - xs * iq; Efd = Eq + (xd - xdp) * id_
    Pm = vd * id_ + vq * iq + ra * (id_ ** 2 + iq ** 2)
    # state list
    names, idx = [], {}
    for g in range(10):
        for s in ['angle', 'speed', 'Eqp'] + (['Edp'] if has_q[g] else []) + (['pss1', 'pss2', 'pss3', 'Efd'] if g < 9 else []):
            idx[s, g] = len(names); names.append(f'{s} G{g + 1} (bus {30 + g})')
    n = len(names); x0 = np.zeros(n)
    for g in range(10):
        x0[idx['angle', g]] = delta[g]; x0[idx['Eqp', g]] = Eq[g]
        if has_q[g]: x0[idx['Edp', g]] = Ed[g]
        if g < 9: x0[idx['Efd', g]] = Efd[g]
    Vref = abs(Vt[:9]) + Efd[:9] / KA
    G, Bn = Yn.real, Yn.imag; Yr = np.block([[G, -Bn], [Bn, G]])           # [Ir; Ii] = Yr [Vr; Vi]

    def f(x, u):
        ang = np.array([x[idx['angle', g]] for g in range(10)]); w = np.array([x[idx['speed', g]] for g in range(10)])
        eq = np.array([x[idx['Eqp', g]] for g in range(10)])
        ed = np.array([x[idx['Edp', g]] if has_q[g] else 0.0 for g in range(10)], dtype=x.dtype)
        sn, cs = np.sin(ang), np.cos(ang)
        M = Yr.astype(x.dtype).copy(); rhs = np.zeros(78, x.dtype)
        Z = ra ** 2 + xdp * xs
        # id, iq from E - v :  [ra -xs; xd' ra][id; iq] = [ed - vd; eq - vq]
        i_d = lambda a, b: (ra * a + xs * b) / Z
        i_q = lambda a, b: (-xdp * a + ra * b) / Z
        for g in range(10):
            j = bus[g]
            for col, (a, b) in ((j, (-sn[g], -cs[g])), (j + 39, (cs[g], -sn[g]))):        # -vd, -vq per unit Vr and Vi
                di, qi = (ra[g] * a + xs[g] * b) / Z[g], (-xdp[g] * a + ra[g] * b) / Z[g]
                M[j, col] -= k[g] * (di * sn[g] + qi * cs[g]); M[j + 39, col] -= k[g] * (-di * cs[g] + qi * sn[g])
            di, qi = i_d(ed, eq)[g], i_q(ed, eq)[g]
            rhs[j] += k[g] * (di * sn[g] + qi * cs[g]); rhs[j + 39] += k[g] * (-di * cs[g] + qi * sn[g])
        v = np.linalg.solve(M, rhs); vr, vi = v[bus], v[bus + 39]
        vd_, vq_ = vr * sn - vi * cs, vr * cs + vi * sn; Id, Iq = i_d(ed - vd_, eq - vq_), i_q(ed - vd_, eq - vq_)
        vt = np.sqrt(vr ** 2 + vi ** 2); Te = vd_ * Id + vq_ * Iq + ra * (Id ** 2 + Iq ** 2)
        dx = np.zeros(n, x.dtype)
        for g in range(10):
            dx[idx['angle', g]] = w[g]
            dx[idx['speed', g]] = W0 * (Pm[g] - Te[g] - D[g] * w[g] / W0) / (2 * H[g])
            efd = x[idx['Efd', g]] if g < 9 else Efd[g]
            dx[idx['Eqp', g]] = (efd - eq[g] - (xd[g] - xdp[g]) * Id[g]) / Tdo[g]
            if has_q[g]: dx[idx['Edp', g]] = (-ed[g] + (xq[g] - xqp[g]) * Iq[g]) / Tqo[g]
            if g < 9:
                v1 = KP[g] * w[g] / W0 - x[idx['pss1', g]]; dx[idx['pss1', g]] = v1 / Tw[g]
                v2 = T1[g] / T2[g] * v1 + x[idx['pss2', g]]; dx[idx['pss2', g]] = ((1 - T1[g] / T2[g]) * v1 - x[idx['pss2', g]]) / T2[g]
                v3 = T3[g] / T4[g] * v2 + x[idx['pss3', g]]; dx[idx['pss3', g]] = ((1 - T3[g] / T4[g]) * v2 - x[idx['pss3', g]]) / T4[g]
                dx[idx['Efd', g]] = (KA[g] * (Vref[g] - vt[g] + v3 + u[g]) - efd) / TA[g]
        return dx

    r0 = f(x0, np.zeros(9)); h = 1e-20
    A = np.column_stack([f(x0 + 1j * h * np.eye(n)[j], np.zeros(9, complex)).imag / h for j in range(n)])
    B = np.column_stack([f(x0.astype(complex), 1j * h * np.eye(9)[j]).imag / h for j in range(9)])
    return dict(A=A, B1=B.copy(), B2=B, names=names, idx=idx, x0=x0, residual=float(abs(r0).max()), Efd=Efd, KA=KA, has_q=has_q,
                xl=m[:, 3], xd=xd, xdp=xdp, xq=xq, xqp=xqp, f=f)
