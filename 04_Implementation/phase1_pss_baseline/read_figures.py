"""Phase 1, step 1: read the published curves into numbers. Uses the papers only, never the model.

Main reference : first version of Paper 2 (arXiv v1), p. 7, Fig. 6(a, c): exact lines, 0-5 s, 19 curves.
Second reference: Paper 2, p. 8, Fig. 4(a, d): a picture, read by pixel for 5-9.5 s.
Pixel rule fixed in the plan before any run: a pixel belongs to a curve if its own colour is above 180
and the other two are below 120. Edges of 4(d) are moved inwards by half the line thickness, which is
the median thickness over 8.5-9.5 s. Run from the project root. Writes results/reference_curves.mat.
"""
import glob, io, sys
import numpy as np, pymupdf
from PIL import Image
from scipy.io import savemat
sys.path.insert(0, '05_Thesis_Knowledge/Paper2_data'); sys.stdout.reconfigure(encoding='utf-8')
from check_published_curves import curves

def lines(dark, lo, hi, need):
    """Centres of dark lines (grid and frame) along one direction."""
    n = dark[lo:hi].sum(0) if dark.ndim == 2 else dark
    on = np.flatnonzero(n > need * (hi - lo)); groups = np.split(on, np.flatnonzero(np.diff(on) > 1) + 1)
    return [float(g.mean()) for g in groups if len(g)]

def panel(a, x_rng, y_rng, y_ticks):
    """Pixel-to-value maps of one panel from its grid lines. Returns (t of column, value of row)."""
    dark = a.max(2) < 100; sub = dark[y_rng[0]:y_rng[1], x_rng[0]:x_rng[1]]
    cols = [c + x_rng[0] for c in lines(sub, 0, sub.shape[0], 0.35)]
    rows = [r + y_rng[0] for r in lines(sub.T, 0, sub.shape[1], 0.35)]
    cols, rows = cols[1:-1], rows[1:-1]                        # drop the frame
    assert len(cols) == 11 and len(rows) == len(y_ticks), (len(cols), len(rows))
    px, py = np.polyfit(cols, np.arange(0, 21, 2), 1), np.polyfit(rows, y_ticks, 1)
    print(f'  grid: {len(cols)} time lines, {len(rows)} value lines | {1/px[0]:.2f} px per s | {abs(py[0]):.5f} per px |',
          'largest misfit of a grid line', round(float(abs(np.polyval(px, cols) - np.arange(0, 21, 2)).max()), 4), 's,',
          round(float(abs(np.polyval(py, rows) - y_ticks).max()), 5))
    return (lambda c: np.polyval(px, c)), (lambda r: np.polyval(py, r)), px, py

if __name__ == '__main__':
    t6, f6, a6 = curves()
    d = pymupdf.open(glob.glob('01_ Papers/2.*.pdf')[0])
    im = Image.open(io.BytesIO(d.extract_image(d[7].get_images()[0][0])['image'])).convert('RGB')
    a = np.asarray(im).astype(int); print('Fig. 4 picture', a.shape[1], 'x', a.shape[0])
    red = (a[..., 0] > 180) & (a[..., 1] < 120) & (a[..., 2] < 120)
    blue = (a[..., 2] > 180) & (a[..., 0] < 120) & (a[..., 1] < 120)
    grid = np.round(np.arange(5, 9.5001, 0.02), 2)
    print('panel (a), speeds [Hz]'); tA, vA, pxA, _ = panel(a, (145, 690), (40, 462), [0.2, 0.1, 0.0, -0.1, -0.2])
    print('panel (d), angles [rad]'); tD, vD, pxD, _ = panel(a, (145, 690), (536, 958), [0.2, 0.0, -0.2, -0.4])
    colsA = np.arange(int(np.ceil((4.9 - pxA[1]) / pxA[0])), int((9.6 - pxA[1]) / pxA[0]) + 1)
    r = np.array([np.flatnonzero(red[40:462, c]).mean() + 40 if red[40:462, c].any() else np.nan for c in colsA])
    miss = int(np.isnan(r).sum()); ok = ~np.isnan(r)
    red4 = np.interp(grid, tA(colsA[ok]), vA(r[ok]))
    colsD = np.arange(int(np.ceil((4.9 - pxD[1]) / pxD[0])), int((9.6 - pxD[1]) / pxD[0]) + 1)
    top = np.array([np.flatnonzero(blue[536:958, c]).min() + 536 for c in colsD]).astype(float)
    bot = np.array([np.flatnonzero(blue[536:958, c]).max() + 536 for c in colsD]).astype(float)
    late = (tD(colsD) >= 8.5) & (tD(colsD) <= 9.5); thick = float(np.median((bot - top + 1)[late]))
    top4 = np.interp(grid, tD(colsD), vD(top + (thick - 1) / 2)); bot4 = np.interp(grid, tD(colsD), vD(bot - (thick - 1) / 2))
    print(f'red curve: {len(colsA)} columns, {miss} without a red pixel (filled by interpolation) | 4(d) line thickness {thick:.0f} px')
    print('flat-line scores (best constant, RMS): red', round(float(red4.std()), 5), 'Hz | top edge', round(float(top4.std()), 5), 'rad | bottom edge', round(float(bot4.std()), 5), 'rad')
    # the two figures against each other, 3.5-4.9 s, as a check of this reading
    g2 = np.round(np.arange(3.5, 4.9001, 0.02), 2); k = np.round(g2 / 0.02).astype(int)
    cA = np.arange(int(np.ceil((3.4 - pxA[1]) / pxA[0])), int((5.0 - pxA[1]) / pxA[0]) + 1)
    rr = np.array([np.flatnonzero(red[40:462, c]).mean() + 40 if red[40:462, c].any() else np.nan for c in cA]); o = ~np.isnan(rr)
    cD = np.arange(int(np.ceil((3.4 - pxD[1]) / pxD[0])), int((5.0 - pxD[1]) / pxD[0]) + 1)
    tp = np.array([np.flatnonzero(blue[536:958, c]).min() + 536 for c in cD]) + (thick - 1) / 2
    bt = np.array([np.flatnonzero(blue[536:958, c]).max() + 536 for c in cD]) - (thick - 1) / 2
    rms = lambda x: round(float(np.sqrt(np.mean(x ** 2))), 5)
    print('picture against exact curves, 3.5-4.9 s (RMS): red', rms(np.interp(g2, tA(cA[o]), vA(rr[o])) - f6[9, k]), 'Hz | top',
          rms(np.interp(g2, tD(cD), vD(tp)) - a6[:, k].max(0)), 'rad | bottom', rms(np.interp(g2, tD(cD), vD(bt)) - a6[:, k].min(0)), 'rad')
    savemat('04_Implementation/phase1_pss_baseline/results/reference_curves.mat',
            dict(t6=t6, f6=f6, a6=a6, t4=grid, red4=red4, top4=top4, bot4=bot4, thickness_px=thick, red_columns_missing=miss))
    print('saved reference_curves.mat | exact curves', f6.shape, a6.shape, '| picture samples', len(grid))
