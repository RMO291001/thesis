"""Phase 2, step 0: the values that rules A3, A5, A11 and A16 give, the check of finding 1, and the
fixed starts (test set seed 2026, gate starts seed 2027). No training, no AI control is scored here.
Run from the project root after read_fig5.py. Writes results/step0_values.mat.
"""
import sys
import numpy as np
from scipy.io import loadmat, savemat
from scipy.optimize import minimize
sys.path.insert(0, '04_Implementation/phase2_drl_controller'); sys.stdout.reconfigure(encoding='utf-8')
from p2env import Model, SPEED, ANGLE, GENS
OUT = '04_Implementation/phase2_drl_controller/results/'
m = Model(); Z = np.zeros((5, 75))

# ---- A3
ab_swing, ab_all = m.weight(m.swing), m.weight(m.all)
print(f'A3  alpha = beta = {ab_swing:.6f} (swing modes, {len(m.swing)} eigenvalues = 9 pairs, sum Im^2 = {np.sum(m.lam0[m.swing].imag**2):.1f})')
print(f'    alpha = beta = {ab_all:.8f} (all 75 eigenvalues, sum Im^2 = {np.sum(m.lam0.imag**2):.1f})')
print('    reward at K = 0:', [round(m.reward(Z, f, i), 6) for f in ('C1', 'P') for i in (m.swing, m.all)])

# ---- A5
print(f'A5  s(j): smallest {m.s.min():.4f}, largest {m.s.max():.2f}, median {np.median(m.s):.3f} | LQR gain stable: {not m.unstable(m.Klqr)}')

# ---- A11
print('A11 share of 200 random gains that are stable (seed 0):')
sigma = None; share = {}
for sg in (0.3, 0.1, 0.03, 0.01, 0.003):
    a = m.random_actions(sg, 200, seed=0); share[sg] = np.mean([not m.unstable(m.gain(x)) for x in a])
    print(f'    noise {sg}: {100 * share[sg]:.1f} % stable')
    if sigma is None and share[sg] >= 0.5:
        sigma = sg
print('    chosen noise:', sigma)

# ---- finding 1: does the printed reward prefer less damping?
print('Finding 1, by calculation on the nine swing modes:')
l0 = m.lam0[m.swing]
for name, dre in (('real parts moved 0.1 towards zero (less damping)', +0.1), ('real parts moved 0.1 away from zero (more damping)', -0.1)):
    mu = l0 + dre
    P = -ab_swing * (np.sum(mu.real**2 - l0.real**2) + np.sum(mu.imag**2)); C1 = -ab_swing * (np.sum((mu.real - l0.real)**2) + np.sum(mu.imag**2))
    print(f'    {name}: printed form {P:.3f}, form C1 {C1:.3f} (no change: -10)')
f1 = []
for c in (-0.02, 0.0, 0.05, 0.2, 1.0):
    K = m.shift(c * m.Klqr)
    f1.append((c, m.damping(K), m.reward(K, 'P'), m.reward(K, 'C1')))
    print(f'    gain = {c:+.2f} x LQR: smallest swing damping ratio {f1[-1][1]:.4f} | printed form {f1[-1][2]:.2f} | form C1 {f1[-1][3]:.2f}')

# ---- starts
ref = loadmat('04_Implementation/phase1_pss_baseline/results/reference_curves.mat')
x_fig = np.zeros(75); x_fig[SPEED] = 2 * np.pi * ref['f6'][:, 0]
test, gate = m.starts(2026), m.starts(2027)
print('starts: figure start speeds [Hz]', np.round(ref['f6'][:, 0], 3))
print('        test set seed 2026, first start [Hz]', np.round(test[0, SPEED] / 2 / np.pi, 3))
print('        gate starts seed 2027, first start [Hz]', np.round(gate[0, SPEED] / 2 / np.pi, 3))

# ---- A16: weights fitted to the red curve of Fig. 5(a)
fig = loadmat(OUT + 'fig5a_red.mat'); vis = fig['visible'].ravel().astype(bool); y = fig['P'].ravel()
X, _ = m.simulate(x_fig, n=251); S = m.terms(X); S0 = S[:, 0]

def scaled(k):
    return k @ S / (k @ S0)

def gap(k, w=vis):
    return float(np.sqrt(np.mean((scaled(np.asarray(k, float))[w] - y[w]) ** 2)))

def obj(p):                                   # kappa >= 0 and adding up to 1, through squares
    k = np.asarray(p) ** 2
    return gap(k / k.sum()) if k[:2].sum() > 1e-12 else 9.0

best = None
rng = np.random.default_rng(0)
for p0 in [np.array(v, float) for v in ((1, 0, 0), (0, 1, 0), (1, 1, 1), (1, 0, 1), (0, 1, 1), (1, 1, 0))] + list(rng.uniform(0, 1, (30, 3)) ** 3):
    for scale in (1.0,):
        r = minimize(obj, p0 + 1e-3, method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-12, maxiter=20000))
        if best is None or r.fun < best.fun:
            best = r
kappa = best.x ** 2; kappa = kappa / kappa.sum(); kappa[kappa < 1e-9] = 0; kappa = kappa / kappa.sum()
eq = np.ones(3)
print(f'A16 fitted kappa1, kappa2, kappa3 = {kappa[0]:.6f}, {kappa[1]:.6f}, {kappa[2]:.6f} (add up to 1)')
print(f'    RMS gap to the visible red curve: fitted {gap(kappa):.4f} | equal weights {gap(eq):.4f} | '
      f'first term only {gap([1, 0, 0]):.4f} | second only {gap([0, 1, 0]):.4f} | mean of the red curve {y[vis].mean():.3f}')
late = vis & (fig['t'].ravel() >= 0.2)
print(f'    same from 0.2 s on (after the steep start): fitted {gap(kappa, late):.4f} | equal {gap(eq, late):.4f}')
h = (fig['t'].ravel() > 0.5) & (fig['t'].ravel() < 1.2)
print(f'    second hump: picture {y[h].max():.3f} | fitted {scaled(kappa)[h].max():.3f} | equal {scaled(eq)[h].max():.3f}')
print(f'    sizes of the three sums at their largest: {S[0].max():.3f}, {S[1].max():.3f}, {S[2].max():.4f} (rad/s)^2, (rad/s)^2, rad^2')

savemat(OUT + 'step0_values.mat', dict(
    alpha_beta_swing=ab_swing, alpha_beta_all=ab_all, swing_index=m.swing + 1, lam0=m.lam0, s=m.s, Klqr=m.Klqr,
    sigma=sigma, sigma_levels=np.array(list(share)), sigma_share_stable=np.array(list(share.values())),
    kappa_fitted=kappa, kappa_equal=eq, fit_gap=gap(kappa), equal_gap=gap(eq), x_fig=x_fig, x_test=test, x_gate=gate,
    finding1=np.array(f1), gens=GENS, speed_index=SPEED + 1, angle_index=ANGLE + 1, T=0.035, h=0.02))
print('saved step0_values.mat')
