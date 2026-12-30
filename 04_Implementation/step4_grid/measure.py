"""Measures used for our runs and for the ANDES runs alike. Definitions: 06_Documenttaion/pss_drl_plan.md, section 2."""
import numpy as np


def average(speed, weight):
    """Average speed deviation (Hz), weighted by inertia. speed: (time, machine) in Hz; weight: H x rating, zero for a disconnected machine."""
    return speed @ weight / weight.sum()


def settled(t, f, window=5.0):
    """Last value, and by how much the average frequency still moves in the last `window` seconds."""
    k = t >= t[-1] - window; return float(f[-1]), float(np.ptp(f[k]))


def swing_frequency(t, speed, weight, t_event, first=1.0, last=11.0, band=(.2, 3.0)):
    """Main swing of the region against bus 39 (last column): largest spectral peak after removing a second-degree trend."""
    k = (t >= t_event + first - 1e-9) & (t <= t_event + last + 1e-9); w = weight.copy(); w[-1] = 0; y = speed @ w / w.sum() - speed[:, -1]; y, x = y[k], t[k]
    y = y - np.polyval(np.polyfit(x - x[0], y, 2), x - x[0]); n = 2 ** 18; h = x[1] - x[0]; A = abs(np.fft.rfft(y * np.hanning(len(y)), n)); F = np.fft.rfftfreq(n, h); b = (F >= band[0]) & (F <= band[1]); i = np.argmax(np.where(b, A, 0))
    peaks = [j for j in np.where(b)[0][1:-1] if A[j] > A[j - 1] and A[j] >= A[j + 1]]; peaks = sorted(peaks, key=lambda j: -A[j])[:3]
    return float(F[i]), [(round(float(F[j]), 3), round(float(A[j] / A[i]), 3)) for j in peaks], bool(i in (np.where(b)[0][0], np.where(b)[0][-1]))


def droop(imbalance, R, rating, D, f0=60.0):
    """Settled deviation (Hz) by the droop formula. imbalance and ratings in 100 MVA, R and D on the machine rating."""
    return -f0 * imbalance / (np.sum(rating / R) + np.sum(D * rating))
