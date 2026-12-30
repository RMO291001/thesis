"""Step 3: time runs with the found gains (plan section 1, 'Check with exciter limits'). No search here.
  python timecheck.py linear      linear models, exciter output free and held between -4.53 and 5.64, all test points kept (full range), 20 s
  python timecheck.py nonlinear   nonlinear equations with the limits acting, at T30, T12, T09, first 3 starts (reported only)
Starts: seed 7411, 10 starts; generator speeds drawn evenly between -1 and 1, scaled so that the largest is 0.05 Hz, then 0.2 Hz; other states zero.
The saved cost rates go to MATLAB (step3_compare.m), where thesis_compare gives the costs."""
import hashlib, sys, time
from multiprocessing import Pool
import numpy as np
from scipy.io import savemat
from scipy.linalg import expm, lu_factor, lu_solve, solve_continuous_lyapunov
import points as P, lq, run_step3 as R
G = P.G; HI, LO, TEND, AMP, SEED, NST = 5.64, -4.53, 20.0, (0.05, 0.2), 7411, 10
CTRL = ('pss', 'nominal', 'one', 'scheduled', 'best'); LABEL = ('PSS alone', 'nominal gain', 'one gain', 'scheduled gain', 'best gain per point'); NL_POINTS, NL_STARTS = (29, 11, 8), 3
SHAPE = np.random.default_rng(SEED).uniform(-1, 1, (NST, 10)); SHAPE /= abs(SHAPE).max(1, keepdims=True)          # start speeds, largest = 1
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()


def gains(i):
    A, B, D = R.load('A2'), R.load('B2'), R.load('D'); return R.gains_at(1.0, i, A, B, D) if D[(1.0, i)] is not None and D[(1.0, i)]['safe'] else None


def linear(i):
    """All controllers at test point i: cost rate every 0.01 s for the 20 starts (10 at each size).
    Free: exact steps of 0.01 s (matrix exponential). With limits: RK4, 1 ms; an exciter at a limit stays there while its equation pushes outward."""
    g = gains(i); M = P.build(P.test(1.0)[i]); dt, every = 0.001, 10; n = int(round(TEND / dt)); out = np.full((2, len(CTRL), 2 * NST, n // every + 1), np.nan); fine = np.full((2, len(CTRL), 2 * NST), np.nan)
    at = np.zeros((len(CTRL), 2 * NST)); tail = 0.0
    if g is None: return i, out, fine, at, tail
    X0 = np.zeros((len(M['A']), 2 * NST)); X0[M['speed']] = 2 * np.pi * np.r_[AMP[0] * SHAPE, AMP[1] * SHAPE].T; e = M['efd']; hi, lo = (HI - M['efd0'])[:, None], (LO - M['efd0'])[:, None]
    for c, name in enumerate(CTRL):
        Ac, KC = lq.closed(M, g[name]); W = M['Q'] + KC.T @ KC; rate = lambda X: np.einsum('ij,ij->j', X, W @ X)
        Phi = expm(Ac * dt * every); X = X0.copy(); out[0, c, :, 0] = rate(X)
        for k in range(1, n // every + 1): X = Phi @ X; out[0, c, :, k] = rate(X)
        Pm = solve_continuous_lyapunov(Ac.T, -W); exact = np.einsum('ij,ij->j', X0, Pm @ X0) - np.einsum('ij,ij->j', X, Pm @ X)       # the formula for the same starts and 20 s
        fine[0, c] = exact; tail = max(tail, float(abs(np.trapezoid(out[0, c], dx=dt * every, axis=-1) / exact - 1).max()))

        def f(X):
            D = Ac @ X; De, Xe = D[e], X[e]; De[((Xe >= hi) & (De > 0)) | ((Xe <= lo) & (De < 0))] = 0; D[e] = De; return D
        X = X0.copy(); out[1, c, :, 0] = rate(X)
        for k in range(1, n + 1):
            k1 = f(X); k2 = f(X + dt / 2 * k1); k3 = f(X + dt / 2 * k2); k4 = f(X + dt * k3); X = X + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            Xe = np.clip(X[e], lo, hi); at[c] += ((Xe <= lo) | (Xe >= hi)).any(0) * dt; X[e] = Xe
            if k % every == 0: out[1, c, :, k // every] = rate(X)
    return i, out, fine, at, tail


def nonlinear(job):
    """One run of the nonlinear equations of grid.py with the exciter limits acting: cost rate every 0.01 s. RK4, 2 ms."""
    p, c, a, s = job; i = NL_POINTS[p]; K = gains(i)[CTRL[c]]; k = P.test(1.0)[i]; m = G.model(P.d, G.flow(P.d, k[2], (k[0] * P.PMAX, k[1] * P.PMAX), (), P.SHARE)); f, x0, y0, ix = m['rhs'], m['x0'], m['y0'], m['ix']
    sp, an, e = ix['speed'], ix['angle'], ix['Efd'][:9]; cb = [int(b) for b in m['ctl_bus']]; ui = [cb.index(b) for b in lq.CTRL]; Qs = 20 * np.eye(10) - 2 * np.ones((10, 10)) + np.diag([1.] * 9 + [0]); d0 = x0[an][:9] - x0[an][9]
    jac = lambda x, y: lu_factor(np.column_stack([f(x.astype(complex), y + 1e-20j * r, np.zeros(9))[1].imag / 1e-20 for r in np.eye(78)])); st = dict(y=y0.copy(), lu=jac(x0, y0))

    def ctl(x):
        w = x[sp]; dth = x[an][:9] - x[an][9] - d0; u = K @ np.r_[w, dth]; U = np.zeros(9); U[ui] = u; return U, float(w @ Qs @ w + dth @ dth + u @ u)

    def g(x):
        U = ctl(x)[0]
        for q in range(60):
            dx, r = f(x, st['y'], U)
            if abs(r).max() < 1e-10: break
            if q in (4, 8, 12, 16, 20, 24, 28, 32): st['lu'] = jac(x, st['y'])
            st['y'] = st['y'] - lu_solve(st['lu'], r)
            if not np.isfinite(st['y']).all(): raise ArithmeticError
        else: raise ArithmeticError
        dx[e] = np.where(((x[e] >= HI) & (dx[e] > 0)) | ((x[e] <= LO) & (dx[e] < 0)), 0, dx[e]); return dx
    dt, every = 0.002, 5; n = int(round(TEND / dt)); out = np.full(n // every + 1, np.nan); x = x0.copy(); x[sp] = 2 * np.pi * AMP[a] * SHAPE[s]; out[0] = ctl(x)[1]; note = ''; spread = 0.0
    for q in range(1, n + 1):
        try: k1 = g(x); k2 = g(x + dt / 2 * k1); k3 = g(x + dt / 2 * k2); k4 = g(x + dt * k3)
        except ArithmeticError: note = f'no network solution at {q * dt:.2f} s'; break
        x = x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); x[e] = np.clip(x[e], LO, HI); spread = max(spread, float(np.ptp(x[an])))
        if spread > 2 * np.pi: note = f'loss of synchronism at {q * dt:.2f} s'; break
        if q % every == 0: out[q // every] = ctl(x)[1]
    return job, out, note, spread


if __name__ == '__main__':
    t0 = time.time(); common = dict(controllers=np.array(LABEL, object), amps=np.array(AMP), speeds=SHAPE, seed=SEED, t=np.arange(0, TEND + 1e-9, 0.01), model_file='04_Implementation/step2_points/grid.py', model_sha=sha(P.HERE.parent / 'step2_points' / 'grid.py'),
                                  data_file='05_Thesis_Knowledge/Paper2_data/neDataPST.m', data_sha=sha(G.M.DATA), quantity='energy measure with equal weights plus control signal squared', gains_sha=sha(P.OUT / 'gains.npz'))
    with Pool(4) as pool:
        if sys.argv[1] == 'linear':
            n = int(sys.argv[2]) if len(sys.argv) > 2 else 30; res = dict((r[0], r[1:]) for r in pool.imap_unordered(linear, range(n))); idx = sorted(res)
            rate = np.stack([res[i][0] for i in idx]); fine = np.stack([res[i][1] for i in idx]); kept = np.isfinite(fine[:, 0, 0, 0])
            print(f'linear: {len(idx)} points, kept {int(kept.sum())}, {time.time() - t0:.0f} s | free runs, sampled cost against the formula for the same starts and 20 s: largest gap {max(res[i][3] for i in idx):.2e}')
            at = np.stack([res[i][2] for i in idx]); print('seconds of 20 with an exciter at a limit, average by controller: 0.05 Hz', at[kept][:, :, :NST].mean((0, 2)).round(2), '| 0.2 Hz', at[kept][:, :, NST:].mean((0, 2)).round(2))
            savemat(P.OUT / 'timecheck.mat', dict(rate=rate.reshape(len(idx), 2, len(CTRL), 2, NST, -1), kept=kept, points=np.array([f'T{i + 1:02d}' for i in idx], object), modes=np.array(['linear, exciter output free', 'linear, exciter output held between -4.53 and 5.64'], object),
                                                  solver_method='free: matrix exponential, 0.01 s; with limits: RK4, 0.001 s', solver_step='output every 0.01 s', seconds_at_limit=at.reshape(len(idx), len(CTRL), 2, NST), formula_free=fine[:, 0].reshape(len(idx), len(CTRL), 2, NST), **common), do_compression=True)
        else:
            jobs = [(p, c, a, s) for p in range(len(NL_POINTS)) for c in range(len(CTRL)) for a in range(2) for s in range(int(sys.argv[2]) if len(sys.argv) > 2 else NL_STARTS)]; rate = np.full((len(NL_POINTS), 1, len(CTRL), 2, NL_STARTS, 2001), np.nan); notes = []
            for (p, c, a, s), out, note, spread in pool.imap_unordered(nonlinear, jobs):
                rate[p, 0, c, a, s] = out
                if note: notes.append(f'T{NL_POINTS[p] + 1:02d} {LABEL[c]} {AMP[a]} Hz start {s + 1}: {note}')
            print(f'nonlinear: {len(jobs)} runs, {time.time() - t0:.0f} s | stopped runs: {notes or "none"}')
            savemat(P.OUT / 'timecheck_nonlinear.mat', dict(rate=rate, kept=np.ones(len(NL_POINTS), bool), points=np.array([f'T{i + 1:02d}' for i in NL_POINTS], object), modes=np.array(['nonlinear equations, exciter output held between -4.53 and 5.64'], object),
                                                            solver_method='RK4', solver_step='0.002 s', notes=np.array(notes or ['none'], object), **common), do_compression=True)
