"""Phase 2, step 0: read the red curve (local PSS control) of Paper 2's Fig. 5(a) into numbers.
Uses the paper only, never the model. Pixel rule as in Phase 1: a pixel is red if red is above 180 and
green and blue are below 120. Only picture columns with a red pixel are used; the legend and the inset
are left out. Run from the project root. Writes results/fig5a_red.mat.
"""
import glob, io, os, sys
import numpy as np, pymupdf
from PIL import Image
from scipy.io import savemat
sys.stdout.reconfigure(encoding='utf-8')
OUT = '04_Implementation/phase2_drl_controller/results/'


def groups(on):
    on = np.flatnonzero(on)
    return [g for g in np.split(on, np.flatnonzero(np.diff(on) > 1) + 1) if len(g)]


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    d = pymupdf.open(glob.glob('01_ Papers/2.*.pdf')[0])
    im = Image.open(io.BytesIO(d.extract_image(d[7].get_images()[1][0])['image'])).convert('RGB')
    a = np.asarray(im).astype(int); print('Fig. 5 picture', a.shape[1], 'x', a.shape[0])
    a = a[:, :495]                                                   # panel (a) only
    dark = a.max(2) < 90
    # frame of the panel: the long dark lines
    cols = [g.mean() for g in groups(dark.sum(0) > 0.6 * 290)]; rows = [g.mean() for g in groups(dark.sum(1) > 0.6 * 380)]
    left, right, top, bottom = cols[0], cols[-1], rows[0], rows[-1]
    print(f'frame: left {left:.1f}, right {right:.1f}, top {top:.1f}, bottom {bottom:.1f}')
    # tick marks: short dark marks just outside the frame
    xt = [g.mean() for g in groups(dark[int(bottom) + 5:int(bottom) + 9, int(left) - 5:int(right) + 6].sum(0) >= 3)]
    yt = [g.mean() for g in groups(dark[:int(bottom) + 6, int(left) - 9:int(left) - 5].sum(1) >= 3)]
    xt = [x + int(left) - 5 for x in xt]
    print('x ticks at', np.round(xt, 1), '| y ticks at', np.round(yt, 1))
    assert len(xt) == 6 and len(yt) == 3, (len(xt), len(yt))
    px = np.polyfit(xt, np.arange(6.0), 1); py = np.polyfit(yt, [1.0, 0.5, 0.0], 1)
    print(f'{1 / px[0]:.2f} px per s | {abs(py[0]):.5f} per px | misfit of ticks {abs(np.polyval(px, xt) - np.arange(6)).max():.4f} s, '
          f'{abs(np.polyval(py, yt) - [1, .5, 0]).max():.4f}')
    red = (a[..., 0] > 180) & (a[..., 1] < 120) & (a[..., 2] < 120)
    # leave out the legend and the inset: boxes found from their own frames would be fragile, so they are fixed here
    c1 = int(np.polyval(np.polyfit(np.arange(6.0), xt, 1), 0.55)); r1 = int(np.polyval(np.polyfit([1.0, 0.5, 0.0], yt, 1), 0.62))
    c2 = int(np.polyval(np.polyfit(np.arange(6.0), xt, 1), 2.45)); r2 = int(np.polyval(np.polyfit([1.0, 0.5, 0.0], yt, 1), 0.16))
    red[:r1, c1:] = False                                            # legend: above P = 0.62, right of t = 0.55 s
    red[:r2, c2:] = False                                            # inset: above P = 0.16, right of t = 2.45 s
    red[:, :int(left) + 1] = False; red[int(bottom):, :] = False
    cc = np.flatnonzero(red.any(0)); rr = np.array([np.flatnonzero(red[:, c]).mean() for c in cc])
    span = np.array([np.ptp(np.flatnonzero(red[:, c])) + 1 for c in cc])
    tc, vc = np.polyval(px, cc), np.polyval(py, rr)
    grid = np.round(np.arange(0, 5.0001, 0.02), 2)
    # a grid time is used only if a red column lies within half a column of it on each side
    w = abs(px[0])
    ok = np.array([np.any(np.abs(tc - g) <= w) for g in grid])
    val = np.interp(grid, tc, vc)
    print(f'red columns {len(cc)} of {int(right - left)} | grid times with red {ok.sum()} of {len(grid)} | '
          f'tallest red run in one column {span.max()} px = {span.max() * abs(py[0]):.3f}')
    print('value at first times:', np.round(val[:6], 3), '| hump:', round(float(val[(grid > 0.5) & (grid < 1.2)].max()), 3),
          'at', grid[(grid > 0.5) & (grid < 1.2)][val[(grid > 0.5) & (grid < 1.2)].argmax()], 's')
    savemat(OUT + 'fig5a_red.mat', dict(t=grid, P=val, visible=ok, t_col=tc, P_col=vc, col_span_px=span,
                                        per_px=abs(py[0]), px_per_s=1 / px[0]))
    print('saved fig5a_red.mat')
