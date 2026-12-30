"""Phase 2, reward check T0-S (plan section 5c), part 1: for reward variant S, search for the constant gain with
the highest expected discounted sum of rewards. No reinforcement learning, no simulation, no random numbers
in the objective.

Reward S at step k = -c x P(state after the step); P is eq. 19 with the fitted weights (A16), not scaled.
c = 10 / (mean of P over rule-A13 starts). Unstable gain (A7): -300 and the episode ends (A15).
For a constant gain K, with one-step matrix Phi = expm((A - B K) h) and start covariance S0 (rule A13: ten
speeds independent, uniform on +/-0.2 Hz, other states zero):
    F(K) = -c x sum over k >= 0 of gamma^k E[P(x_{k+1})] = -c x trace(Phi' X Phi S0),  X = Qp + gamma Phi' X Phi.
The sum is taken to infinity (an episode has 500 steps; P has decayed long before). Noise off.
Gradient: dJ/dPhi = 2 X Phi S with S = S0 + gamma Phi S Phi', taken through expm by its Frechet derivative.

Gains searched (T0.1): K = s(j) x a, a in [-1, 1], then the A6 shift.
Starting points (T0.2): a = 0, the LQR gain clipped to the A5 limits, the first 20 of 1000 random gains (A11
rule, noise from step 0, seed 0), and the best of those 1000.
Stopping rule (fixed in the plan before any number): L-BFGS-B with the exact gradient, relative change 1e-12,
at most 50,000 iterations. A run counts as converged only if L-BFGS-B stops by that tolerance.
Near-best rule: every converged run within 1 % of the best value is scored (t0s_score.m).

What happened (added after the first run). From every starting point this search stopped on the edge of
stability: L-BFGS-B met its tolerance only because the -300 jump left it no step to take, and the gradient at
the end points was not zero (0.02 to 10). So "converged" below means "stopped by the tolerance", as the plan's
rule says, and not "an optimum was reached". The first run also carried a fault in this flag (a text match
that never fitted), which marked every run as not converged; it was corrected and the search run again.
The search that reaches optima is t0s_search_con.py.

Run: python t0s_search.py 0.95     (main)      -> results/t0s_search_g950.mat
     python t0s_search.py 0.996    (reported)  -> results/t0s_search_g996.mat
     python t0s_search.py check                -> checks of the objective and its gradient, nothing saved
"""
import os, sys, time
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(v, '1')
import numpy as np
from scipy.io import loadmat, savemat
from scipy.linalg import expm, expm_frechet, solve_discrete_lyapunov
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from p2env import Model, SPEED, ANGLE, H, UNSTABLE, R_UNSTABLE
OUT = os.path.join(HERE, 'results') + os.sep
GATE_SEED = 2028
m = Model(); V0 = loadmat(OUT + 'step0_values.mat'); KAPPA = V0['kappa_fitted'].ravel().astype(float); SIGMA = float(V0['sigma'].squeeze())


def quad(kappa):
    """Eq. 19 (A16) as a quadratic form: P(x) = x' Q x."""
    Q = np.zeros((75, 75)); Q[np.ix_(SPEED, SPEED)] += kappa[0] * (20 * np.eye(10) - 2 * np.ones((10, 10)))
    for i in range(9):
        Q[SPEED[i], SPEED[i]] += kappa[1]
        e = np.zeros(75); e[ANGLE[i]] = 1; e[ANGLE[9]] = -1; Q += kappa[2] * np.outer(e, e)
    return Q


QP = quad(KAPPA)
S0 = np.zeros((75, 75)); S0[SPEED, SPEED] = (2 * np.pi * 0.2) ** 2 / 3        # variance of a uniform +/-0.2 Hz speed, (rad/s)^2
C = 10.0 / np.trace(QP @ S0)


def objective(a, gamma, grad=False):
    """F for the actor output a. Unstable gain by A7: -300 (and a zero gradient)."""
    a = np.asarray(a, dtype=float).reshape(5, 75); K = m.gain(a); Ac = m.closed(K)
    if np.linalg.eigvals(Ac).real.max() > UNSTABLE:
        return (R_UNSTABLE, np.zeros((5, 75))) if grad else R_UNSTABLE
    Phi = expm(Ac * H); X = solve_discrete_lyapunov(np.sqrt(gamma) * Phi.T, QP)
    F = -C * np.trace(Phi.T @ X @ Phi @ S0)
    if not grad:
        return F
    S = solve_discrete_lyapunov(np.sqrt(gamma) * Phi, S0)
    N = expm_frechet(H * Ac.T, 2 * X @ Phi @ S, compute_expm=False)
    return F, m.shift(C * H * m.B.T @ N) * m.s                                 # dF/da through A5 and A6


def neg(x, gamma):
    F, g = objective(x, gamma, grad=True)
    return -F, -g.ravel()


def one_run(job):
    name, a0, gamma = job; t0 = time.time()
    res = minimize(neg, a0.ravel(), args=(gamma,), jac=True, method='L-BFGS-B', bounds=[(-1, 1)] * 375,
                   options=dict(maxiter=50000, maxfun=10 ** 7, ftol=1e-12, gtol=0.0, maxls=40))
    a = res.x.reshape(5, 75); F, g = objective(a, gamma, grad=True)
    pg = np.where((a >= 1) & (g > 0) | (a <= -1) & (g < 0), 0.0, g)             # gradient with the limits taken into account
    msg = res.message if isinstance(res.message, str) else res.message.decode()
    return dict(name=name, a=a, F=F, F0=objective(a0, gamma), nit=res.nit, nfev=res.nfev, msg=msg, pg=np.abs(pg).max(),
                converged=bool(res.success and 'RELATIVE REDUCTION OF F' in msg.upper()), secs=time.time() - t0)


def brute(a, gamma, steps=20000):
    """Independent check of F: step the ten unit speed starts and add up the discounted rewards."""
    Phi = expm(m.closed(m.gain(a)) * H); X = np.zeros((75, 10)); X[SPEED, np.arange(10)] = 1.0; tot = 0.0
    for k in range(steps):
        X = Phi @ X; tot += gamma ** k * np.einsum('ij,ik,kj->', X, QP, X)
    return -C * tot * S0[SPEED[0], SPEED[0]]


def check():
    rng = np.random.default_rng(1); print(f'c = {C:.6f} | mean P at the start {np.trace(QP @ S0):.4f} | fitted weights {KAPPA}')
    for gamma in (0.95, 0.996):
        for nm, a in (('K = 0', np.zeros((5, 75))), ('0.05 x LQR', m.to_action(0.05 * m.Klqr)), ('random 0.01', m.random_actions(0.01, 1, seed=5)[0])):
            t0 = time.time(); F, g = objective(a, gamma, grad=True); dt = time.time() - t0
            d = rng.standard_normal((5, 75)); eps = 1e-6
            fd = (objective(a + eps * d, gamma) - objective(a - eps * d, gamma)) / (2 * eps)
            print(f'gamma {gamma} | {nm}: F {F:.8f} | by stepping {brute(a, gamma):.8f} | slope along a random direction: '
                  f'formula {np.sum(g * d):.8f}, by difference {fd:.8f} | {1000 * dt:.0f} ms')


def main(gamma):
    from multiprocessing import Pool
    tag = f'g{round(gamma * 1000):d}'; t0 = time.time()
    rand = m.random_actions(SIGMA, 1000, seed=0); F_rand = np.array([objective(a, gamma) for a in rand]); ib = int(np.argmax(F_rand))
    a_lqr = m.to_action(m.Klqr); refs = dict(zero=objective(np.zeros((5, 75)), gamma), lqr=objective(a_lqr, gamma), rand=F_rand[ib])
    jobs = [('K = 0', np.zeros((5, 75)), gamma), ('clipped LQR', a_lqr, gamma)] + [(f'random {i + 1}', rand[i], gamma) for i in range(20)] \
        + [(f'best of 1000 random (no. {ib + 1})', rand[ib], gamma)]
    print(f'discount {gamma} | c = {C:.6f} | random gains: A11 rule, noise {SIGMA}, seed 0 | stable among the 1000: {(F_rand > R_UNSTABLE).sum()}', flush=True)
    print(f'references: K = 0 {refs["zero"]:.6f} | clipped LQR {refs["lqr"]:.6f} | best of 1000 random {refs["rand"]:.6f}', flush=True)
    with Pool(4) as pool:
        runs = []
        for r in pool.imap(one_run, jobs):
            runs.append(r)
            print(f'  start {r["name"]}: {r["F0"]:.6f} -> {r["F"]:.8f} | {r["nit"]} iterations, {r["nfev"]} evaluations, {r["secs"]:.0f} s | '
                  f'converged {r["converged"]} ({r["msg"]}) | largest gradient entry inside the limits {r["pg"]:.2e}', flush=True)
    F = np.array([r['F'] for r in runs]); conv = np.array([r['converged'] for r in runs]); best = int(np.argmax(F))
    near = conv & (F >= F[best] - 0.01 * abs(F[best])); done = F[best] >= max(refs.values())
    K = np.array([m.gain(r['a']) for r in runs])
    print(f'best value {F[best]:.8f} from start {runs[best]["name"]} | best run converged: {bool(conv[best])} | converged runs {conv.sum()} of {len(runs)} | '
          f'converged and within 1 % of the best: {near.sum()} | T0.2 condition (best at least as high as the references): {done}')
    for i in np.flatnonzero(near):
        w = np.linalg.eigvals(m.closed(K[i]))
        print(f'  scored gain from start {runs[i]["name"]}: value {F[i]:.8f} | entries at a limit {(np.abs(runs[i]["a"]) >= 1).sum()} of 375 | largest real part '
              f'{w.real.max():.2e} | smallest swing damping ratio {m.damping(K[i]):.4f} | reward C1 {m.reward(K[i]):.4f} | reward D {m.reward(K[i], "D"):.4f}')
    x_gate = m.starts(GATE_SEED)
    savemat(OUT + f't0s_search_{tag}.mat', dict(
        gamma=gamma, c=C, kappa=KAPPA, Qp=QP, sigma=SIGMA, a=np.array([r['a'] for r in runs]), K=K, F=F, F_start=np.array([r['F0'] for r in runs]),
        converged=conv, near_best=near, best=best + 1, nit=np.array([r['nit'] for r in runs]), nfev=np.array([r['nfev'] for r in runs]),
        proj_grad=np.array([r['pg'] for r in runs]), message=np.array([r['msg'] for r in runs], dtype=object), start_names=np.array([r['name'] for r in runs], dtype=object),
        refs=np.array([refs['zero'], refs['lqr'], refs['rand']]), finished=done, damping=np.array([m.damping(k) for k in K]), damping_zero=m.damping(np.zeros((5, 75))),
        reward_C1=np.array([m.reward(k) for k in K]), reward_D=np.array([m.reward(k, 'D') for k in K]), at_limit=np.array([(np.abs(r['a']) >= 1).sum() for r in runs]),
        K_lqr_clipped=m.gain(a_lqr), x_gate=x_gate, gate_seed=GATE_SEED))
    print(f'saved t0s_search_{tag}.mat | {time.time() - t0:.0f} s in all')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) > 1 and sys.argv[1] == 'check':
        check()
    else:
        main(float(sys.argv[1]) if len(sys.argv) > 1 else 0.95)
