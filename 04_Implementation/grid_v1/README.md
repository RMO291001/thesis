# Grid version 1

The model for all later steps (D-063, accepted with two changes in D-073): 39-bus grid, two solar plants of 1,239 MVA at buses 6 and 16, nine PSS. It adds seven parts to the step 4 grid. **Python leads; the Simulink model checks it.**
Plan, limits and pass marks: [pss_drl_plan.md](../../06_Documenttaion/pss_drl_plan.md), sections 1.7, 2A and 2B. Values and sources: [PARAMETERS.md](PARAMETERS.md). Results: `results_B007/checks.md`.

**Two changes on 30 December 2026 (brief B-007):** the plant protection reads a **true average over the last cycle** (before: a lag), and the main short circuit is at **bus 26**, 0.1 s, then line 26-27 off. Bus 16 with line 16-17 off stays as a separate **hard case**. The folder `results` holds the first version and is not written any more.

## The seven parts
| Name | What it does |
|---|---|
| `bus39` | No extra damping at bus 39 |
| `by_type` | Governors by type of plant; none at the five nuclear plants |
| `dead_band` | Governors do nothing within ±0.036 Hz |
| `hydro` | Hydro governor and water column at bus 30 |
| `loads` | Active power of the loads as constant current |
| `connection` | Plants behind their transformers and cables |
| `protection` | Plants trip by the voltage table of PRC-029-1, read as a true average over the last cycle (1/60 s) |

## Results and limits
**W2 to W7 pass on their written marks. W1 passes for the change of the default; with the final code 2 of its 64 judged cases miss the mark, as the plan foresaw** (below). Every value: [results_B007/checks.md](results_B007/checks.md); the 96 random points: [points.md](results_B007/points.md); dips: [dips.md](results_B007/dips.md); 60 s runs: [long_60s.txt](results_B007/long_60s.txt); figures: `results_B007/event_*.png`, `protection_*.png` and `late_dip.png`.

| Event, PSS alone (Python) | T09: all generators | S09: 35 and 36 off |
|---|---|---|
| 400 MW loss: lowest frequency | 59.648 Hz | 59.601 Hz (plants with voltage control: 59.576) |
| Loss of all of plant 6: lowest frequency | 59.083 Hz | 58.965 Hz |
| Dip at bus 16 to 0.5 p.u.: largest angle change | 11.7 degrees | 14.3 degrees; with voltage control plant 16 trips (46.3 degrees, 58.88 Hz) |
| **Short circuit at bus 26** (main): largest angle change | 17.4 degrees, no trip | 26.2 degrees, no trip |
| Hard case, bus 16: with the trip of plant 16 | 44.6 degrees, 59.02 Hz | 72.8 degrees, 58.94 Hz |
| Hard case, bus 16: protection switched off | 41.2 degrees, 60.00 Hz | 22.2 degrees, 60.00 Hz |

**What the checks show:** Python and Simulink agree in all events, also on which plant trips and when (within 1.3 ms; late trips after a shallow dip: within 1.3 s). ANDES agrees for the loss of plant 6, with a steam turbine at bus 30. **What they do not show:** that the grid is realistic.

### An error in the average of 29 December, found and corrected
The average used in the side runs of 29 December joined two time steps by a straight line, also where the voltage jumps. A jump then counted half a time step too early: wrong by 0.015 to 0.075 p.u. at steps of 1 to 5 ms for a jump of 0.5 p.u. The corrected average uses the voltage just before and just after an event and agrees with the calculation by hand (W2). **Consequence:** in 2 of 64 cases of W1 plant 16 now trips one time step (2 ms) later than before; until the trip nothing differs.

### Main short circuit at bus 26
- **No plant trips and no generator loses synchronism at any of the 96 random points.** Largest angle change 17 to 50 degrees. Highest average that a protection reads: 1.160 p.u. in Python (limit 1.2). In runs of 60 s (5 ms) also no trip, and no plant control stays stuck (`long_60s.txt`).
- **Simulink reads 0.01 to 0.02 p.u. more:** at S09 with voltage control 1.171 against 1.154 p.u. Its machines keep the stator flux, so the voltage comes back a few milliseconds later and rings for a short time.

### Open points for the researcher
- **Voltage dips can trip a plant,** often with voltage control and 35 and 36 off. Shares and cause: [dips.md](results_B007/dips.md) and plan, 3.5.
- **The slow voltage control of the plants can stay stuck after a shallow dip** (new, found by the reviewer). It is frozen above 1.1 p.u.; if the dip left its command too high, the converters stay above 1.1 and it never works again. This happens at one plant after 25% of the dips of the proposed range even without a trip, often at the plant away from the dip. With 35 and 36 off plant 16 can then trip 9 to 18 s after the dip, in both programs. Whether the limit of 1.1 is changed is a question for the researcher (plan, section 6, choice 8; test of three limits: `results_B007/freeze_limit.txt`).
- **The ordinary dip (0.5 p.u., 0.15 s) at S09 is close to the limit:** with constant reactive power 1.181 p.u. in Python and 1.198 in Simulink (no trip); with voltage control 1.209 and 1.201 (trip in both). A small change could turn either result.
- **The hard case at bus 16 depends on the form of the filter:** with the average plant 16 trips at all 96 points, with the old lag at none of the four cases tried (T09, S09, both modes).

### Other limits
- **Voltages in the first 30 ms after an event are not exact.** The highest averages of the two programs differ by up to 0.02 p.u. at bus 26 and 0.05 p.u. in the hard case. Peaks at single solver steps in Simulink (up to 1.87 p.u.) also depend on its numerical settings.
- **What some marks do not show:** V1 compares with our own older code, so a shared error stays hidden. V3 takes the lost power from the run itself. V6 (a) can hardly fail in Python, because the values are limited before they are read. The Simulink model gets its data from the Python model, so a wrong value would be wrong in both.
- **Plant 6 in the hard case is uncertain:** it trips at none of the 96 points in Python, but reads above 1.18 p.u. at 11, and Simulink reads up to 0.02 p.u. more.
- **No check outside our two programs:** hydro governor, plant protection, plant voltage control, dips and short circuits. The short circuit at bus 2 and the other places tried exist in Python only.
- **Loads:** no motors, no frequency dependence. If they already act as impedances below 0.7 instead of 0.3 p.u., the largest angle change after the short circuit at bus 26 grows by 18% (T09) and 13% (S09).
- **No load shedding,** so frequencies below 59.5 Hz are not realistic.
- **Hydro values** come from a rule; the temporary droop would be 0.42 instead of 0.35 on the plant's own rating (effect at most 0.005 Hz).

**What failed on the way:**
- **First way of running W1** (30 December, 03:46): all 16 cases with the final average missed the mark, 14 of them by gaps of less than 4e-6. Runs of one batch share the number of solution steps for the load voltages, so a trip at another moment in one run changes all of them a little. Judged is now each run alone; both ways are shown.
- **First way of timing a trip in Simulink** (W3): the average was rebuilt from voltages stored every 1 ms and was up to 0.01 p.u. wrong at jumps. Now every solver step is used.
- **First full run:** the part `dips` stopped with an error in my code.
- **Dips of the first full run lasted 3 s,** too short to see trips that come later. The reviewer found this; now 20 s.
- **Final full run not in one go** (30 December): the laptop froze from heat at 09:52, about 15:36 and 16:55 (processor data: `results_B007/laptop_heat_log.txt`). It was continued at 16:16 and 17:24. All parts were made with the same files. Two Simulink runs of V5 were made again (one file damaged, one missing). `places`, `points` and `dips` were run with `results_B007/run_second_part.py`, which saves every batch.
- The failures of the first version are in the README of commit `9b8d146`.

## Use in Python
```python
import gridv1 as N
g = N.Grid([(N.point('T09'), dict(kind='loss', plant=0, MW=400, t=1.0))])        # version 1, all parts on
r = g.run(20.0, dt=.002)                                                         # r['t'], 60 + r['f'], r['X'], r['V'], r['ext']
g = N.Grid([(N.point('S09', 'V'), None)], N.options(hydro=False))                # one part off, plants with voltage control
A, names = N.Grid([(N.point('T09'), None)], N.options(dead_band=False)).linear() # linear model
```
Many runs go into one `Grid` and are computed together.

## Run the Simulink model
1. Open `04_Implementation/model/thesis_wc.slx` in MATLAB R2024a.
2. Double-click a red button (point and event).
3. Press Run (20 to 60 s of grid time take one to a few minutes).
4. Double-click a scope in the green block "Measurements".
5. For any other case type, for example: `wc_case(bdroot, point="S09", mode="V", event="dip16", off="hydro")`.

### Logged signals
`r = wc_run(...)` returns them as `r.<name>`. Generators in the order of buses 30 to 39, plants 6 and 16, buses 1 to 39.

| Name | Meaning and unit |
|---|---|
| `frequency_Hz` | Average speed, weighted by inertia, Hz |
| `speed_Hz` | Speed of each generator minus 60, Hz |
| `angle_deg` | Rotor angle, **electrical degrees** |
| `Pm_pu`, `Pe_pu`, `valve_pu` | Mechanical and electrical power, valve; p.u. on 1,000 MVA |
| `Vt_pu`, `Efd_pu`, `PSS_pu` | Terminal voltage, exciter output, PSS signal, p.u. |
| `V_pu`, `V_angle_deg` | Bus voltages, p.u. and degrees |
| `plant_V_pu`, `plant_Vf_pu` | Voltage at the converters, and as measured by the controls, p.u. |
| `plant_P_MW`, `plant_Q_Mvar` | Power at the converters |
| `plant_I_pu`, `plant_Ip_pu`, `plant_Iq_pu` | Current, active and reactive part, p.u. on 1,239 MVA |
| `pll_deg`, `pll_Hz` | Angle and frequency deviation of the phase-locked loop |
| `plant_connected` | 1 = on, 0 = tripped; time in `r.trip_time`, s |
| `plant_Vprot_pu` | Voltage that the protection reads (average over the last cycle), p.u. |

## Repeat the checks
```
python 04_Implementation/grid_v1/run_checks.py
```
One part alone: add `W1` ... `W7` (`W7` = `V1` ... `V8`, also alone), `points`, `places`, `dips`, `side`, `timing`, `plots` or `report`. With `nosim` behind `W2`, `W3`, `W5`, `W6` or `V5` the saved Simulink runs are compared again. `V7` uses the saved ANDES runs of 29 December if its input is the same; `V7 andes` runs ANDES 2.0.0 again (path in `andes_check.py`).

## Files
| File | Use |
|---|---|
| `gridv1.py` | The model |
| `run_checks.py` | All checks |
| `export_data.py` | Writes all data for Simulink (`model/wc_data.json`) |
| `check_simulink.py`, `andes_data.py`, `andes_check.py` | Comparison with Simulink and with ANDES |
| `plots.py`, `report.py` | Figures and table |
| `paths.py` | Where the results go |
| `../model/wc_build.m`, `wc_update.m` | How `thesis_wc.slx` was made from the exploration model, and how it was changed for B-007 |
| `../model/wc_case.m`, `wc_run.m`, `wc_checks.m` | Set a case, run it, make all check runs |

For checks and comparison only: `trip=N.LAG` (protection reads the old lag), `trip=N.WATCH` (protection switched off, but its reading and the time of the trip are recorded), `pll=None` (plant current follows the angle at once), event `shunt` (makes a protection trip on purpose), `load_tol`.
