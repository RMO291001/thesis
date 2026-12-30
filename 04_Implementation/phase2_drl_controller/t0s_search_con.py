"""Phase 2, reward check T0-S (plan section 5c), second search: the stability rule A7 handled as a constraint.

Why it exists. The first search (t0s_search.py: L-BFGS-B on the objective with the -300 rule inside) stopped on
the edge of stability from every starting point, with a gradient that was not zero. Its runs are therefore not
optima. This search was added after seeing that, and after seeing the first search's values, but before any
score. It is a change to the search method written in the plan; the pass limits, starts and seeds are unchanged.

Method. SLSQP on the same objective without the -300 jump, with the constraints
    real part of each of the six right-most eigenvalues of A - B K  <=  0.5e-6   (inside the A7 tolerance of 1e-6)
and the same limits -1 <= a <= 1. Same starting points, same tolerance (relative change 1e-12) and the same
limit of 50,000 iterations as in the plan. A run counts as converged if SLSQP stops by its tolerance and the
end gain is stable by rule A7. For every end point the remaining gradient is reported (KKT residual: the part
of the gradient that neither the limits nor the stability constraints explain).
Finished runs are kept in results/t0s_con_<tag>_runs.npz, so an interrupted search continues where it stopped.

Run: python t0s_search_con.py 0.95    -> results/t0s_search_con_g950.mat
     python t0s_search_con.py 0.996   -> results/t0s_search_con_g996.mat
"""
import os, sys, time
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(v, '1')
import numpy as np
from scipy.io import savemat
from scipy.linalg import expm, expm_frechet, solve_discrete_lyapunov
from scipy.optimize import minimize, nnls
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t0s_search as T
from p2env import H, R_UNSTABLE
m = T.m; THETA = 0.5e-6; NEIG = 6; OUT = T.OUT


def smooth(x, gamma):
    """-F and its gradient, without the -300 rule. Where the discounted sum does not exist: a large value."""
    a = x.reshape(5, 75); Ac = m.closed(m.gain(a)); Phi = expm(Ac * H)
    if np.abs(np.linalg.eigvals(Phi)).max() * np.sqrt(gamma) >= 1:
        return 1e3, np.zeros(375)
    X = solve_discrete_lyapunov(np.sqrt(gamma) * Phi.T, T.QP); F = -T.C * np.trace(Phi.T @ X @ Phi @ T.S0)
    S = solve_discrete_lyapunov(np.sqrt(gamma) * Phi, T.S0); N = expm_frechet(H * Ac.T, 2 * X @ Phi @ S, compute_expm=False)
    return -F, -(m.shift(T.C * H * m.B.T @ N) * m.s).ravel()


def edge(x):
    """Constraints c >= 0 and their gradients: THETA minus the real part of the right-most eigenvalues (one per pair)."""
    a = x.reshape(5, 75); w, V = np.linalg.eig(m.closed(m.gain(a))); L = np.linalg.inv(V)
    o = [i for i in np.argsort(-w.real) if w[i].imag >= 0][:NEIG]
    return THETA - w[o].real, np.array([(m.shift(np.outer(L[i] @ m.B, V[:, i]).real) * m.s).ravel() for i in o])


def kkt(x, gamma):
    """Largest part of the gradient of F not explained by the limits or by active stability constraints."""
    f, g = smooth(x, gamma); g = -g; c, J = edge(x); act = c < 1e-9; free = np.abs(x) < 1 - 1e-9
    r = g.copy()
    if act.any():
        mu, _ = nnls(-J[act][:, free].T, g[free]); r = g + J[act].T @ mu       # at an optimum: grad F + sum mu grad c = 0 on free entries
    r = np.where((x >= 1 - 1e-9) & (r > 0) | (x <= -1 + 1e-9) & (r < 0), 0.0, r)
    return float(np.abs(r).max()), int(act.sum())


def one_run(job):
    name, a0, gamma = job; t0 = time.time()
    res = minimize(smooth, a0.ravel(), args=(gamma,), jac=True, method='SLSQP', bounds=[(-1, 1)] * 375,
                   constraints=[dict(type='ineq', fun=lambda x: edge(x)[0], jac=lambda x: edge(x)[1])], options=dict(maxiter=50000, ftol=1e-12))
    x = np.clip(res.x, -1, 1); a = x.reshape(5, 75); F = T.objective(a, gamma); r, nact = kkt(x, gamma)
    return dict(name=name, a=a, F=F, F0=T.objective(a0, gamma), nit=res.nit, nfev=res.nfev, msg=str(res.message), kkt=r, nact=nact,
                converged=bool(res.status == 0 and F > R_UNSTABLE), secs=time.time() - t0)


def main(gamma):
    from multiprocessing import Pool
    tag = f'g{round(gamma * 1000):d}'; keep = OUT + f't0s_con_{tag}_runs.npz'; t0 = time.time()
    rand = m.random_actions(T.SIGMA, 1000, seed=0); F_rand = np.array([T.objective(a, gamma) for a in rand]); ib = int(np.argmax(F_rand))
    a_lqr = m.to_action(m.Klqr); refs = dict(zero=T.objective(np.zeros((5, 75)), gamma), lqr=T.objective(a_lqr, gamma), rand=F_rand[ib])
    jobs = [('K = 0', np.zeros((5, 75)), gamma), ('clipped LQR', a_lqr, gamma)] + [(f'random {i + 1}', rand[i], gamma) for i in range(20)] \
        + [(f'best of 1000 random (no. {ib + 1})', rand[ib], gamma)]
    done = dict(np.load(keep, allow_pickle=True)['runs'].item()) if os.path.exists(keep) else {}
    print(f'discount {gamma} | constraint level {THETA:g} on the {NEIG} right-most eigenvalues | already finished: {len(done)} of {len(jobs)}', flush=True)
    print(f'references: K = 0 {refs["zero"]:.6f} | clipped LQR {refs["lqr"]:.6f} | best of 1000 random {refs["rand"]:.6f}', flush=True)
    with Pool(4) as pool:
        for r in pool.imap_unordered(one_run, [j for j in jobs if j[0] not in done]):
            done[r['name']] = r; np.savez(keep, runs=np.array(done, dtype=object))
            print(f'  start {r["name"]}: {r["F0"]:.6f} -> {r["F"]:.8f} | {r["nit"]} iterations, {r["nfev"]} evaluations, {r["secs"]:.0f} s | converged {r["converged"]} '
                  f'({r["msg"]}) | remaining gradient {r["kkt"]:.2e} | active stability constraints {r["nact"]}', flush=True)
    runs = [done[j[0]] for j in jobs]
    F = np.array([r['F'] for r in runs]); conv = np.array([r['converged'] for r in runs]); best = int(np.argmax(F))
    near = conv & (F >= F[best] - 0.01 * abs(F[best])); fin = F[best] >= max(refs.values()); K = np.array([m.gain(r['a']) for r in runs])
    print(f'best value {F[best]:.8f} from start {runs[best]["name"]} | best run converged: {bool(conv[best])} | converged runs {conv.sum()} of {len(runs)} | '
          f'converged and within 1 % of the best: {near.sum()} | T0.2 condition (best at least as high as the references): {fin}')
    for i in np.flatnonzero(near):
        w = np.sort(np.linalg.eigvals(m.closed(K[i])).real)[::-1]
        print(f'  scored gain from start {runs[i]["name"]}: value {F[i]:.8f} | entries at a limit {(np.abs(runs[i]["a"]) >= 1).sum()} of 375 | three largest real parts '
              f'{w[0]:.2e}, {w[1]:.2e}, {w[2]:.2e} | smallest swing damping ratio {m.damping(K[i]):.4f} | reward C1 {m.reward(K[i]):.4f} | reward D {m.reward(K[i], "D"):.4f}')
    savemat(OUT + f't0s_search_con_{tag}.mat', dict(
        gamma=gamma, c=T.C, kappa=T.KAPPA, Qp=T.QP, sigma=T.SIGMA, theta=THETA, a=np.array([r['a'] for r in runs]), K=K, F=F, F_start=np.array([r['F0'] for r in runs]),
        converged=conv, near_best=near, best=best + 1, nit=np.array([r['nit'] for r in runs]), nfev=np.array([r['nfev'] for r in runs]),
        kkt=np.array([r['kkt'] for r in runs]), n_active=np.array([r['nact'] for r in runs]), message=np.array([r['msg'] for r in runs], dtype=object),
        start_names=np.array([r['name'] for r in runs], dtype=object), refs=np.array([refs['zero'], refs['lqr'], refs['rand']]), finished=fin,
        damping=np.array([m.damping(k) for k in K]), damping_zero=m.damping(np.zeros((5, 75))), reward_C1=np.array([m.reward(k) for k in K]),
        reward_D=np.array([m.reward(k, 'D') for k in K]), at_limit=np.array([(np.abs(r['a']) >= 1).sum() for r in runs]),
        real_max=np.array([np.sort(np.linalg.eigvals(m.closed(k)).real)[::-1][:3] for k in K]), K_lqr_clipped=m.gain(a_lqr), x_gate=m.starts(T.GATE_SEED), gate_seed=T.GATE_SEED))
    print(f'saved t0s_search_con_{tag}.mat | {time.time() - t0:.0f} s in this call')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main(float(sys.argv[1]) if len(sys.argv) > 1 else 0.95)
