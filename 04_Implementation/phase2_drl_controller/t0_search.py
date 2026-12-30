"""Phase 2, test T0, part 1: for each reward form, search for the constant gain with the highest reward.
No reinforcement learning. Gains are exactly those the actor can produce (T0.1): K = s(j) x a, a in [-1, 1],
then the A6 shift; rules A4 and A7 apply and an unstable gain gets -300.

Method. The reward jumps to -300 at the edge of stability, and the reward rises towards that edge, so a plain
gradient search stops there. The search therefore has two stages, from every starting point:
  1. L-BFGS-B on the reward formula with a smooth penalty rho x sum(max(0, Re(mu) + delta)^2) on closed-loop
     eigenvalues closer than delta to the edge, for delta = 0.1, 0.03, 0.01, 0.003, 0.001, 0.0003, each started
     from the last result. After each, the true reward (with the -300 rule) is evaluated and the best is kept.
  2. From the best point, gradient steps on the true reward, halving the step until the reward rises
     (an unstable gain is never accepted).
Starting points (T0.2): a = 0, the LQR gain clipped to the A5 limits, the first 20 of 1000 random gains
(A11 rule, noise from step 0, seed 0), and the best of those 1000.
Run from the project root. Writes results/t0_search.mat and prints a summary. Seeds: 0 only.
"""
import sys, time
import numpy as np
from scipy.io import loadmat, savemat
from scipy.optimize import minimize
sys.path.insert(0, '04_Implementation/phase2_drl_controller'); sys.stdout.reconfigure(encoding='utf-8')
from p2env import Model, R_UNSTABLE
OUT = '04_Implementation/phase2_drl_controller/results/'
m = Model(); sigma = float(loadmat(OUT + 'step0_values.mat')['sigma'].squeeze())
FORMS = (('main: C1, swing modes', 'C1', m.swing), ('P as printed, swing modes', 'P', m.swing), ('C1, all eigenvalues', 'C1', m.all))
TAGS = ('main', 'P', 'C1all'); FILE = 't0_search.mat'
if len(sys.argv) > 1 and sys.argv[1] == 'D':                     # variant D of the plan, section 5b: python t0_search.py D
    FORMS = (('variant D, swing modes', 'D', m.swing),); TAGS = ('D',); FILE = 't0_search_D.mat'
DELTAS = (0.1, 0.03, 0.01, 0.003, 0.001, 0.0003); RHO = 1e4
evals = [0]


def penalised(a, form, idx, delta):
    """-(reward formula) + penalty and its gradient in a. The formula is used even where the gain is unstable."""
    a = a.reshape(5, 75); K = m.gain(a); w, V = np.linalg.eig(m.closed(K)); L = np.linalg.inv(V); evals[0] += 1
    mt = m.match(w); J, gre, gim = m.cost(w[mt[idx]], m.lam0[idx], form)
    G = np.zeros((5, 75))
    for k, gr, gi in zip(mt[idx], gre, gim):
        D = -np.outer(L[k] @ m.B, V[:, k]); G += gr * D.real + gi * D.imag
    # the all-angles-together eigenvalue of A (-0.000005) cannot be moved by a gain with the A6 shift; leave it out
    viol = np.maximum(0.0, w.real + delta); viol[np.argmin(np.abs(w - m.lam0[np.argmax(m.lam0.real)]))] = 0.0
    for k in np.flatnonzero(viol > 0):
        D = -np.outer(L[k] @ m.B, V[:, k]); G += RHO * 2 * viol[k] * D.real
    return J + RHO * np.sum(viol ** 2), (m.shift(G) * m.s).ravel()


def true_reward(a, form, idx, grad=False):
    evals[0] += 1
    return m.reward_action(a, form, idx, grad=grad)


def climb(a, form, idx, iters=300):
    """Stage 2: gradient steps on the true reward with step halving; never accepts a lower reward."""
    r, g = true_reward(a, form, idx, grad=True); step = 1e-3
    for _ in range(iters):
        ok = False
        for _ in range(12):
            b = np.clip(a + step * g.reshape(a.shape), -1, 1); rb = true_reward(b, form, idx)
            if rb > r + 1e-12:
                ok = True; break
            step /= 2
        if not ok:
            break
        a = b; r, g = true_reward(a, form, idx, grad=True); step *= 2
    return a, r


if __name__ == '__main__':
    rand = m.random_actions(sigma, 1000, seed=0); out = {}
    print(f'random gains: A11 rule, noise {sigma}, seed 0 | penalty weight {RHO:g} | deltas {DELTAS}')
    for tag, (name, form, idx) in zip(TAGS, FORMS):
        t0 = time.time(); evals[0] = 0
        r_rand = np.array([m.reward_action(a, form, idx) for a in rand]); ibest = int(np.argmax(r_rand))
        a_lqr = m.to_action(m.Klqr); refs = dict(zero=m.reward_action(np.zeros((5, 75)), form, idx), lqr=m.reward_action(a_lqr, form, idx), rand=r_rand[ibest])
        starts = [('K = 0', np.zeros((5, 75))), ('clipped LQR', a_lqr)] + [(f'random {i + 1}', rand[i]) for i in range(20)] + [(f'best of 1000 random (no. {ibest + 1})', rand[ibest])]
        rows = []; best = (-np.inf, None, None)
        for sname, a0 in starts:
            a = a0.copy().ravel(); cand = (true_reward(a0, form, idx), a0.copy())
            for dl in DELTAS:
                res = minimize(penalised, a, args=(form, idx, dl), jac=True, method='L-BFGS-B', bounds=[(-1, 1)] * 375,
                               options=dict(maxiter=400, maxfun=600, ftol=1e-14, gtol=1e-10))
                a = res.x; r = true_reward(a.reshape(5, 75), form, idx)
                if r > cand[0]:
                    cand = (r, a.reshape(5, 75).copy())
            a2, r2 = climb(cand[1], form, idx)
            rows.append((cand[0], r2)); print(f'  {name} | start {sname}: after stage 1 {cand[0]:.4f}, after stage 2 {r2:.4f}')
            if r2 > best[0]:
                best = (r2, a2.copy(), sname)
        K = m.gain(best[1]); w = np.linalg.eigvals(m.closed(K))
        done = best[0] >= max(refs.values())
        print(f'{name}: best reward {best[0]:.4f} (from start {best[2]}) | K = 0: {refs["zero"]:.4f} | clipped LQR: {refs["lqr"]:.4f} | '
              f'best of 1000 random: {refs["rand"]:.4f} | search finished by the T0.2 condition: {done}')
        print(f'    reward evaluations {evals[0]} | {time.time() - t0:.0f} s | entries at a limit {(np.abs(best[1]) > 0.999).sum()} of 375 | '
              f'largest real part {w.real.max():.2e} | smallest swing damping ratio {m.damping(K):.4f} (K = 0: {m.damping(np.zeros((5, 75))):.4f})')
        out.update({f'a_{tag}': best[1], f'K_{tag}': K, f'r_{tag}': best[0], f'refs_{tag}': np.array([refs['zero'], refs['lqr'], refs['rand']]),
                    f'starts_{tag}': np.array(rows), f'evals_{tag}': evals[0], f'damping_{tag}': m.damping(K), f'finished_{tag}': done})
    K_lqr = m.gain(m.to_action(m.Klqr))
    out.update(K_lqr_clipped=K_lqr, damping_lqr_clipped=m.damping(K_lqr), damping_zero=m.damping(np.zeros((5, 75))), sigma=sigma,
               rewards_lqr_clipped=np.array([m.reward(K_lqr, f, i) for _, f, i in FORMS]))
    savemat(OUT + FILE, out); print('saved', FILE)
