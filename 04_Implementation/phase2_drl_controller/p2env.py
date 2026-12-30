"""Phase 2: Paper 2's control problem on the linear 39-bus model, with the rules of
06_Documenttaion/phase2_plan.md (approved, D-006). Shared by step 0, step 1 and T0.

Units: speed states are rad/s, angles are electrical radians. Generators 1-10 are buses 30-39.
Controlled generators 1, 2, 3, 4, 9 (buses 30, 31, 32, 33, 38). Control signal u = -K x, added to the PSS.
neData.mat names: its B2 is Paper 2's B1 (control), its B1 is Paper 2's B2 (disturbance).
"""
import os
import numpy as np
from scipy.io import loadmat
from scipy.linalg import expm, solve_continuous_are
from scipy.optimize import linear_sum_assignment

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, '05_Thesis_Knowledge', 'Paper2_data', 'neData.mat')
SPEED = np.array([2, 9, 17, 25, 33, 41, 49, 57, 65, 73]) - 1      # generators 1-10, zero-based
ANGLE = SPEED - 1
GENS = np.array([1, 2, 3, 4, 9])                                   # controlled generators
H = 0.02                                                           # A10: time step [s]
T_SWITCH = 0.035                                                   # Paper 2, p. 7
UNSTABLE = 1e-6                                                    # A7
R_UNSTABLE = -300.0                                                # Paper 2, p. 6


def _dense(m):
    return np.asarray(m.toarray() if hasattr(m, 'toarray') else m, dtype=float)


class Model:
    TIE = 1e-6                                                     # tie-break weight in the A4 matching

    def __init__(self):
        m = loadmat(DATA)
        self.A = _dense(m['A'])
        self.B = _dense(m['B2'])[:, GENS - 1]                      # control inputs of the five generators
        self.Bd = _dense(m['B1'])                                  # disturbance inputs
        self.Q = _dense(m['Q'])
        self.lam0 = np.linalg.eigvals(self.A)                      # open loop = with PSS, no AI control
        f = np.abs(self.lam0.imag) / (2 * np.pi)
        self.swing = np.flatnonzero((f >= 0.1) & (f <= 2.0))       # both members of each pair
        self.all = np.arange(75)
        self.Klqr = self.lqr()
        self.s = np.abs(self.Klqr).max(0)                          # A5: one scale per state
        self.Pol = expm(self.A * H)

    def lqr(self):
        """LQR gain for the five generators, Q from neData.mat, R = identity (A5, control C4)."""
        X = solve_continuous_are(self.A, self.B, self.Q, np.eye(5))
        return self.B.T @ X

    # ---- gains
    def shift(self, K):
        """A6: each generator's ten angle gains are shifted so that they add up to zero."""
        K = K.copy()
        K[:, ANGLE] -= K[:, ANGLE].mean(1, keepdims=True)
        return K

    def gain(self, a):
        """A5 then A6: actor output a (5 x 75, each in [-1, 1]) to the gain K."""
        return self.shift(self.s * np.asarray(a).reshape(5, 75))

    def to_action(self, K):
        """Gain to actor output, clipped to [-1, 1] (columns with zero scale give 0)."""
        a = np.divide(K, self.s, out=np.zeros_like(K), where=self.s > 0)
        return np.clip(a, -1, 1)

    def random_actions(self, sigma, n, seed=0):
        """A11 sampling rule: a = tanh(noise), noise normal with standard deviation sigma."""
        return np.tanh(sigma * np.random.default_rng(seed).standard_normal((n, 5, 75)))

    # ---- eigenvalues, stability, reward
    def closed(self, K):
        return self.A - self.B @ K

    def unstable(self, K):
        return np.linalg.eigvals(self.closed(K)).real.max() > UNSTABLE          # A7

    def unstable_second(self, K):
        """Second check for T1(c): drop the eigenvalue whose direction is the all-angles-together shift."""
        w, V = np.linalg.eig(self.closed(K))
        e = np.zeros(75); e[ANGLE] = 1 / np.sqrt(10)
        k = np.argmax(np.abs(e @ V) / np.linalg.norm(V, axis=0))
        return np.delete(w, k).real.max() > UNSTABLE

    def match(self, mu):
        """A4: each open-loop eigenvalue gets one closed-loop eigenvalue, smallest total distance over all 75.
        Tie-break (added in step 1, see TIE): among matchings of equal total distance, real eigenvalues can be
        paired in many ways, so the cost is distance + TIE x distance^2, which prefers the smallest squares."""
        d = np.abs(self.lam0[:, None] - mu[None, :])
        r, c = linear_sum_assignment(d + self.TIE * d ** 2)
        out = np.empty(75, dtype=int); out[r] = c
        return out

    def weight(self, idx):
        """A3: alpha = beta, sized so that the reward is -10 with no AI control."""
        return 10.0 / np.sum(self.lam0[idx].imag ** 2)

    def cost(self, mu, l0, form):
        """J of one reward form for matched closed-loop eigenvalues mu and open-loop l0, with dJ/dRe and dJ/dIm.
        'C1': the paper's words. 'P': eq. 10a as printed. 'D': variant D of the plan, section 5b (our own)."""
        if form == 'C1':
            c = 10.0 / np.sum(l0.imag ** 2)                        # A3
            return c * (np.sum((mu.real - l0.real) ** 2) + np.sum(mu.imag ** 2)), c * 2 * (mu.real - l0.real), c * 2 * mu.imag
        if form == 'P':
            c = 10.0 / np.sum(l0.imag ** 2)
            return c * (np.sum(mu.real ** 2 - l0.real ** 2) + np.sum(mu.imag ** 2)), c * 2 * mu.real, c * 2 * mu.imag
        if form == 'D':
            r = np.abs(mu); z = -mu.real / r; z0 = -l0.real / np.abs(l0); c = 10.0 / np.sum((1 - z0) ** 2)
            slow = np.maximum(0.0, mu.real - l0.real)
            return (c * (np.sum(slow ** 2) + np.sum((1 - z) ** 2)), c * (2 * slow + 2 * (1 - z) * mu.imag ** 2 / r ** 3),
                    c * (-2 * (1 - z) * mu.real * mu.imag / r ** 3))
        raise ValueError(form)

    def reward(self, K, form='C1', idx=None, grad=False):
        """Reward = -J for the gain K. idx: which open-loop eigenvalues enter (default: swing modes).
        Unstable gain: -300 (A7, A15). With grad=True also returns d(reward)/dK."""
        idx = self.swing if idx is None else idx
        w, V = np.linalg.eig(self.closed(K))
        if w.real.max() > UNSTABLE:
            return (R_UNSTABLE, np.zeros_like(K)) if grad else R_UNSTABLE
        m = self.match(w)[idx]; J, gre, gim = self.cost(w[m], self.lam0[idx], form)
        if not grad:
            return -J
        L = np.linalg.inv(V)                                       # rows are left eigenvectors
        G = np.zeros_like(K)                                       # d(mu_k)/dK = -(L[k] B)^T V[:, k]^T
        for k, gr, gi in zip(m, gre, gim):
            D = -np.outer(L[k] @ self.B, V[:, k])
            G += gr * D.real + gi * D.imag
        return -J, -G

    def reward_action(self, a, form='C1', idx=None, grad=False):
        """Reward as a function of the actor output a; gradient taken through A5 and A6."""
        a = np.asarray(a).reshape(5, 75)
        if not grad:
            return self.reward(self.gain(a), form, idx)
        r, g = self.reward(self.gain(a), form, idx, grad=True)
        return r, self.shift(g) * self.s                           # the A6 shift is its own adjoint

    def damping(self, K):
        """Smallest damping ratio of the nine swing modes, followed by rule A4."""
        w = np.linalg.eigvals(self.closed(K)); mu = w[self.match(w)[self.swing]]
        return float(np.min(-mu.real / np.abs(mu)))

    # ---- energy measure and simulation
    @staticmethod
    def terms(X):
        """The three sums of eq. 19 for states X (75 x n): A16."""
        w = X[SPEED]; th = X[ANGLE[:9]] - X[ANGLE[9]]
        s1 = (2 * 10 * (w ** 2).sum(0) - 2 * w.sum(0) ** 2)        # sum over i, j of (w_i - w_j)^2, ten generators
        return np.vstack([s1, (w[:9] ** 2).sum(0), (th ** 2).sum(0)])

    def energy(self, X, kappa, x0):
        """P(t) of eq. 19, divided by its value at the disturbance x0."""
        return kappa @ self.terms(X) / (kappa @ self.terms(x0.reshape(75, 1))).item()

    def simulate(self, x0, K=None, kappa=None, n=251, switch=True, T=T_SWITCH):
        """Step exactly with the gain held for one step (A10), noise off (A12). With switching (A19)
        the AI gain is on while scaled P is above T. Returns states (75 x n) and the on/off flags."""
        X = np.zeros((75, n)); X[:, 0] = x0; on = np.zeros(n, dtype=bool)
        if K is None:
            for k in range(1, n):
                X[:, k] = self.Pol @ X[:, k - 1]
            return X, on
        Pcl = expm(self.closed(K) * H); p0 = (kappa @ self.terms(x0.reshape(75, 1))).item()
        for k in range(1, n):
            on[k - 1] = (not switch) or (kappa @ self.terms(X[:, k - 1:k])).item() / p0 > T
            X[:, k] = (Pcl if on[k - 1] else self.Pol) @ X[:, k - 1]
        return X, on

    @staticmethod
    def starts(seed, n=20):
        """A13: ten generator speeds drawn evenly between -0.2 and +0.2 Hz, other states zero."""
        f = np.random.default_rng(seed).uniform(-0.2, 0.2, (n, 10))
        X = np.zeros((n, 75)); X[:, SPEED] = 2 * np.pi * f
        return X


class Env:
    """Training environment (steps 2 onwards; built and tested in step 1, not used for training yet).
    State: all 75 model states. Action: 5 x 75 values in [-1, 1]. Reward: -J of the gain, -300 and
    end of episode for an unstable gain (A15). Noise of 0.01 through the disturbance input (A12)."""

    def __init__(self, model, form='C1', idx=None, noise=0.01, steps=500, seed=0):
        self.m, self.form, self.idx, self.noise, self.steps = model, form, idx, noise, steps
        self.rng = np.random.default_rng(seed)

    def reset(self, x0=None):
        if x0 is None:
            x0 = np.zeros(75); x0[SPEED] = 2 * np.pi * self.rng.uniform(-0.2, 0.2, 10)
        self.x, self.k = np.array(x0, dtype=float), 0
        return self.x.copy()

    def step(self, a):
        K = self.m.gain(a); r = self.m.reward(K, self.form, self.idx); self.k += 1
        if r == R_UNSTABLE:
            return self.x.copy(), r, True
        Ac = self.m.closed(K); nd = self.m.Bd.shape[1]
        if self.noise > 0:                                         # exact step with the input held: block exponential
            M = np.zeros((75 + nd, 75 + nd)); M[:75, :75] = Ac; M[:75, 75:] = self.m.Bd
            E = expm(M * H); self.x = E[:75, :75] @ self.x + E[:75, 75:] @ (self.noise * self.rng.standard_normal(nd))
        else:
            self.x = expm(Ac * H) @ self.x
        return self.x.copy(), r, self.k >= self.steps
