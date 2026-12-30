# Parameters of grid version 1

Only what is new against step 4. All other values are unchanged: [step 4 list](../step4_grid/PARAMETERS.md) and `neDataPST.m`. Decision: D-063.
**Confidence:** high = I read the value in the source itself; medium = read in part, second hand, or an average; **ASSUMPTION** = own choice, no source gives it for this grid.
Every value stands once in [gridv1.py](gridv1.py); Simulink gets it through `export_data.py`.

## 1. Bus 39 without extra damping (`bus39`)
| Parameter | Value | Source, page | Confidence |
|---|---|---|---|
| D of the machine at bus 39 | 0 (step 4: 50) | Sandia `datane_hiskens.m`: D = 0; the value 50 stands only in our data file, no published source found | High |
| Half of the plant responds to frequency | 0.5 | Same file, governor row of bus 39: `0.50*20`, comment "mix, 50 pct baseloaded" | High |

## 2. Governors by type of power plant (`by_type`)
| Parameter | Value | Source, page | Confidence |
|---|---|---|---|
| No governor | Buses 31, 32, 35, 37, 38 (nuclear) | Sandia file: "steam (nuclear), no gov"; MATPOWER `case39.m`, header: the same five are nuclear | High |
| Rating (MVA), governor buses 30, 33, 34, 36, 39 | 1,200, 950, 540, 800, 5,000 | Sandia file | High |
| Rating of the nuclear plants 31, 32, 35, 37, 38 | 560, 870, 690, 620, 880 | Sandia file; no governor acts there, so the values have no effect | High |
| Droop | 0.05 on the rating | Sandia file: 1/R = 20; NERC guideline v4.0, PDF p. 19: 5 % | High |
| Upper valve limit | 1.05 of the rating | From step 4 (the Sandia file has 1.0) | **ASSUMPTION** |
| Bus 36 as steam turbine | TGOV1 of step 4 | MATPOWER: "fossil"; the Sandia file has a gas turbine there | **ASSUMPTION**, sources differ |
| Steam turbine time constants 0.5, 2.5, 7.5 s | As in step 4 | Step 4 list | Medium |

## 3. Dead band of the governors (`dead_band`)
| Parameter | Value | Source, page | Confidence |
|---|---|---|---|
| Dead band | ±0.036 Hz | NERC guideline v4.0, PDF p. 18, Table 4.1 | High |
| Form | Without a step: the governor sees only the part beyond 0.036 Hz | Same, PDF p. 17 | High |

## 4. Hydro governor at bus 30 (`hydro`)
| Parameter | Value | Source, page | Confidence |
|---|---|---|---|
| Bus 30 is a hydro plant | - | MATPOWER `case39.m`, header; Sandia file, comment | High |
| Permanent droop | 0.05 | As above; Overbye, ECEN 667, lecture 13, PDF p. 22 | High |
| Water time Tw | 1.3 s | Same slide: average of the western US grid, not this plant | **ASSUMPTION** (value of an average plant) |
| Temporary droop | 0.35 | Rule on the slide: [2.3 - (Tw - 1) x 0.15] x Tw/TM, with TM = 2H = 8.4 s on 1,000 MVA. With TM on 1,200 MVA it would be 0.42; average on the slide 0.46 | **ASSUMPTION** (from a rule). The rule was used with 1,000 MVA, but the governor acts on 1,200 MVA; the consistent value would be 0.42. Kept as decided (D-063); effect of 0.42 and 0.46: side runs in `results_B007/checks.md` |
| Its time constant | 6.3 s | Rule: [5.0 - (Tw - 1) x 0.5] x Tw; average on the slide 6.15 s | **ASSUMPTION** (from a rule) |
| Gate servo | 0.5 s | Sandia file, row of bus 30 | Medium: the row says "slow hydro" but has the type code of a thermal plant |
| Turbine | Straight-line model (1 - Tw s)/(1 + Tw s/2) | Common simple form; no gate speed limit | **ASSUMPTION** |

## 5. Loads (`loads`)
| Parameter | Value | Source, page | Confidence |
|---|---|---|---|
| Active power | Constant current | NERC Load Model Composition, PDF p. 13, footnote 13 | High |
| Reactive power | Constant impedance | Same | High |
| Is this load model good enough? | - | The same footnote calls it an old rule of thumb that is **no longer enough for planning studies**, because motors are missing | A limit of our model |
| Below this voltage the load is an impedance | 0.3 p.u. | No source found; needed so that the equations keep a solution during a short circuit. Effect of 0.5 and 0.7: side runs in `results_B007/checks.md` | **ASSUMPTION** |

## 6. Plant connection (`connection`), per unit of the plant (1,239 MVA)
| Parameter | Value | Source, page | Confidence |
|---|---|---|---|
| Main transformer | j0.09 | Survey of one maker (PTI Transformers): 4 to 15 %, average 9 % | Medium |
| Collector cables | 0.011 + j0.027, B 0.069 | EPRI 3002027129, PDF p. 22 (printed 3-4): average, **stated on a 100 MVA base** | High for the reading |
| The same values on the plant's own rating | - | They grow with the size of the plant. Taken literally on 100 MVA they would be 12 times larger on the plant rating: side run in `results_B007/checks.md` | **ASSUMPTION** |
| Unit transformers | j0.06 | WECC solar power-flow guide (OSTI 1120314), p. 3: about 6 % on own rating | High |
| Where the protection measures | At the 345 kV bus | PRC-029-1, PDF p. 15 | High |
| Where the plant controls measure | At the converters, also the voltage control of mode V | EPRI printed p. 4-27 names the high-voltage side as the usual place for the plant's voltage control, so mode V differs from the usual practice | **ASSUMPTION** |
| After a loss of the whole plant or a trip | Its transformers and cables stay connected and give about 85 Mvar | - | **ASSUMPTION** |

## 7. Voltage protection of the plants (`protection`)
| Parameter | Value | Source, page | Confidence |
|---|---|---|---|
| Trip above 1.20 / 1.10 p.u. | at once / after 1.0 s | NERC PRC-029-1, PDF p. 14, Table 2 | High |
| Trip below 0.90 / 0.70 / 0.50 / 0.25 p.u. | after 6 / 3 / 1.2 / 0.32 s | Same | High |
| Row above 1.05 p.u. (after 1,800 s) | Left out | Same table; our runs are far shorter | Bus 16 starts at 1.055 p.u. at T09, so a real plant could not stay there for ever |
| Smoothing of the measured voltage | **True average over the last cycle (1/60 s)** since 30 December (D-073). The old first-order lag is kept as a switch, for comparison only | Same, PDF p. 15: filtering over at least one cycle; the form is not named | High for "at least one cycle"; exactly one cycle and the form are an **ASSUMPTION (D-075) that decides whether plant 16 trips** after a short circuit at bus 16. With the lag it stays on |
| The plant trips as soon as the table allows it, above 1.2 p.u. at once | - | The table says how long a plant must stay on, not when it trips | **ASSUMPTION** (D-075, careful side) |
| A clock starts again when the voltage is back | - | The rule adds up the time over 10 s | **ASSUMPTION** (simpler) |
| The whole plant trips at once | - | Real plants often trip in part | **ASSUMPTION** |
| When the slow voltage control of mode V is frozen (not new, from step 4) | Voltage at the converters below 0.9 or above 1.1 p.u. | Sandia SAND2013-8876, p. 25: lower limit 0 to 0.9, upper limit 1.1 to 1.3. For comparison, ANDES 2.0.0: `reecb1.py` has 0.8 and 1.2 as default values; the plant-level control in `repca1.py` is frozen at low voltage only | Inside the range of the source, but **open question since B-007:** the converters of S09 stand at 1.07 p.u. before an event, close to 1.1. After a shallow dip the control can stay frozen, and plant 16 can trip many seconds later |
| Converters have no fast protection of their own | - | Real settings: 1.2 to 1.3 p.u. almost without delay, after the events in Texas raised to 1.3 to 1.4 (NERC Odessa reports 2021, 2022). Python gives 1.2 p.u. at the converters of plant 16 after the short circuit at bus 26, and 1.5 to 1.6 p.u. after the one at bus 16 | **Weakest point of the model**; side runs in `results_B007/checks.md` |

## Events (D-063, D-073)
| Event | Values | Basis |
|---|---|---|
| Normal loss of solar power | 400 MW of one plant; whole plant only as extreme case | Researcher's decision |
| Short circuit (main) | Bus 26, 0.1 s, then line 26-27 off; b = 10,000 p.u. on 100 MVA (voltage near zero) | Researcher's decision (D-073); size of b: numerical |
| Short circuit, hard case | Bus 16, 0.1 s, then line 16-17 off; same b. Reported apart, with and without the trip | Researcher's decision (D-073) |
| Dip of step 4 | Bus 16, 0.5 p.u. in the first instant, 0.15 s; size found again for version 1 | As in step 4 |
| Return of solar power after a dip | 10 p.u./s; 1 p.u./s reported beside it | Researcher's decision; both have a source |

## Numerical values, no physics
| Where | Value |
|---|---|
| Python: exactness of the load voltages | 1e-6 p.u. (checks V1 and V8: 1e-11, 1e-12) |
| Simulink: closed switch, open switch, delay of the load current | 1e-6 p.u., 1e6 p.u., 2 ms |
| Simulink: unused subtransient winding | 0.1 % below x'd, 0.03 s |

## Sources
- Sandia, `datane_hiskens.m`: https://github.com/sandialabs/snl-pstess/blob/master/data/datane_hiskens.m
- MATPOWER, `case39.m`: https://github.com/MATPOWER/matpower/blob/master/data/case39.m
- NERC guideline on primary frequency control, v4.0: https://nerc.com/comm/RSTC_Reliability_Guidelines/Primary_Frequency_Control_Reliability_Guideline_v_4.0_Clean_V3%20-%20DR.pdf
- Overbye, ECEN 667 (2021), lecture 13: https://overbye.engr.tamu.edu/wp-content/uploads/sites/146/2021/10/ECEN667_2021_Lect13.pdf
- NERC PRC-029-1, final draft: https://nerc.com/pa/Stand/202002_Transmissionconnected_Resources_DL/2020-02_PRC-029-1_Final%20Draft.pdf
- NERC Load Model Composition (2017): https://www.nerc.com/comm/RSTC_Reliability_Guidelines/Reliability_Guideline_-_Load_Model_Composition_-_2017-02-28.pdf
- EPRI 3002027129 (2023): https://restservice.epri.com/publicdownload/000000003002027129/0/Product
- WECC solar power-flow guide, short paper: OSTI 1120314
- PTI Transformers (2025): https://powerquality.blog/2025/10/15/renewable-energy-collector-transformers/

## Left out on purpose (limits of the model)
Load shedding, motor loads, frequency-dependent loads, inner current loops of the converters, wind, batteries, tap changers, over-frequency and over-speed protection of the generators.
