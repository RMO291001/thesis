"""Compares saved Simulink runs (sim_<label>.mat, made by model/wc_checks.m) with the Python runs (py_<label>.npz) in the results folder. Used by run_checks.py for W2, W3, W5, W6 and V5, V6.
Labels: point_mode_event; "off" at the end: protection switched off, "lag": protection with the old lag; "fine": first 1.3 s, every solver step."""
import hashlib, json, sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent / 'step4_grid'))                          # at the end: files with the same names exist there
import numpy as np
from scipy.io import loadmat
import measure as S
from export_data import SHUNT
import gridv1 as N
from paths import HERE, OUT, OLD
MODEL = HERE.parent / 'model' / 'thesis_wc.slx'
py = lambda l: np.load(OUT / f'py_{l}.npz'); sim = lambda l: loadmat(OUT / f'sim_{l}.mat', simplify_cells=True)['r']; START = 90                                     # START: reading at 0.9 s, before every event
md5 = lambda f: hashlib.md5(Path(f).read_bytes()).hexdigest()
RUNS = [f'{p}_Q_{e}' for p in ('T09', 'S09') for e in ('loss400', 'loss6', 'dip16')] + ['S09_V_loss400', 'S09_V_dip16']                                                 # V5
MORE, TRIPS = ['T09_Q_pulse30', 'T09_Q_pulse16', 'T09_Q_none', 'S09_Q_none'], ['T09_Q_low', 'T09_Q_high', 'T09_Q_over']                                              # V5, W3
LATE = ['S09_V_shallow']                                                                                                                                             # V5, reported only: dip to 0.8 p.u. for 0.10 s, plant 16 trips late
MAIN, HARD = [f'{p}_{m}_short26' for p in ('T09', 'S09') for m in 'QV'], [f'{p}_Q_short16{x}' for x in ('', 'off') for p in ('T09', 'S09')]                         # W5, W6
FINE, LAGS = [f'{p}_Q_fine{b}' for b in (26, 16) for p in ('T09', 'S09')], ['T09_Q_short16lag', 'S09_Q_short16lag']                                                 # W2; the switch, reported only


def same_model(labels):
    """Were all runs made with the model file, the data file, wc_case.m and wc_run.m as they are now?"""
    now = tuple(md5(MODEL.with_name(f)) for f in ('thesis_wc.slx', 'wc_data.json', 'wc_case.m', 'wc_run.m')); old = [l for l in labels if tuple(str(sim(l).get(k, '')).lower() for k in ('model_md5', 'data_md5', 'case_md5', 'run_md5')) != now]; return old, now[0]


def true_mean(t, V, T=1 / 60):
    """True average of the last T seconds of a signal, at every sample (straight lines between the samples)."""
    c = np.concatenate([[0], np.cumsum((V[1:] + V[:-1]) / 2 * np.diff(t))]); return np.where(t - t[0] >= T, (c - np.interp(t - T, t, c)) / T, V[0])


def change(a, on, t):
    """Largest angle change after the event: largest difference between two machines of the change of their angles (deg)."""
    d = (a - a[0])[:, on][t >= 1.0]; return float((d.max(1) - d.min(1)).max())


def trips(s):
    """Trip times of both plants in Simulink, None = no trip."""
    return [None if np.isnan(x) else float(x) for x in np.ravel(s['trip_time'])]


def same_trips(a, b):
    """The same plants trip, within 0.02 s of each other."""
    return all((x is None) == (y is None) and (x is None or abs(x - y) < .02) for x, y in zip(a, b))


say = lambda x: ' / '.join('-' if q is None else f'{q:.4f} s' for q in x)


def pair(l, row, check, trip=None, start=None):
    """One event in both programs. trip: None = the same plants must trip or not trip; 'no' = no trip allowed. start: marks for the start point are judged (V5) or reported."""
    p, s = py(l), sim(l); on, t = p['on'] > 0, p['t']; rows = []
    if s['reached'] < 59.98: return [row(check, l, f"solver stopped at {float(s['reached']):.2f} s (a solver failure, not grid instability)", 'the run must finish', False)]
    dv = abs(s['V_pu'][START] - p['V0']).max(); dp = max(100 * abs(s['Pe_pu'][START] / p['Pe_pu'][0] - 1)[on].max(), 100 * abs(s['plant_P_MW'][START] / p['plant_P_MW'][0] - 1).max()); rows.append(row(check, f'{l}: start', f'largest gap of 39 voltages {dv:.1e} p.u., of generator and plant power {dp:.1e} %', '0.001 p.u., 0.5 %' if start else 'reported', dv < .001 and dp < .5 if start else None))
    d = json.loads(str(p['summary'])); w = p['weight']; low = float(np.ravel(s['extremes']['frequency_Hz'])[0]); fs, fp = float(s['frequency_Hz'][-1]), float(p['frequency_Hz'][-1]); qs = S.swing_frequency(t, np.where(on, s['speed_Hz'], 0), w, 1.0); qp = S.swing_frequency(t, np.where(on, p['speed_Hz'], 0), w, 1.0); a, b = change(p['angle_deg'], on, t), change(s['angle_deg'], on, t)
    gp, gs = d['trip'], trips(s); hp, hs = [x[1] for x in d['reading']], np.array(s['extremes']['plant_Vprot_pu'])[1]; ok = [abs(fs - fp) < .02, abs(low - d['lowest']) < .05, abs(qs[0] / qp[0] - 1) < .05, abs(b - a) < max(.05 * a, .5), same_trips(gp, gs) and (trip != 'no' or gp == gs == [None, None])]
    rows.append(row(check, l, f"settled {fp:.4f}/{fs:.4f} Hz ({fs - fp:+.4f}); lowest {d['lowest']:.4f}/{low:.4f} ({low - d['lowest']:+.4f}); swing {qp[0]:.3f}/{qs[0]:.3f} Hz ({100 * (qs[0] / qp[0] - 1):+.1f} %); largest angle change {a:.2f}/{b:.2f} deg ({b - a:+.2f}, {100 * (b / a - 1):+.1f} %); trips of plants 6 and 16: Python {say(gp)}, Simulink {say(gs)}; highest average that the protection reads, plant 6 {hp[0]:.3f}/{hs[0]:.3f}, plant 16 {hp[1]:.3f}/{hs[1]:.3f} p.u.", '0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, ' + ('no trip' if trip == 'no' else 'same trips within 0.02 s'), all(ok),
                    settled=[fp, fs], lowest=[d['lowest'], low], swing=[qp[0], qs[0]], angle_change=[a, b], trips=[gp, gs], reading=[hp, hs.tolist()], met=[bool(x) for x in ok], steps=int(s['steps']), seconds=float(s['seconds'])))
    return rows


def files(row, check, labels): old, now = same_model(labels); return row(check, 'Simulink runs from the model and data files as they are now', f"model MD5 {now[:8]}; other files: {old or 'none'}", 'none', not old)


def V5(row):
    rows = [r for l in RUNS for r in pair(l, row, 'V5', start=True)]
    for l, what in (('T09_Q_pulse30', 'test signal at exciter 30'), ('T09_Q_pulse16', 'test signal at plant 16')):
        p, s = py(l), sim(l); g = int(np.argmax(abs(p['speed_Hz']).max(0))); i, j = np.argmax(abs(p['speed_Hz'][:, g])), np.argmax(abs(s['speed_Hz'][:, g])); a, b = p['speed_Hz'][i, g], s['speed_Hz'][j, g]
        rows.append(row('V5', what, f'generator {30 + g}: peak {1000 * a:+.4f}/{1000 * b:+.4f} mHz ({100 * (b / a - 1):+.2f} %) at {i / 100:.2f}/{j / 100:.2f} s', 'same direction, 10 %', a * b > 0 and abs(b / a - 1) < .1))
    for l in ('T09_Q_none', 'S09_Q_none'): s = sim(l); on = np.array(s['on']) > 0; m = float(abs(np.array(s['extremes']['speed_Hz'])[:, on]).max()); rows.append(row('V2', f'{l}, Simulink', f"largest movement {m:.1e} Hz in {float(s['reached']):.0f} s", 'reported (0.001 Hz in Python)'))
    p, s = py(LATE[0]), sim(LATE[0]); d = json.loads(str(p['summary'])); at = lambda t: int(np.argmin(abs(p['t'] - t))); rows.append(row('V5', 'S09_V_shallow: dip at bus 16 to 0.8 p.u. for 0.10 s, late trip', f"trips of plants 6 and 16: Python {say(d['trip'])}, Simulink {say(trips(s))}; at 5 s: converters of plant 16 {p['plant_V_pu'][at(5), 1]:.3f}/{s['plant_V_pu'][at(5), 1]:.3f} p.u., bus 16 {p['grid_V_pu'][at(5), 1]:.3f}/{s['V_pu'][at(5), 15]:.3f} (before the dip {p['plant_V_pu'][0, 1]:.3f} and {p['grid_V_pu'][0, 1]:.3f}); lowest {d['lowest']:.3f}/{float(np.ravel(s['extremes']['frequency_Hz'])[0]):.3f} Hz", 'reported'))
    return rows + [files(row, 'V5', RUNS + MORE + LATE)]


def W5(row): return [r for l in MAIN for r in pair(l, row, 'W5', 'no')] + [files(row, 'W5', MAIN)]


def W6(row):
    rows = [r for l in HARD for r in pair(l, row, 'W6')] + [files(row, 'W6', HARD)]
    for l in HARD[2:]: d = json.loads(str(py(l)['summary'])); rows.append(row('W6', f'{l}: when the protection would have tripped', f"Python {say(d['would_trip'])}", 'reported'))
    for l in LAGS:                                                                    # the lag as a switch: the new model against the saved run of the first version
        s, f = sim(l), OLD / f'sim_{l[:-3]}.mat'
        if not f.exists(): rows.append(row('W6', f'{l}: new model against the first version', 'the old run is not on this computer', 'reported')); continue
        o = loadmat(f, simplify_cells=True)['r']; n = len(s['t']); on = np.array(s['on']) > 0; rows.append(row('W6', f'{l}: new model with the lag against the model of 29 December, 10 s', f"largest gap: speeds {abs(s['speed_Hz'] - o['speed_Hz'][:n])[:, on].max():.1e} Hz, angles {abs(s['angle_deg'] - o['angle_deg'][:n])[:, on].max():.1e} deg; trips {say(trips(s))}", 'reported'))
    return rows


def W2(row):
    """(b): the value that the protection reads in Simulink against the average calculated here from the voltage of the plant's bus at every solver step."""
    rows = []
    for l in FINE:
        s = sim(l); t, V, R = (np.array(s[k]) for k in ('raw_t', 'raw_V', 'raw_reading')); d = json.loads(str(py(l)['summary']))
        for j, b in enumerate(N.PLANT_BUS):
            m = true_mean(t, V[:, j]); k = int(np.argmax(m)); a, c = float(R[:, j].max()), float(m.max()); rows.append(row('W2', f"(b) {l.replace('fine', 'short circuit at bus ')}, plant {b}", f"protection reads at most {a:.4f}, average from the bus voltage {c:.4f} p.u. ({a - c:+.4f}) at {t[k]:.4f} s; largest gap at any time {abs(R[:, j] - m).max():.4f}; bus voltage at most {V[:, j].max():.3f}; {len(t)} solver steps. Python reads at most {d['reading'][j][1]:.4f}; trips {say(d['trip'])}, Simulink {say(trips(s))}", '0.01 p.u.', abs(a - c) < .01, gap=a - c, highest=[d['reading'][j][1], a]))
    return rows + [files(row, 'W2', FINE)]


def crossing(t, y, side, level):
    """When a reading passes the level (straight line between the samples)."""
    k = np.where(side * (y - level) > 0)[0]
    if not len(k): return None
    k = int(k[0]); return float(t[0]) if k == 0 else float(t[k - 1] + (t[k] - t[k - 1]) * (level - y[k - 1]) / (y[k] - y[k - 1]))


def lag(t, V, T=1 / 60):
    """First-order lag of the voltage, the reading of the first version."""
    y = [V[0]]; n = 10
    for k in range(1, len(t)):
        x = y[-1]
        for q in range(1, n + 1): x += (t[k] - t[k - 1]) / n / T * (V[k - 1] + q / n * (V[k] - V[k - 1]) - x)
        y.append(x)
    return np.array(y)


def table_trip(t, V, table):
    """When the table asks for a trip, calculated from the voltage at the grid bus alone (own code, not the one of the model): the first moment at which the average of the last
    cycle has been beyond the level of a row for the time of that row. Returns (time, row) or (None, None)."""
    y = true_mean(t, V, table['window']); since, rows = {}, [(1, *r) for r in table['over']] + [(-1, *r) for r in table['under']]
    for k in range(1, len(t)):
        for q in np.linspace(0, 1, 11)[1:]:
            x, now = y[k - 1] + q * (y[k] - y[k - 1]), t[k - 1] + q * (t[k] - t[k - 1])
            for side, level, T in rows:
                if side * (x - level) <= 0: since.pop((side, level), None)
                elif now - since.setdefault((side, level), now) >= T - 1e-9: return float(now), ('above ' if side > 0 else 'below ') + f'{level:g} p.u. for {T:g} s'
    return None, None


def W3(row):
    """Trips on purpose at T09. The time counts from the moment at which the average (own code, from the bus voltage: Python every 1 ms, Simulink at every solver step) passes the level."""
    rows, found = [], {}
    for w, side, level, T, name in (('low', -1, .9, 6.0, 'below 0.9 for 6 s'), ('high', 1, 1.1, 1.0, 'above 1.1 for 1 s'), ('over', 1, 1.2, 0.0, 'above 1.2 at once')):
        l = f'T09_Q_{w}'; p, s = py(l), sim(l); gp, gs = json.loads(str(p['summary']))['trip'], trips(s)
        for who, t, V, trip in (('Python', p['t'], p['grid_V_pu'][:, 1], gp[1]), ('Simulink', s['raw_t'], s['raw_V'][:, 1], gs[1])):
            y = true_mean(t, V); when = crossing(t, y, side, level)
            if trip is None or when is None: rows.append(row('W3', f'plant 16, {name}, {who}', f'trip {trip}, level passed {when}', 'within 0.02 s', False)); continue
            k = (t >= when) & (t <= trip); inside = f', stays between {y[k].min():.3f} and {y[k].max():.3f}' if T else ''; found[w, who] = trip
            rows.append(row('W3', f'plant 16, {name}, {who}', f'average passes {level} p.u. at {when:.4f} s ({1000 * (when - 1):.1f} ms after the event){inside}; trip at {trip:.4f} s, {trip - when - T:+.4f} s against the table', 'within 0.02 s', abs(trip - when - T) < .02, gap=trip - when - T))
        g = found.get((w, 'Simulink'), np.nan) - found.get((w, 'Python'), np.nan); rows.append(row('W3', f'plant 16, {name}, both programs', f'trips {g:+.4f} s apart; plant 6: {gp[0]} / {gs[0]}', 'within 0.02 s', abs(g) < .02 and gp[0] == gs[0], gap=g))
    return rows + [files(row, 'W3', TRIPS)]


def limits(rows, row, what, ext, o):
    """V6a: ext = list of dicts with field, pss (low, high), valve_above_limit, valve_low, current."""
    x = lambda k, f: f(e[k] for e in ext); over = dict(field=max(o['EMIN'] - min(e['field'][0] for e in ext), max(e['field'][1] for e in ext) - o['EMAX']), PSS=max(o['PMIN'] - min(e['pss'][0] for e in ext), max(e['pss'][1] for e in ext) - o['PMAX']), valve=max(x('valve_above_limit', max), o['VMIN'] - x('valve_low', min)), current=x('current', max) - o['IMAX'])
    rows.append(row('V6', f'(a) {what}, {len(ext)} runs', 'above or below the limit: ' + ', '.join(f"{k} {v:+.6f}{' (at the limit)' if abs(v) < 1e-6 else ''}" for k, v in over.items()) + ' p.u.', '0.000001 p.u.', all(v <= 1e-6 for v in over.values()), over=over))


def V6(row, forced, o):
    rows = []; limits(rows, row, 'forced, Python', [d['over'] for d in forced], o); ext = []; load = lambda f: json.loads((OUT / f'{f}.json').read_text(encoding='utf-8'))
    for f in ('V2', 'V3'): ext += [r['summary']['over'] for r in load(f)['rows']]
    ext += [d['over'] for f in ('V4', 'W4') for d in load(f)['summaries']] + [json.loads(str(py(l)['summary']))['over'] for l in RUNS + MAIN + HARD]; limits(rows, row, 'events, Python (V2 to V5, W4 to W6)', ext, o); ext = []
    for l in RUNS + MAIN + HARD + ['T09_Q_none', 'S09_Q_none']:
        s = sim(l); on = np.array(s['on']) > 0; e = {k: np.array(s['extremes'][k]) for k in ('Efd_pu', 'PSS_pu', 'valve_pu', 'plant_I_pu')}; a = on[:9]; ext.append(dict(field=[e['Efd_pu'][0, :9][a].min(), e['Efd_pu'][1, :9][a].max()], pss=[e['PSS_pu'][0, :9][a].min(), e['PSS_pu'][1, :9][a].max()], valve_above_limit=float((e['valve_pu'][1] - o['VMAX'])[on].max()), valve_low=float(e['valve_pu'][0][on].min()), current=float(e['plant_I_pu'][1].max())))
    limits(rows, row, 'events, Simulink (V5, W5, W6)', ext, o); return rows
