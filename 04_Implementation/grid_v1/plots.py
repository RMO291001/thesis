"""One figure per event, PSS alone, Python and Simulink in one picture: frequency, generator speeds, voltage at the plants' 345 kV buses, the average that the protection reads, plant currents.
And one figure per short circuit with the first 0.3 s, from the runs with every solver step. Reads the runs of V5, W2, W5 and W6: python plots.py"""
import json
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import check_simulink as C
from paths import OUT
INK, SOFT, GRID, GRAY = '#191919', '#666666', '#e4e4e4', '#b9b9b9'; COL = ('#257de0', '#f47230')
EVENTS = {'loss400': ('400 MW of plant 6 lost at 1 s', 30), 'loss6': ('Loss of all of plant 6 at 1 s', 30), 'dip16': ('Voltage dip at bus 16 to 0.5 p.u., 1.00 to 1.15 s', 8),
          'short26': ('Main short circuit: bus 26, 1.00 to 1.10 s, then line 26-27 off', 8), 'short16': ('Hard case: short circuit at bus 16, 1.00 to 1.10 s, then line 16-17 off; the protection switches plant 16 off', 30)}


def main():
    plt.rcParams.update({'font.size': 9, 'axes.edgecolor': GRAY, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': GRID, 'grid.linewidth': .6, 'figure.facecolor': 'white'}); dash = dict(color=INK, lw=.9, ls=(0, (4, 3)))
    for e, (title, end) in EVENTS.items():
        fig, ax = plt.subplots(5, 2, figsize=(10.5, 13.5), sharex=True, sharey='row', constrained_layout=True); fig.suptitle(title + '\nPSS alone, plants with constant reactive power. Colour: Python; thin dashed: Simulink', x=.01, ha='left', fontweight='bold', fontsize=10.5)
        for c, (p, head) in enumerate((('T09', 'All generators connected (T09)'), ('S09', 'Generators at buses 35 and 36 off (S09)'))):
            r, s = C.py(f'{p}_Q_{e}'), C.sim(f'{p}_Q_{e}'); t = r['t']; q = t <= end + 1e-9; t = t[q]; on = np.where(r['on'] > 0)[0]; a = ax[:, c]; a[0].set_title(head, loc='left', color=INK, fontsize=10); w, v = r['speed_Hz'][q], s['speed_Hz'][q]
            a[0].plot(t, r['frequency_Hz'][q], color=COL[0], lw=2.4, label='Python'); a[0].plot(t, s['frequency_Hz'][q], label='Simulink', **dash); a[0].legend(frameon=False, fontsize=8, loc='upper right' if e.startswith('loss') else 'lower right')
            big = max((i for i in on if i != 9), key=lambda i: np.ptp(w[:, i] - r['frequency_Hz'][q])); rest = [i for i in on if i not in (9, big)]                                     # the generator that swings most against the average
            for i in rest: a[1].plot(t, 60 + w[:, i], color=GRAY, lw=.9, label='other generators (Python)' if i == rest[0] else None)
            for i, k, name in ((big, 1, f'bus {30 + big} (swings most against the average)'), (9, 0, 'bus 39 (large outside grid)')): a[1].plot(t, 60 + w[:, i], color=COL[k], lw=2.2, label=name); a[1].plot(t, 60 + v[:, i], **dash)
            a[1].legend(frameon=False, fontsize=8, loc='upper right')
            for j, b in enumerate((6, 16)):
                k = r['plant_P_MW'][q][:, j]; connected = np.ones(len(t)); left = 1 - (400 / r['plant0_MW'][0] if e == 'loss400' else 1.0) if e.startswith('loss') and j == 0 else 1.0; connected[t >= 1.0] = left; con = [connected * np.where(t >= (np.inf if x is None or x != x else x), 0, 1) for x in (json.loads(str(r['summary']))['trip'][j], C.trips(s)[j])]                         # current of the whole plant, on its full rating
                a[2].plot(t, r['grid_V_pu'][q][:, j], color=COL[j], lw=2.2, label=f'bus {b}'); a[2].plot(t, s['V_pu'][q][:, b - 1], **dash); a[3].plot(t, r['reading_pu'][q][:, j], color=COL[j], lw=2.2, label=f'plant {b}'); a[3].plot(t, s['plant_Vprot_pu'][q][:, j], **dash); cur = lambda z, k: np.hypot(z['plant_Ip_pu'][q][:, j], z['plant_Iq_pu'][q][:, j]) * con[k]; a[4].plot(t, cur(r, 0), color=COL[j], lw=2.2, label=f'plant {b}'); a[4].plot(t, cur(s, 1), **dash)
            a[4].axhline(1.1, color=SOFT, lw=1, ls=':'); a[4].text(end, 1.115, 'limit 1.1', ha='right', va='bottom', color=SOFT, fontsize=8); a[3].axhline(1.2, color=SOFT, lw=1, ls=':'); a[3].text(end, 1.205, 'above 1.2: trips at once', ha='right', va='bottom', color=SOFT, fontsize=8); [x.legend(frameon=False, fontsize=8, ncol=2, loc='lower right') for x in a[2:]]; a[4].set_xlabel('time (s)'); a[4].set_xlim(0, end); a[4].set_ylim(0, 1.25)
        for i, y in enumerate(('average frequency (Hz)', 'generator speed (Hz)', 'voltage at the 345 kV bus (p.u.)', 'average over one cycle that\nthe protection reads (p.u.)', 'plant current (share of the\nwhole plant\'s rating)')): ax[i, 0].set_ylabel(y)
        ax[3, 0].set_ylim(top=max(1.29, ax[3, 0].get_ylim()[1]))
        fig.savefig(OUT / f'event_{e}.png', dpi=140); plt.close(fig); print(f'event_{e}.png')
    for b, line in ((26, '26-27'), (16, '16-17')):                                # the first 0.3 s, every solver step
        fig, ax = plt.subplots(2, 2, figsize=(10.5, 6.6), sharex=True, sharey=True, constrained_layout=True); fig.suptitle(f'Short circuit at bus {b}, 1.00 to 1.10 s, then line {line} off: what the plant protection sees\nPlants with constant reactive power. Colour: Python; thin dashed: Simulink', x=.01, ha='left', fontweight='bold', fontsize=10.5)
        for c, (p, head) in enumerate((('T09', 'all generators connected (T09)'), ('S09', 'generators at buses 35 and 36 off (S09)'))):
            r, s = C.py(f'{p}_Q_fine{b}'), C.sim(f'{p}_Q_fine{b}')
            for j, u in enumerate((6, 16)):
                a = ax[j, c]; a.set_title(f'Plant {u}, {head}', loc='left', color=INK, fontsize=9.5); a.plot(r['t'], r['grid_V_pu'][:, j], color=GRAY, lw=1.6, label=f'voltage of bus {u}'); a.plot(s['raw_t'], s['raw_V'][:, j], **dict(dash, lw=.7)); a.plot(r['t'], r['reading_pu'][:, j], color=COL[j], lw=2.4, label='average over one cycle'); a.plot(s['raw_t'], s['raw_reading'][:, j], **dash)
                a.axhline(1.2, color=SOFT, lw=1, ls=':'); a.text(1.298, 1.21, 'above 1.2: trips at once', ha='right', va='bottom', color=SOFT, fontsize=8); a.legend(frameon=False, fontsize=8, loc='lower right'); a.set_xlim(.98, 1.3)
            ax[1, c].set_xlabel('time (s)'); ax[c, 0].set_ylabel('voltage (p.u.)')
        fig.savefig(OUT / f'protection_{b}.png', dpi=140); plt.close(fig); print(f'protection_{b}.png')

    fig, ax = plt.subplots(2, 1, figsize=(10.5, 6.6), sharex=True, constrained_layout=True); fig.suptitle('Dip at bus 16 to 0.8 p.u. for 0.10 s, S09, voltage control: the control stays frozen and plant 16 trips many seconds later\nColour: Python; thin dashed: Simulink; grey: Python test run in which the control is not frozen above 1.1 p.u.', x=.01, ha='left', fontweight='bold', fontsize=10.5)
    r, f, s = C.py('S09_V_shallow'), np.load(OUT / 'free_S09_V_shallow.npz'), C.sim('S09_V_shallow'); end = 20
    for a, k, m, y, limit, text in ((ax[0], 'plant_V_pu', 'plant_V_pu', 'voltage at the converters\nof plant 16 (p.u.)', 1.1, 'above 1.1: slow voltage control frozen'), (ax[1], 'reading_pu', 'plant_Vprot_pu', 'average over one cycle that the\nprotection of plant 16 reads (p.u.)', 1.1, 'above 1.1 for 1 s: trips')):
        a.plot(f['t'], f[k][:, 1], color=GRAY, lw=1.8, label='Python, not frozen above 1.1 p.u.'); a.plot(r['t'], r[k][:, 1], color=COL[1], lw=2.4, label='Python, the model'); a.plot(s['t'], s[m][:, 1], label='Simulink, the model', **dash); a.axhline(limit, color=SOFT, lw=1, ls=':'); a.text(end, limit + .002, text, ha='right', va='bottom', color=SOFT, fontsize=8); a.set_ylabel(y); a.set_xlim(0, end)
    ax[0].set_ylim(.95, 1.25); ax[1].set_ylim(.95, 1.2); ax[0].legend(frameon=False, fontsize=8, loc='upper right', ncol=3); ax[1].set_xlabel('time (s)'); fig.savefig(OUT / 'late_dip.png', dpi=140); plt.close(fig); print('late_dip.png')


if __name__ == '__main__': main()
