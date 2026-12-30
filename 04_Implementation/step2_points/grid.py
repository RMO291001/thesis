"""39-bus model with two solar plants at any operating point (own code). Rules and sources: 06_Documenttaion/renewable_plan.md, section 3.
Data: neDataPST.m through step 1's reader, with 84 and 32.3 Mvar at buses 7 and 16 (D-033). neData.mat is not opened here.
Machines, exciters, PSS and loads are those of step 1 (model39.py); here the network voltages are kept as explicit algebraic variables."""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'step1_rebuild'))
import model39 as M

W0 = M.W0
RATED = 12.39                                   # each plant, in 100 MVA (1,239 MVA)
PLANT_BUS = (6, 16)
TG, TRV, TIQ, IMAX = 0.02, 0.02, 0.02, 1.1       # Sandia SAND2013-8876, pp. 24-25 (IMAX: our choice inside 1.0-1.3)
KVP, KVI = 0.1, 40.0                             # voltage control, ASSUMPTION (plan section 3)


def data(corrected=True):
    d = M.read_data()
    if corrected: d['bus'][6, 6], d['bus'][15, 6] = 0.84, 0.323
    return d


def flow(d, load=1.0, plant=(0.0, 0.0), off=(), share=None, vset=None, tol=1e-12):
    """Power flow. plant: MW/100 at buses 6 and 16. off: generator buses disconnected. share: generator outputs of today (100 MW), scaled by one
    common factor; None = printed outputs with bus 39 taking the rest. vset: voltages held by the plants (voltage control), None = zero reactive power."""
    b = d['bus'].copy(); b[:, 5:7] *= load; n = 39; kind = b[:, 9].astype(int).copy(); Y = M.ybus(d['line']) + np.diag(b[:, 7] + 1j * b[:, 8])
    pg = b[:, 3].copy() if share is None else share.copy(); vm, va = b[:, 1].copy(), np.radians(b[:, 2])
    for o in off: kind[o - 1] = 3; pg[o - 1] = 0
    pp, qp = np.zeros(n), np.zeros(n); pb = np.array(PLANT_BUS) - 1; pp[pb] = plant; at_limit = [False, False]
    if vset is not None:
        for i, j in enumerate(pb):
            if plant[i] > 0: kind[j] = 2; vm[j] = vset[i]
    lam, ok, it = 1.0, False, 0
    for outer in range(12):
        pv, pq = np.where(kind == 2)[0], np.where(kind == 3)[0]; ang = np.setdiff1d(np.arange(n), [38])
        fixed = b[:, 5] + 1j * b[:, 6] - pp - 1j * qp
        for it in range(40):
            V = vm * np.exp(1j * va); I = Y @ V; S = V * I.conj() + fixed
            g = np.r_[S.real - lam * pg, S.imag[pq]]
            if share is None: g[38] = 0
            if abs(g).max() < tol or not np.isfinite(g).all(): break
            dVa = 1j * np.diag(V) @ (np.diag(I) - Y @ np.diag(V)).conj(); dVm = np.diag(V) @ (Y @ np.diag(V / vm)).conj() + np.diag(I.conj()) @ np.diag(V / vm)
            col = -pg[:, None].copy()
            if share is None: col[:] = 0
            J = np.block([[dVa[:, ang].real, dVm[:, pq].real, col], [dVa[np.ix_(pq, ang)].imag, dVm[np.ix_(pq, pq)].imag, np.zeros((len(pq), 1))]])
            if share is None: J[38] = 0; J[38, -1] = 1
            s = np.linalg.solve(J, -g); va[ang] += s[:38]; vm[pq] += s[38:-1]; lam += s[-1]
        ok = bool(np.isfinite(g).all() and abs(g).max() < 1e-9 and vm.min() > 0.5)
        if vset is None or not ok: break
        change = False                                                     # reactive limit of the voltage-controlled plants
        for i, j in enumerate(pb):
            if plant[i] <= 0: continue
            q = (V[j] * (Y @ V)[j].conj()).imag + b[j, 6]; lim = vm[j] * np.sqrt(max((IMAX * RATED) ** 2 - (plant[i] / vm[j]) ** 2, 0))
            if kind[j] == 2 and abs(q) > lim: kind[j] = 3; qp[j] = np.sign(q) * lim; at_limit[i] = True; change = True
            elif at_limit[i] and abs(abs(qp[j]) - lim) > 1e-9: qp[j] = np.sign(qp[j]) * lim; change = True
        if not change: break
    Sg = V * (Y @ V).conj() + b[:, 5] + 1j * b[:, 6] - pp                   # generators, bus 29, and reactive power of controlled plants
    qplant = np.array([Sg[j].imag if (vset is not None and plant[i] > 0) else 0.0 for i, j in enumerate(pb)]); Sg[pb] -= 1j * qplant
    return dict(ok=ok, iterations=it, V=V, Sg=Sg, Y=Y, bus=b, lam=float(lam), plant=np.array(plant, float), qplant=qplant, at_limit=at_limit, off=tuple(off),
                control=[('V' if vset is not None and plant[i] > 0 and not at_limit[i] else 'Q') for i in range(2)], mismatch=float(abs(g).max()))


def model(d, pf, T=None, static=False, kvp=KVP, kvi=KVI, plants=True):
    """Linear model at the power-flow solution. T: one value for all three plant time constants. static: constant-power plants without dynamics."""
    keep = np.array([k for k, r in enumerate(d['mac_con']) if int(r[1]) not in pf['off']]); m = d['mac_con'][keep]; bus = m[:, 1].astype(int) - 1; ng = len(m)
    k = m[:, 2] / M.SB; ra, xd, xdp, Tdo, xq, xqp, Tqo, H, D = (m[:, c] for c in (4, 5, 6, 8, 10, 11, 13, 15, 16)); q = np.where(m[:, 18] == 3)[0]
    ctl = np.where(bus != 38)[0]; e, p = d['exc_con'][keep[ctl]], d['pss_con'][keep[ctl]]; KA, TA = e[:, 5], e[:, 6]; KP, Tw, T1, T2, T3, T4 = (p[:, c] for c in (2, 3, 4, 5, 6, 7))
    V = pf['V']; Yn = pf['Y'] + np.diag((pf['bus'][:, 5] - 1j * pf['bus'][:, 6]) / abs(V) ** 2)
    rest = np.setdiff1d(np.where(abs(pf['Sg']) > 1e-8)[0], bus); Yn[rest, rest] -= pf['Sg'][rest].conj() / abs(V[rest]) ** 2       # bus 29
    I0 = (pf['Sg'][bus] / V[bus]).conj() / k; dl = np.angle(V[bus] + (ra + 1j * xq) * I0)
    dq = lambda re, im, a: (re * np.sin(a) - im * np.cos(a), re * np.cos(a) + im * np.sin(a))
    vd, vq = dq(V[bus].real, V[bus].imag, dl); id_, iq = dq(I0.real, I0.imag, dl); Eq = vq + ra * iq + xdp * id_; Ed = vd + ra * id_ - xqp * iq
    Efd = Eq + (xd - xdp) * id_; Pm = vd * id_ + vq * iq + ra * (id_ ** 2 + iq ** 2); Vref = abs(V[bus[ctl]]) + Efd[ctl] / KA
    names, ix = [], {s: np.zeros(ng, int) - 1 for s in ('angle', 'speed', 'Eqp', 'Edp', 'pss1', 'pss2', 'pss3', 'Efd')}
    for g in range(ng):
        for s in ['angle', 'speed', 'Eqp'] + (['Edp'] if g in q else []) + (['pss1', 'pss2', 'pss3', 'Efd'] if g in ctl else []): ix[s][g] = len(names); names.append(f'{s} bus {bus[g] + 1}')
    pb = np.array(PLANT_BUS) - 1; dyn = plants and not static; vm = abs(V[pb]); P, Q = pf['plant'] / RATED, pf['qplant'] / RATED; volt = np.array([c == 'V' for c in pf['control']]); jp = {}
    if dyn:
        for s in ('Vf', 'reactive', 'Ip', 'Iq'): jp[s] = np.zeros(2, int)
        for i in range(2):
            for s in ('Vf', 'reactive', 'Ip', 'Iq'): jp[s][i] = len(names); names.append(f'{s} plant {PLANT_BUS[i]}')
    n = len(names); x0 = np.zeros(n); x0[ix['angle']] = dl; x0[ix['Eqp']] = Eq; x0[ix['Edp'][q]] = Ed[q]; x0[ix['Efd'][ctl]] = Efd[ctl]
    if dyn: x0[jp['Vf']] = vm; x0[jp['reactive']] = x0[jp['Iq']] = Q / vm; x0[jp['Ip']] = P / vm
    tg, tr, ti = (T,) * 3 if T else (TG, TRV, TIQ); y0 = np.r_[V.real, V.imag]; G, B_ = Yn.real, Yn.imag; Z = ra ** 2 + xdp * xqp; X = {s: v for s, v in ix.items()}

    def rhs(x, y, u):
        """dx/dt and the current balance at every bus."""
        vr, vi = y[:39], y[39:]; a, w, eq = x[X['angle']], x[X['speed']], x[X['Eqp']]; ed = np.zeros(ng, x.dtype); ed[q] = x[X['Edp'][q]]; sn, cs = np.sin(a), np.cos(a)
        vd, vq = vr[bus] * sn - vi[bus] * cs, vr[bus] * cs + vi[bus] * sn; dd, qq = ed - vd, eq - vq; Id, Iq = (ra * dd + xqp * qq) / Z, (-xdp * dd + ra * qq) / Z
        gr, gi = G @ vr - B_ @ vi, B_ @ vr + G @ vi; gr[bus] -= k * (Id * sn + Iq * cs); gi[bus] -= k * (-Id * cs + Iq * sn)
        dx = np.zeros(n, x.dtype); dx[X['angle']] = w; dx[X['speed']] = W0 * (Pm - vd * Id - vq * Iq - ra * (Id ** 2 + Iq ** 2) - D * w / W0) / (2 * H)
        efd = Efd.astype(x.dtype); efd[ctl] = x[X['Efd'][ctl]]; dx[X['Eqp']] = (efd - eq - (xd - xdp) * Id) / Tdo; dx[X['Edp'][q]] = (-ed[q] + (xq - xqp)[q] * Iq[q]) / Tqo[q]
        s1, s2, s3 = (x[X[s][ctl]] for s in ('pss1', 'pss2', 'pss3')); v1 = KP * w[ctl] / W0 - s1; dx[X['pss1'][ctl]] = v1 / Tw
        v2 = T1 / T2 * v1 + s2; dx[X['pss2'][ctl]] = ((1 - T1 / T2) * v1 - s2) / T2; v3 = T3 / T4 * v2 + s3; dx[X['pss3'][ctl]] = ((1 - T3 / T4) * v2 - s3) / T4
        c = bus[ctl]; vt = np.sqrt(vr[c] ** 2 + vi[c] ** 2); dx[X['Efd'][ctl]] = (KA * (Vref - vt + v3 + u) - efd[ctl]) / TA
        if plants:
            a_, b_ = vr[pb], vi[pb]; v = np.sqrt(a_ ** 2 + b_ ** 2)
            if static: ip, iqp = P / v, Q / v
            else:
                vf, r, ip, iqp = (x[jp[s]] for s in ('Vf', 'reactive', 'Ip', 'Iq')); dx[jp['Vf']] = (v - vf) / tr
                dx[jp['reactive']] = np.where(volt, kvi * (vm - vf), (Q / vf - r) / ti); dx[jp['Ip']] = (P / vf - ip) / tg
                dx[jp['Iq']] = (np.where(volt, kvp * (vm - vf), 0) + r - iqp) / tg
            gr[pb] -= RATED * (ip * a_ + iqp * b_) / v; gi[pb] -= RATED * (ip * b_ - iqp * a_) / v
        return dx, np.r_[gr, gi]

    f0, g0 = rhs(x0, y0, np.zeros(len(ctl))); h = 1e-20; z = np.zeros(len(ctl)); st = lambda F, w: np.column_stack([np.r_[F(1j * h * r)].imag / h for r in np.eye(w)])
    Fx = st(lambda s: rhs(x0 + s, y0.astype(complex), z), n); Fy = st(lambda s: rhs(x0.astype(complex), y0 + s, z), 78); Fu = st(lambda s: rhs(x0.astype(complex), y0.astype(complex), z + s), len(ctl))
    K = np.linalg.solve(Fy[n:], np.column_stack([Fx[n:], Fu[n:]])); A, B = Fx[:n] - Fy[:n] @ K[:, :n], Fu[:n] - Fy[:n] @ K[:, n:]
    return dict(A=A, B=B, names=names, ix=ix, x0=x0, y0=y0, residual=float(max(abs(f0).max(), abs(g0).max())), Efd=Efd, gen_bus=bus + 1, ctl_bus=bus[ctl] + 1, rhs=rhs, Yn=Yn, xdp=xdp, k=k)


def modes(m):
    """Eigenvalues; oscillating ones between 0.1 and 3 Hz; those with more than half of the participation in angles and speeds (swing)."""
    w, R = np.linalg.eig(m['A']); L = np.linalg.inv(R); part = abs(R * L.T); part /= part.sum(0); mech = part[np.r_[m['ix']['angle'], m['ix']['speed']]].sum(0)
    f = w.imag / 2 / np.pi; band = (f >= .1) & (f <= 3); swing = band & (mech > .5); z = -w.real / np.maximum(abs(w), 1e-300)
    shift = np.argmin(abs(w)); other = np.delete(w, shift); i = np.where(band)[0][np.argmin(z[band])]
    top = m['names'][np.argmax(part[:, i])]
    return dict(w=w, swing=np.sort_complex(w[swing]), least=w[i], least_damping=float(z[i]), least_hz=float(f[i]), least_mech=float(mech[i]), least_top=top,
                slowest=float(other.real.max()), shift=float(abs(w[shift])))
