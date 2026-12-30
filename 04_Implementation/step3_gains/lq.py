"""Step 3: exact cost of a fixed gain on the measured signals, and its search. Rules: 06_Documenttaion/renewable_plan.md, section 1.
Signals y: speeds of all generators (rad/s), then angle differences to bus 39 (electrical rad). Control u = K y enters the exciter input of buses 30, 31, 32, 33, 38.
Cost J(K) = expected value over starts of the integral of (energy measure + u'u) over all time = trace(P X0), P from a Lyapunov equation."""
import os
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')
import numpy as np
from scipy.linalg import schur, eig, solve_continuous_are
from scipy.linalg.lapack import dtrsyl
from scipy.optimize import minimize

VAR = (2 * np.pi * 0.2) ** 2 / 3            # spread of a start speed drawn evenly between -0.2 and 0.2 Hz, (rad/s)^2
CTRL = (30, 31, 32, 33, 38)                 # buses of the controlled generators
ZETA, SLOW = 0.05, -0.041                   # safety limits
RESTART, AGREE, BIND = 1e-3, 1e-2, 1e-3     # plan: restart until < 0.1 %; two lowest results within 1 %; a limit binds within 0.1 %
MAXIT = int(os.environ.get('STEP3_MAXITER', 4000))   # only the dry run of the scripts lowers it


def reduce(m):
    """Model of grid.model with angles counted against bus 39 (removes the shift of all angles together). Adds signals, cost matrices and exciter data."""
    A, B, ix, gb = m['A'], m['B'], m['ix'], [int(b) for b in m['gen_bus']]; n, ng, ref = len(A), len(gb), gb.index(39)
    keep = [j for j in range(n) if j != ix['angle'][ref]]; pos = {j: i for i, j in enumerate(keep)}; T = np.eye(n)[keep]
    for g in range(ng):
        if g != ref: T[pos[ix['angle'][g]], ix['angle'][ref]] = -1
    sp = [pos[ix['speed'][g]] for g in range(ng)]; an = [pos[ix['angle'][g]] for g in range(ng) if g != ref]; cb = [int(b) for b in m['ctl_bus']]
    Q = np.zeros((n - 1, n - 1)); Q[np.ix_(sp, sp)] = 2 * ng * np.eye(ng) - 2 * np.ones((ng, ng)); X0 = np.zeros((n - 1, n - 1)); X0[sp, sp] = VAR
    for g in range(ng):
        if g != ref: Q[sp[g], sp[g]] += 1
    Q[an, an] += 1; one = np.zeros(n); one[ix['angle']] = 1
    return dict(A=T @ A @ np.eye(n)[:, keep], B=T @ B[:, [cb.index(b) for b in CTRL]], sig=np.array(sp + an), Q=Q, X0=X0, shift=float(abs(A @ one).max()),
                names=[f'speed bus {b}' for b in gb] + [f'angle bus {b} - bus 39' for b in gb if b != 39], states=[m['names'][j] for j in keep],
                efd=np.array([pos[ix['Efd'][g]] for g in range(ng) if g != ref]), efd0=np.array([m['Efd'][g] for g in range(ng) if g != ref]), speed=np.array(sp))


def closed(M, K):
    KC = np.zeros((M['B'].shape[1], len(M['A']))); KC[:, M['sig']] = K; return M['A'] + M['B'] @ KC, KC


def cost(M, K, grad=True):
    """J(K) and dJ/dK; infinite if the closed loop is not stable."""
    Ac, KC = closed(M, K); T, U = schur(Ac, output='real')
    if T.diagonal().max() >= 0: return (np.inf, None) if grad else np.inf
    Y, s, _ = dtrsyl(T, T, -(U.T @ (M['Q'] + KC.T @ KC) @ U), trana='T', tranb='N'); P = U @ (Y / s) @ U.T; J = float(np.sum(P * M['X0']))
    if not grad: return J
    Z, s, _ = dtrsyl(T, T, -(U.T @ M['X0'] @ U), trana='N', tranb='T'); L = U @ (Z / s) @ U.T
    return J, 2 * ((M['B'].T @ P + KC) @ L)[:, M['sig']]


def lqr(M):
    """Full-state optimal gain: its cost (the ceiling) and the gain cut down to the signals."""
    P = solve_continuous_are(M['A'], M['B'], M['Q'], np.eye(M['B'].shape[1])); return float(np.sum(P * M['X0'])), -(M['B'].T @ P)[:, M['sig']]


def safety(M, K):
    """Smallest damping ratio between 0.1 and 3 Hz, and the largest real part."""
    w = np.linalg.eigvals(closed(M, K)[0]); f = abs(w.imag) / 2 / np.pi; band = (f >= .1) & (f <= 3); z = -w.real / np.maximum(abs(w), 1e-300)
    return float(z[band].min()) if band.any() else 1.0, float(w.real.max())


def is_safe(M, K):
    z, s = safety(M, K); return bool(z >= ZETA and s <= SLOW)


def penalty(M, K):
    """Smooth penalty for broken safety limits (1 % margin) and its gradient."""
    Ac, _ = closed(M, K); w, vl, vr = eig(Ac, left=True, right=True); f = abs(w.imag) / 2 / np.pi; mag = np.maximum(abs(w), 1e-300); z = -w.real / mag
    zt, st = ZETA * 1.01, SLOW * 1.01; a = np.where((f >= .1) & (f <= 3), np.maximum(0, zt - z), 0); b = np.maximum(0, w.real - st)
    val = float(np.sum(a ** 2) / zt ** 2 + np.sum(b ** 2) / st ** 2); g = np.zeros(K.shape)
    for k in np.where((a > 0) | (b > 0))[0]:
        dl = np.outer(vl[:, k].conj() @ M['B'], vr[M['sig'], k]) / (vl[:, k].conj() @ vr[:, k])              # d lambda / dK
        dz = -dl.real / mag[k] + w[k].real * (np.conj(w[k]) * dl).real / mag[k] ** 3
        g += -2 * a[k] * dz / zt ** 2 + 2 * b[k] * dl.real / st ** 2
    return val, g


def minimise(models, wts, K0, lim, mu=0.0):
    """One bounded quasi-Newton run on sum_i wts_i J_i(K) (+ mu x safety penalty)."""
    shape, count = K0.shape, [0]

    def fg(x):
        K = x.reshape(shape); f, g = 0.0, np.zeros(shape); count[0] += 1
        for M, w in zip(models, wts):
            J, G = cost(M, K)
            if not np.isfinite(J): return 1e6, np.zeros(x.size)
            f += w * J; g += w * G
            if mu: p, pg = penalty(M, K); f += mu * p / len(models); g += mu * pg / len(models)
        return f, g.ravel()
    b = np.broadcast_to(lim, shape).ravel(); r = minimize(fg, np.clip(K0, -lim, lim).ravel(), jac=True, method='L-BFGS-B', bounds=list(zip(-b, b)),
                                                         options=dict(maxiter=MAXIT, maxfun=3 * MAXIT, ftol=1e-12, gtol=1e-8, maxcor=30))
    return r.x.reshape(shape), float(r.fun), count[0]


def stable(models, K):
    return all(np.linalg.eigvals(closed(M, K)[0]).real.max() < 0 for M in models)


def shrink(models, K):
    """Halve a starting gain until every model is stable."""
    for _ in range(40):
        if stable(models, K): return K
        K = K / 2
    return np.zeros_like(K)


def run(models, wts, K0, lim, rng, mu=0.0):
    """One starting gain: search, then restart from the result with a small random change until a restart improves the cost by less than 0.1 %."""
    K, f, n = minimise(models, wts, shrink(models, K0), lim, mu); restarts = 0
    for _ in range(25):
        Kp = K
        for scale in (1, .3, .1, 0):
            Kp = np.clip(K + scale * rng.uniform(-1, 1, K.shape) * (0.05 * abs(K) + 0.005), -lim, lim)
            if stable(models, Kp): break
        K2, f2, n2 = minimise(models, wts, Kp, lim, mu); n += n2; restarts += 1; gain = (f - f2) / f
        if f2 < f: K, f = K2, f2
        if gain < RESTART: break
    return K, f, n, restarts


def search(models, wts, starts, lim, seed):
    """All starting gains of one search. Returns the best gain, its value, the value from every start and the gap between the two lowest.
    If the lowest result breaks a safety limit at a model of the search, all starts continue with a rising penalty until the lowest is safe."""
    rng = np.random.default_rng(seed); raw = lambda K: sum(w * cost(M, K, False) for M, w in zip(models, wts)); n, mu = 0, 0.0
    for _ in range(7):
        res = {k: run(models, wts, K0, lim, rng, mu) for k, K0 in starts.items()}; n += sum(r[2] for r in res.values())
        ok = {k: all(is_safe(M, r[0]) for M in models) for k, r in res.items()}
        if ok[min(res, key=lambda k: res[k][1])]: break
        mu = 10.0 if mu == 0 else mu * 10; starts = {k: r[0] for k, r in res.items()}
    val = {k: raw(r[0]) for k, r in res.items()}; good = [k for k in res if ok[k]] or list(res); best = min(good, key=val.get); v = sorted(val[k] for k in good)
    return dict(K=res[best][0], f=val[best], by_start={k: val[k] for k in good}, best=best, gap=float((v[1] - v[0]) / v[0]) if len(v) > 1 else float('nan'), evals=int(n),
                restarts={k: r[3] for k, r in res.items()}, penalty=mu, safe=bool(ok[best]), at_limit=bool((abs(res[best][0]) >= lim * (1 - BIND)).any()))


def random_gain(models, shape, seed):
    return shrink(models, 0.05 * np.random.default_rng(seed).standard_normal(shape))
