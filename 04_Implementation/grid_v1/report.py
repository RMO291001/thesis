"""Collects W1 to W6, V1 to V8 (= W7), points, dips, side and timing of the results folder into checks.md, checks.json, points.md and dips.md: python report.py"""
import json
from paths import OUT
NAMES = dict(W1='Nothing else changed', W2='The average itself', W3='Trips on purpose', W4='Time step', W5='Short circuit at bus 26, Simulink against Python', W6='Hard case bus 16, Simulink against Python', V1='Same model', V2='At rest', V3='Settled frequency', V4='Time step', V5='Simulink against Python', V6='Limits and protection', V7='Outside check, ANDES 2.0.0', V8='Linear model', points='96 random points (reported)', places='Other places for a short circuit (reported)', dips='Dips on 96 points (reported)', side='Side runs (reported)', timing='Computing time (reported)')


def old(d, now):
    """Says it when a result was made with other files than the present ones."""
    q = [k for k, v in now.items() if d.get('code', {}).get(k) != v]; return f" (**made with older files:** {', '.join(q)})" if q else ''


def main():
    import run_checks as R; now = {k: v for k, v in R.code().items() if not k.endswith(('plots.py', 'report.py'))}
    L = ['# Grid version 1: all measured values', '', 'Written by `report.py` from the saved results; marks and ways of measuring: `06_Documenttaion/pss_drl_plan.md`, sections 2A and 2B. "Python / Simulink" values stand in this order.', '', '| Check | Judged cases that pass | Result |', '|---|---|---|']; short, all_rows = [], {}
    for k, name in NAMES.items():
        f = OUT / f'{k}.json'
        if not f.exists(): L.append(f'| {k} {name} | - | **not run** |'); continue
        d = json.loads(f.read_text(encoding='utf-8')); all_rows[k] = d['rows']; j = [r for r in d['rows'] if r['passed'] is not None]; n = sum(r['passed'] for r in j); L.append(f"| {('W7, ' if k[0] == 'V' else '') + k + ' ' if k[0] in 'VW' else ''}{name} | {f'{n} of {len(j)}' if j else '-'} | {'reported only' if not j else 'pass' if n == len(j) else '**FAIL**'}{old(d, now)} |")
    for k, rows in all_rows.items(): L += ['', f"## {('W7, ' if k[0] == 'V' else '') + k + ': ' if k[0] in 'VW' else ''}{NAMES[k]}", '', '| Case | Measured | Mark | Result |', '|---|---|---|---|'] + [f"| {r['case']} | {r['value'].replace('**passed**', '**exceeded**')} | {r['mark']} | {'reported' if r['passed'] is None else 'pass' if r['passed'] else '**FAIL**'} |" for r in rows]
    if (OUT / 'points.json').exists():                                            # all 96 points, one line each
        runs = json.loads((OUT / 'points.json').read_text(encoding='utf-8'))['runs']; by = {(r['point'], r['event']): r for r in runs}; who = lambda r: ' and '.join(str(q) for q, t in zip((6, 16), r['trip']) if t is not None) or 'none'; top = lambda r: f"{r['reading'][0][1]:.3f} / {r['reading'][1][1]:.3f}"; step = lambda r: '' if r['out_of_step'] is None else ', OUT OF STEP'
        T = ['# The 96 random points (seed 8601), PSS alone', '', 'Written by `report.py`. Loss: 400 MW of the plant named, 60 s. Short circuits of 0.1 s, 20 s: bus 26 (line 26-27 off, the main one), bus 2 (line 2-3 off), bus 16 (line 16-17 off, the hard case) with the protection and with the protection switched off. Average: highest value that the protection of plant 6 / plant 16 reads. Angle: largest change of the angle between two generators.', '', '| Point | Plant 6 (%) | Plant 16 (%) | Load (%) | 35 and 36 | Mode | Loss at | Loss: lowest (Hz), after 60 s (Hz), angle (deg) | Bus 26: trips, average (p.u.), angle (deg) | Bus 2: trips, average, angle | Bus 16: trips, average, lowest (Hz), angle | Bus 16, protection off: average, lowest (Hz), angle |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
        for p in sorted({r['point'] for r in runs}): a, b, c, d, o = (by[p, e] for e in ('loss400', 'short26', 'short2', 'short16', 'short16off')); T.append(f"| {p} | {100 * a['plant'][0]:.0f} | {100 * a['plant'][1]:.0f} | {100 * a['load']:.0f} | {'off' if a['off'] else 'on'} | {a['mode']} | {a['loses']} | {a['lowest']:.3f}, {a['settled']:.3f}, {a['angle_change']:.1f}{step(a)} | {who(b)}, {top(b)}, {b['angle_change']:.1f}{step(b)} | {who(c)}, {top(c)}, {c['angle_change']:.1f}{step(c)} | {who(d)}, {top(d)}, {d['lowest']:.3f}, {d['angle_change']:.1f}{step(d)} | {top(o)}, {o['lowest']:.3f}, {o['angle_change']:.1f}{step(o)} |")
        near = [(r['event'], r['point'], r) for r in runs if any(1.15 <= x[1] <= 1.25 for x in r['reading'])]; T += ['', '## Close cases: highest average between 1.15 and 1.25 p.u.', '', 'The highest averages of the two programs differ by 0.01 to 0.03 p.u. (W2, W5, W6), so these cases can be decided differently by a small change.', '', '| Event | Cases | Points (average of plant 6 / 16) |', '|---|---|---|'] + [f"| {e} | {sum(x[0] == e for x in near)} | {'; '.join(f'{p} {top(r)}' for q, p, r in sorted(near, key=lambda x: x[:2]) if q == e) or '-'} |" for e in ('loss400', 'short26', 'short2', 'short16', 'short16off')]
        (OUT / 'points.md').write_text('\n'.join(T) + '\n', encoding='utf-8')
    if (OUT / 'dips.json').exists():                                              # share of points at which a plant trips
        data = json.loads((OUT / 'dips.json').read_text(encoding='utf-8')); runs = data['runs']; V, H = sorted({r['volt'] for r in runs}), sorted({r['length'] for r in runs}); hit = lambda c: f"{100 * sum(any(x is not None for x in r['would_trip']) for r in c) / max(len(c), 1):.0f}"
        T = ['# Which voltage dips make a plant trip? (96 points of seed 8601, true average, PSS alone)', '', 'Written by `report.py`. Runs of 20 s. Share of the points, in per cent, at which at least one plant trips; protection switched off in the runs, so that the first trip and the highest average are seen without the effect of a trip. After the slash: share of late trips, more than 0.5 s after the end of the dip. In brackets: highest average at any point.']
        for b in (6, 16):
            T += ['', f'## Dip at bus {b}', '', '| Voltage left (p.u.) | ' + ' | '.join(f'{h:.2f} s' for h in H) + ' |', '|---' * (1 + len(H)) + '|'] + [f'| {v:g} | ' + ' | '.join((lambda c: f"{hit(c)} / {100 * sum(r['late'] for r in c) / len(c):.0f} ({max(max(r['highest']) for r in c):.2f})")([r for r in runs if (r['bus'], r['volt'], r['length']) == (b, v, h)]) for h in H) + ' |' for v in V]
            T += ['', 'By plant mode and generators at 35 and 36, all three lengths together:', '', '| Voltage left (p.u.) | on, Q | on, V | off, Q | off, V |', '|---|---|---|---|---|'] + [f'| {v:g} | ' + ' | '.join(hit([r for r in runs if (r['bus'], r['volt'], r['off'], r['mode']) == (b, v, o, m)]) for o in (False, True) for m in 'QV') + ' |' for v in V]
        T += ['', '## Whole ranges, late trips and causes', '', '| Case | Result |', '|---|---|'] + [f"| {r['case']} | {r['value']} |" for r in data['rows'] if r['case'].startswith(('whole', 'late', 'cause'))]
        (OUT / 'dips.md').write_text('\n'.join(T) + '\n', encoding='utf-8')
    made = {k: json.loads((OUT / f'{k}.json').read_text(encoding='utf-8')) for k in NAMES if (OUT / f'{k}.json').exists()}; same = not any(old(d, now) for d in made.values())
    L += ['', '## When, and with which files', '', f"All parts were made with the present files: {'yes' if same else '**no**, see the first table'} (every result stores the checksums of all files; `plots.py` and `report.py` do not count).", '', '| Part | Finished |', '|---|---|'] + [f"| {k} | {d['made']} |" for k, d in made.items()] + ['', '| File | SHA-256 |', '|---|---|'] + [f'| {a} | {b} |' for a, b in now.items()]
    (OUT / 'checks.md').write_text('\n'.join(L) + '\n', encoding='utf-8'); (OUT / 'checks.json').write_text(json.dumps(all_rows, indent=1), encoding='utf-8'); print('\n'.join(L[4:7 + len(NAMES)]))


if __name__ == '__main__': main()
