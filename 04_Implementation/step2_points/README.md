# Step 2: operating points with two solar plants

Step 2 of `06_Documenttaion/renewable_plan.md` (go-ahead D-036; rules, sources and assumptions in its section 3, committed before building as b63bfd4). Own code, no toolbox, no gain search, no training.

## Result (2026-12-28)
| | 27 design points | 30 test points | 16 side-case points |
|---|---|---|---|
| Solve | 27 | 30 | 16 |
| Voltage, p.u. | 0.983 to 1.065 | 0.983 to 1.065 | 0.960 to 1.059 |
| Largest branch flow | 1,088 MVA (5-6) | 988 MVA (5-6) | 1,066 MVA (5-6) |
| Points with a branch above its MATPOWER rating (worst) | 10 (117%, 16-17) | 4 (113%, 16-17) | 5 (117%, 4-5) |
| Points with a generator outside its reactive limits: data file / MATPOWER | 0 / 27 | 0 / 30 | 0 / 16 |
| Least damped mode, PSS alone: lowest damping ratio | 9.1%, 1.07 Hz | 9.7%, 1.07 Hz | 11.3%, 1.07 Hz |
| Plan's safety limits met with the PSS alone | 27 | 30 | 16 |

- **Check 1 (plants at zero output): pass.** Swing modes equal to the rebuilt model with corrected loads within 1e-12 per second.
- **Check 2 (very fast converter): pass.** Largest gap to a constant-power plant 0.00017% at 1e-5 s, and it shrinks tenfold with the time constant. (Coded rule for "in proportion": the gap falls more than fivefold from 1e-4 to 1e-5 s.) With the real time constants the swing modes move by at most 0.34%.
- **What these two checks cannot show:** the reviewer found that check 2 also passes with a reversed plant current, and check 1 does not test the plants at all.
- **Added after the review: start residual below 1e-9 at every point: pass** (largest 4e-12). It catches such errors, because the plant current must fit the separately solved power flow.
- **Voltage control:** lowest damping ratio 0 to 0.31 points higher in the main case, 0.53 to 0.86 in the side case. This holds for the chosen voltages and gains only. The integral gain (4, 40 or 400) moves the lowest damping ratio by up to about 0.5 points.
- **Changed after the review:** in the side case the plants now hold the voltage with all generators on. Before, it was taken with buses 35 and 36 off, which made the plants pull the voltage down.
- **Current limit:** never reached at the 73 points. Tested once with a forced case (wanted voltage 1.2 p.u.): the current stops at 1.1.
- **Reviewed:** `06_Documenttaion/traceability/reviews/review_step2_points_2026-12-28.md` (accept with fixes; fixes made, not reviewed again).

## What must not be claimed
- **Realistic reactive or branch limits.** The data file's reactive limits are very wide, and it has no branch ratings.
- **A strong grid.** Short-circuit ratios are at least 5.2 (bus 6) and 6.5 (bus 16) for one plant alone, but 3.9 with both plants counted (side case 3.5), and 2.5 (side case 2.0) in a weighted ratio without loads. The missing phase-locked loop is a limitation.
- **Large disturbances.** With the PSS alone the exciter limits are reached from starts of about 0.01 Hz (reviewer). At 0.05 and 0.2 Hz with limits acting, the linear model's speeds are off by 17% and 22% of the peak (`nonlinear.txt`, one operating point).
- **The stated range of the solar model** is 25 to 100% of rated power; 13 of the 30 test points have a plant below 25%.
- **MATPOWER's grid.** Only the two loads were taken from it. Branch 25-26 (line charging 0.513 against 0.531) and transformer 31-6 (tap 1.0 against 1.07) differ and were left as in Paper 2's file.

## For step 3
In the side case there are seven control inputs. Select inputs and states by the names in `points.mat`, never by position.

## Rerun
```
python 04_Implementation/step2_points/run_step2.py
```

| File | Does |
|---|---|
| `grid.py` | Power flow and model with the two plants, for any output, load and set of machines |
| `run_step2.py` | Builds all points, runs checks 1 and 2 and the voltage-control side check, writes `results/` |
| `check_nonlinear.py` | Side check against the full nonlinear equations, one case per run |
| `matpower_branches.txt` | MATPOWER branch table: comparison of the data and flow ratings only |

**Results:** `results/design_points.csv`, `test_points.csv`, `side_points.csv` (one row per point); the same with `_voltage_control`; `printout.txt`; `step2_results.json`; `nonlinear.txt`; `points.mat` (A, B, state names of every main-case point, not in git).

**Column names that need explaining**
- `least_*`: mode with the smallest damping ratio between 0.1 and 3 Hz, PSS alone.
- `slowest_real`: largest real part, without the shift of all angles together.
- `gen_factor`: common factor on today's generator outputs. `gens_outside_q`: outside the reactive limits of the data file. `gens_outside_matpower_q` and the loading columns use MATPOWER's limits and ratings, for comparison only.
- `scr6`, `scr16`: short-circuit ratio at the plant buses, machines behind x'd, the other plant left out. `scr_both`: the other plant counted. `scr_weighted_no_load`: weighted ratio without loads.
