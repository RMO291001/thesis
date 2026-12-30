"""One figure per event, PSS alone: frequency, generator speeds, voltages at the plants, plant currents. Left all generators connected, right buses 35 and 36 off.
Reads the saved runs of check M4 (step 2 ms, constant reactive power): python plots.py"""
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import grid4 as N
OUT = N.HERE / 'results'; INK, SOFT, GRID, GRAY = '#191919', '#666666', '#e4e4e4', '#b9b9b9'; C = ('#257de0', '#f47230', '#00b894')
TITLE = {'a': 'Loss of all of plant 6 at 1 s', 'b': 'Loss of half of plant 6 at 1 s', 'c': 'Voltage dip at bus 16 to 0.5 p.u., 1.00 to 1.15 s'}


def load():
    R = {}
    for f in sorted(OUT.glob('M4_[0-9].npz')):
        z = np.load(f)
        for i, l in enumerate(z['labels']): R[str(l)] = {k: (z[k] if k == 't' else z[k][i]) for k in z.files if k != 'labels'}
    return R


def main():
    plt.rcParams.update({'font.size': 9, 'axes.edgecolor': GRAY, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': GRID, 'grid.linewidth': .6, 'figure.facecolor': 'white'})
    R = load()
    for e, title in TITLE.items():
        fig, ax = plt.subplots(4, 2, figsize=(10, 10), sharex=True, sharey='row', constrained_layout=True); fig.suptitle(title + ' - PSS alone, plants at constant reactive power', x=.01, ha='left', fontweight='bold')
        for c, (p, head) in enumerate((('T09', 'All generators connected (T09)'), ('S09', 'Generators at buses 35 and 36 off (S09)'))):
            r = R[f'{p} Q {e}']; t = r['t']; w = r['X'][:, N.IX['speed']] / 2 / np.pi; on = np.where(r['on'] > 0)[0]; a = ax[:, c]; a[0].set_title(head, loc='left', color=INK, fontsize=10)
            a[0].plot(t, 60 + r['f'], color=C[0], lw=2)
            big = max((i for i in on if i != 9), key=lambda i: np.ptp(w[:, i] - r['f']))                      # the machine that swings most against the average
            for i in on:
                if i not in (9, big): a[1].plot(t, 60 + w[:, i], color=GRAY, lw=.9, label='other generators' if i == next(j for j in on if j not in (9, big)) else None)
            a[1].plot(t, 60 + w[:, big], color=C[1], lw=1.6, label=f'bus {30 + big} (largest swing)'); a[1].plot(t, 60 + w[:, 9], color=C[0], lw=1.6, label='bus 39 (large outside grid)'); a[1].legend(frameon=False, fontsize=8, ncol=1, loc='upper right')
            for j, b in enumerate(N.G.PLANT_BUS):
                a[2].plot(t, abs(r['V'][:, 10 + j]), color=C[j], lw=1.8, label=f'bus {b}')
                gone = 0.0 if (e == 'a' and j == 0) else 1.0; cur = np.hypot(r['X'][:, N.IX['Ip']][:, j], r['X'][:, N.IX['Iq']][:, j]); share = np.where(t >= 1.0, gone if e == 'a' else (.5 if e == 'b' and j == 0 else 1.0), 1.0)
                a[3].plot(t, cur * share, color=C[j], lw=1.8, label=f'plant {b}')
            a[3].axhline(N.FULL['IMAX'], color=SOFT, lw=1, ls='--'); a[3].text(8 if e == 'c' else 20, N.FULL['IMAX'] + .015, 'limit 1.1', ha='right', va='bottom', color=SOFT, fontsize=8); a[2].legend(frameon=False, fontsize=8, ncol=2, loc='lower right'); a[3].legend(frameon=False, fontsize=8, ncol=2, loc='lower right'); a[3].set_xlabel('time (s)'); a[3].set_xlim(0, 8 if e == 'c' else 20); a[3].set_ylim(0, 1.25)
        for i, y in enumerate(('average frequency (Hz)', 'generator speed (Hz)', 'voltage (p.u.)', 'plant current (share of the\nwhole plant\'s rating)')): ax[i, 0].set_ylabel(y)
        fig.savefig(OUT / f'event_{e}.png', dpi=140); plt.close(fig); print(f'event_{e}.png')


if __name__ == '__main__': main()
