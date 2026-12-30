# Step 1: the zero-renewable 39-bus model, rebuilt from `neDataPST.m`

Step 1 of `06_Documenttaion/renewable_plan.md` (go-ahead D-028). Own code, no toolbox.

## Result (2026-12-28)
- **Reactive loads as printed: PASS.** 5 of 5 published modes within 0.0001 of the printed values; 75 of 75 eigenvalues, worst gap 0.0007%.
- **Divided by ten: FAIL.** 0 of 5 modes; about 24 of 75 eigenvalues (the count depends slightly on ties in the pairing); worst gap 14%.
- **Kept, by the agreed rule:** loads as printed, `results/model_printed.mat`.
- **What this does not show:** that the grid data are realistic. With the loads as printed, bus 7 sits at 0.890 p.u. and bus 8 at 0.907. The voltages printed in the file belong to a different load case (about 83 Mvar at bus 7 and 32 Mvar at bus 16, and about 100 Mvar less shunt support at each of buses 4 and 5).
- **Also not shown:** other operating points, plants, large disturbances, exciter or PSS limits, leakage reactance (the eigenvalues do not depend on the last three).
- **Exciter limits:** the linear model leaves them in the Phase 1 start (`results/exciter_limits.txt`): output changes of 65 to 85 p.u. against limits of 5.64 and -4.53. At the exciter input the limits correspond to only 0.028 and -0.023 p.u.
- **Reviewed:** `06_Documenttaion/traceability/reviews/review_step1_rebuild_2026-12-28.md` (accept with fixes; fixes made).

Rerun the comparison from the project root:

```
python 04_Implementation/step1_rebuild/run_step1.py
```

| File | Does |
|---|---|
| `model39.py` | Reads `neDataPST.m`; power flow; nonlinear model; linear model A, B1, B2. **Never opens `neData.mat`** |
| `exciter_limits.py` | Side check of the exciter limits, run separately |
| `run_step1.py` | Builds every version and reading, compares them with `neData.mat`, saves models and tables in `results/` |

## Comparison rules, written before the first comparison (2026-12-28)
- **Pairing:** each of the 75 eigenvalues of the rebuilt A is paired with exactly one of `neData.mat`, so that the sum of all distances in the complex plane is smallest (assignment problem). No eigenvalue is used twice or left out.
- **Near zero:** a reference eigenvalue with size below 0.1 per second. It passes if the gap is at most 0.001 per second.
- **All others:** pass if gap / size of the reference eigenvalue is at most 1%.
- **Five published modes** (Dorfler et al. 2014, Table I, p. 5): same rules as `05_Thesis_Knowledge/Paper2_data/check_modes.py`: eigenvalue equal to the 4 printed decimals (gap at most 0.0001), damping ratio and frequency to the printed digits, and the published generator groups.
- **A version passes** only with all five modes and all 75 eigenvalues.
- **Reported only:** largest differences in A, B1, B2 after matching state order and scaling; PSS-alone response from the Phase 1 start; power-flow voltages against the printed ones.

## First reading of the data file, fixed before the first comparison
| Item | Reading | Source |
|---|---|---|
| Base | 100 MVA system, 1000 MVA machines, 60 Hz | `mac_con` column 3; 1000 MVA / 100 MVA convention of the Power System Toolbox (PST); 60 Hz New England system |
| Machines | Two-axis model, x'q on the q-axis; type 2 (bus 30) has no q-axis rotor winding; no subtransient states because T''do = T''qo = 0 | File header; Dorfler 2014, p. 5: "two-axis generator models" |
| Damping | Torque d_o x per-unit speed deviation | PST `mac_tra.m` |
| Exciter, type 7 | IEEE AC4A: columns 6 and 7 are gain 200 and time constant 0.015 s; the zero columns mean no lead-lag and no voltage filter, so one state | IEEE 421.5 typical AC4A values are 200, 0.015, 10, -10, 5.64, -4.53, the numbers in the row; Dorfler 2014, p. 5: first-order exciter, Ka = 200, Ta = 0.015 s |
| PSS | Per-unit speed deviation, gain x washout x two lead-lags, added at the exciter input | File; Dorfler 2014, eq. 10 |
| Loads | Constant impedance at the solved voltages | PST `red_ybus.m` with empty `load_con` |
| Bus 29 | Voltage-controlled bus, as its type 2 says; its reactive supply then becomes a constant admittance | File; PST `red_ybus.m` |
| Transformer tap | On the first bus of the line row | PST convention; tested against the printed voltages |
| Control input | Added at the exciter input, generators 1 to 9; B1 = B2 | Dorfler 2014, p. 5 |
| Saturation | None (no saturation columns in the file) | File |

**Sources of the conventions**
- PST v3, read online on 2026-12-28 in a public copy, not downloaded or run: [mac_tra.m](https://raw.githubusercontent.com/cuihantao/pst/master/PSTv3/mac_tra.m), [red_ybus.m](https://raw.githubusercontent.com/cuihantao/pst/master/PSTv3/red_ybus.m), [pss.m](https://raw.githubusercontent.com/cuihantao/pst/master/PSTv3/pss.m), [smpexc.m](https://raw.githubusercontent.com/cuihantao/pst/master/PSTv3/smpexc.m). Difference: PST's stator equation uses x'd on both axes; ours uses x'q on the q-axis, the usual two-axis model.
- AC4A typical values: [CIM class ExcIEEEAC4A](https://cim-cgmes.github.io/Classes/ExcIEEEAC4A), which cites IEEE 421.5-2005 (seen in a search summary; the standard itself was not read).
- Dorfler et al. 2014, p. 5: read in the project's copy.
- UNVERIFIED: 60 Hz is assumed, not stated in the data file; the tap convention was tested only against the printed voltages.

**What was known of `neData.mat` beforehand.** Before these rules were committed (ead5a0b), its entries had been looked at: the state order, one exciter state with 0.015 s, the place of the gain, the PSS path and the field scaling. The exciter reading itself also follows from the data row and the 2014 paper. No rebuilt model was compared with `neData.mat` before that commit.

Any other reading tried later is listed in `results/readings.md`, with its reason and result, including those that fail.

## State order and scaling for the matrix comparison (reported only)
Order per generator: angle, speed, field winding, q-axis winding (not for bus 30), PSS 1 to 3 (not for bus 39), exciter (not for bus 39).
Scaling does not change eigenvalues. For comparing entries, the rebuilt states are rescaled with formulas from machine theory, using data-file values only:
- field flux = Eq' x (xd - xl)/(xd - x'd); q-axis flux = -Ed' x (xq - xl)/(xq - x'q); exciter state = Efd / gain.
- **How this was chosen:** the field and exciter scaling were recognised by looking at `neData.mat` before the rebuild (its exciter-to-field entries equal 200 (xd - xl)/((xd - x'd) T'do)). The scaling is used only in this comparison, never in the pass criteria.

**B1 and B2:** after this rescaling their gap is 0 for any exciter gain, so it proves little. The test that counts is the response from the control input to speeds and angle differences, which does not depend on scaling: worst relative gap 5.4e-6 between 0.5 and 60 rad/s, against 0.18 for the failing load version.
**Using the saved files:** `A` belongs with `B1`, `B2`; `A_flux` belongs with `B2_flux`. Do not mix them.
