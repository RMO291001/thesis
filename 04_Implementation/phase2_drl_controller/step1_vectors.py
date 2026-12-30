"""Phase 2, step 1: test T1(c) in Python, and the Python side of T1(a, b, d) saved for MATLAB to compare.
Run from the project root after step0_values.py. Writes results/step1_vectors.mat.
"""
import sys
import numpy as np
from scipy.io import loadmat, savemat
sys.path.insert(0, '04_Implementation/phase2_drl_controller'); sys.stdout.reconfigure(encoding='utf-8')
from p2env import Model, Env, R_UNSTABLE
OUT = '04_Implementation/phase2_drl_controller/results/'
m = Model(); v = loadmat(OUT + 'step0_values.mat'); x_fig = v['x_fig'].ravel(); Z = np.zeros((5, 75))

# T1(a): the environment with zero action and no noise, 0-20 s from the figure's start
env = Env(m, noise=0.0, steps=1000); x = env.reset(x_fig); Xa = [x]
for _ in range(1000):
    x, r, done = env.step(Z); Xa.append(x)
Xa = np.array(Xa).T

# T1(b): rewards for K = 0 and two other gains, four combinations of form and eigenvalue set
a_rand = m.random_actions(0.01, 3, seed=11)[2]
gains = dict(zero=Z, lqr005=m.shift(0.05 * m.Klqr), random=m.gain(a_rand))
rew = np.array([[m.reward(K, f, i) for f in ('C1', 'P') for i in (m.swing, m.all)] for K in gains.values()])
print('T1(b) Python rewards (rows: K = 0, 0.05 x LQR, a random gain; columns: C1 swing, C1 all, P swing, P all)'); print(np.round(rew, 6))

# T1(c): a gain known to destabilise is flagged, the LQR gain is not; rule A7 against the second check
K_bad = m.shift(-0.5 * m.Klqr)
print('T1(c) destabilising gain (-0.5 x LQR): flagged', m.unstable(K_bad), '| reward', m.reward(K_bad),
      '| LQR gain flagged', m.unstable(m.Klqr), '| LQR with the A6 shift flagged', m.unstable(m.shift(m.Klqr)))
agree = {}
for sg in (0.03, 0.01):
    G = [m.gain(a) for a in m.random_actions(sg, 200, seed=0)]
    u1 = np.array([m.unstable(K) for K in G]); u2 = np.array([m.unstable_second(K) for K in G]); agree[sg] = (u1 == u2).sum()
    print(f'      200 random gains, noise {sg}: unstable by A7 {u1.sum()}, by the second check {u2.sum()}, same answer {agree[sg]} of 200')
c_ok = m.unstable(K_bad) and m.reward(K_bad) == R_UNSTABLE and not m.unstable(m.Klqr) and all(a == 200 for a in agree.values())
print('T1(c) ->', 'PASS' if c_ok else 'FAIL')

# T1(d): one step from a non-trivial state with a random action, no noise
x1 = Xa[:, 37]; env.reset(x1); x2, r2, _ = env.step(a_rand)
# the environment's noise path against the plain path, as a self-check of the block exponential
e0 = Env(m, noise=0.0); e0.reset(x1); xa, _, _ = e0.step(a_rand)
e1 = Env(m, noise=1e-300); e1.reset(x1); xb, _, _ = e1.step(a_rand)
print('noise path equals plain path without noise: largest difference', float(np.abs(xa - xb).max()))
savemat(OUT + 'step1_vectors.mat', dict(Xa=Xa, rewards=rew, K_lqr005=gains['lqr005'], a_rand=a_rand, K_rand=gains['random'],
                                        x1=x1, x2=x2, r2=r2, K_bad=K_bad, t1c_pass=c_ok))
print('saved step1_vectors.mat')
