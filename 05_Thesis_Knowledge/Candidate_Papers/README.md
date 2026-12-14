# Candidate papers, downloaded 2026-12-13

All are free author or open-access copies. PDFs stay out of git. Pages are PDF pages.

## A. Possible alternatives to Paper 2
| File | What it is | Test systems | Renewables | Rebuild? |
|---|---|---|---|---|
| **A1** (2025, Scientific Reports, CC BY) | A DDPG agent acts as the PSS itself, in Simulink | Single machine, Kundur, 39-bus | No; named as future work (p. 14) | Easiest to set up, but see warnings |
| **A2** (2021, Energies, CC BY). Paper 2's reference [15] | TD3 damping of oscillations with delays | Kundur; 39-bus said to be tested, not shown (p. 7) | Two 100 MW solar plants (p. 8) | Reward weights not given |
| **A3** (2025, arXiv, CC BY) | RL against a model-based design, wide-area feedback | 9-bus and 39-bus | Wind and solar | Hard: machine, wind and solar parameters left to other papers |
| **A4** (2026, Scientific Reports, early version) | TD3 tunes a frequency and voltage controller | 14-bus | 46% wind and solar | Not a PSS; frequency control |
| **A5** (2025, arXiv) | Risk-aware RL for wide-area damping | 68-bus | Converters | Advanced mathematics |
| **A6** (2026, arXiv) | Neural control of converter-based grids | Single converter, Kundur | All converter-based | No numbers to compare with |

## B. Help for Paper 2
| File | What it fills |
|---|---|
| **B1** (2014, arXiv 1307.4342). Paper 2's reference [7] | Same PSS values as Paper 2, exciter values, and five oscillation modes with PSS (p. 5), which Paper 2 does not print |
| **B2** (2020, arXiv 2001.07829). Paper 2's reference [14] | Similar method; reward weights also not given |
| **B3** (2023, arXiv). First version of Paper 2 | No extra numbers found for the reward weights |

**Data for Paper 2, now in `05_Thesis_Knowledge/Paper2_data/`:** the authors of B1 publish `neData.mat` (109,385 bytes; the A, B1, B2 matrices with PSS) and `neDataPST.m` (12,358 bytes; grid data) at www.ece.umn.edu/users/mihailo/software/lqrsp/wac.html. Their script implies 75 states, the same number as Paper 2's "75 basic oscillation modes" (p. 6). Very strong evidence that Paper 2 used this grid data is in that folder's README. The software page gives GPL 3.0; no separate terms for the data.

Not obtained: a 2025 review of wide-area damping with renewables (doi 10.1049/enc2.70027) sits behind a bot check; open it yourself if wanted.

## A1 and Paper 2 side by side
Checked directly.

| | Paper 2 | A1 |
|---|---|---|
| Training settings | Mostly given (p. 7) | Not given: network size, learning rates, noise |
| Reward | Weights missing, and as printed (eq. 10a, p. 4) it can reward less damping | Exact formula (eq. 1, p. 3) |
| Grid data | Published by others, see above | Not given. Our model has the same generator numbering and the same three comparison stabilizers, but A1 does not say it used it |
| Training time | Not stated | 1 h 52 min on an i5 computer, on the single-machine system only (p. 4) |
| Something to check against | Five modes in B1 | Tables 3 and 4 for the single machine |
| Warnings | Effect in the full simulation is "not very obvious" in its own words (p. 8) | 39-bus comparison starts from different states (Figs. 16, 17, p. 15); a doubtful voltage value (-0.5) in Table 4 (p. 10) |
| Adding renewables | Needs a new linear model each time | Add them in Simulink and retrain |
