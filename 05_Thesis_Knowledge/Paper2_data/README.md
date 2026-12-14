# Data for Paper 2

Downloaded 2026-12-13 with the researcher's approval ("Yes, download both") from the authors' page, www.ece.umn.edu/users/mihailo/software/lqrsp/wac.html.

| File | Bytes | SHA-256 | Contents |
|---|---|---|---|
| `neData.mat` | 109,385 | `9150442329c2ca502ad2f1f0ffc1af202e87696368b00515c221631b14e783ae` | A (75 x 75, with PSS), B1 (disturbance), B2 (control), Q, R, mode shapes. Not in git; kept in the results backup |
| `neDataPST.m` | 12,358 | `aaf6741916786ab21de227027b38738a41ed7562a67f731446e0b05484df2a85` | Grid, machine, exciter and PSS data for the Power System Toolbox |

**Cite:** the web page and Dörfler, Jovanović, Chertkov, Bullo (2014), as the page asks. The software there is GPL 3.0; no separate terms for the data.

**Names differ:** this file's B2 is Paper 2's B1 (control). Generators 1-10 are buses 30-39, as in Paper 2.

## What was checked (scripts in this folder)
| Check | Result |
|---|---|
| Five modes of the 2014 paper, Table I | All match to the printed digits, with the right generator groups |
| PSS in the model | Gains 12, 12, 12, 10, 12, 12, 11.03, 9.51, 12 on per-unit speed; washout 3 s. Same as Paper 2, p. 3 |
| Number of states | 75, as Paper 2's "75 basic oscillation modes" (p. 6) |
| Paper 2, Fig. 2(b) | All ten bars match mode 1 within 0.006 |
| Paper 2, acknowledgement (p. 11) | Thanks Florian Dörfler for help with the Power System Toolbox |
| Without the PSS ("our A′") | Five unstable oscillations, 1.08-1.28 Hz. The 2014 paper also says unstable (p. 5). Paper 2 prints no values for this |
| Paper 2's generator ranking (p. 6) | **Not reproduced.** 39 ways of calculating it were tried here; none match |

**Conclusion:** very strong evidence that Paper 2 used this grid data. Not proof that it used this exact file: a model regenerated from `neDataPST.m` would look the same.

**Possible typing errors in the original data (suspected):** reactive load 8.4 at bus 7 and 3.23 at bus 16 look ten times too large. Keep them when reproducing Paper 2, and say so.

## Still missing to rebuild Paper 2's controller
Reward weights alpha and beta; kappa 1-3; hidden layer sizes; target update rate; time step; starting disturbances; limits on the gains; how the angle reference is handled. The printed reward (eq. 10a, p. 4) can reward less damping, so it needs an openly stated correction.
