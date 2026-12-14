# Which paper to build on

Read 2026-12-13 from the PDFs in `01_ Papers` by text search and selected passages, not in full. Page numbers are PDF pages.

| Paper | What the AI does | Test system | Tools named | Enough detail to rebuild it? |
|---|---|---|---|---|
| **2** (2024, CSEE JPES) | DRL adds a wide-area signal on top of the normal PSS | 39-bus, 10 generators | Power System Toolbox, TensorFlow (p. 7) | PSS gains printed (p. 3) and main training settings (p. 7). Not found: reward weights, code or data |
| **3** (2021, conference) | DDPG adjusts PSS and AVR gains | Kundur two-area, 4 generators (p. 5) | None found | Smallest system. Four agent settings in Table I (p. 5). Reward not found by text search |
| **10** (2026, IEEE TPWRS) | Several DRL agents (TD3) with LSTM delay handling | Two-area, 39-bus and 73-bus (p. 6) | MATLAB 2024a (p. 6) | Settings in Tables II and III (p. 7), but the method is much larger: several agents, delays, packet loss |
| 1 (2021) | DRL tunes a multi-band PSS | 68-bus (p. 1) | None found | 4 pages, little detail |
| 5 (2020) | DRL tunes a new PSS type | 53-bus hydropower grid (p. 6) | None found | Aimed at ultra-low-frequency oscillations in hydropower systems |
| 8 (2024, conference) | DRL wide-area control under random delays | Not identified | None found | 6 pages |
| 9 (2021) | Coordinates many dampers with DNN and DRL | 127-bus or 140-bus western US system with 2 wind farms (pp. 1, 7) | PSLF (p. 7) | Too large; commercial software |

None of the seven makes renewable energy its main subject, as far as this search shows. Paper 2 names it as a motivation (p. 2).

**Suggestion:** keep Paper 2. It uses a standard system, prints its conventional PSS completely, and leaves room for renewables. Its gaps must be handled openly, so the aim should be the same method and behaviour, not identical numbers.

## Can Paper 10 be rebuilt? Closer reading, 2026-12-13

Pages 2-13 were read. Page numbers are PDF pages.

| Needed | Given? | Where |
|---|---|---|
| Software | MATLAB 2024a. Simulink is not named | p. 6 |
| Learning rates, batch size, episodes, steps | Yes | Table III, p. 7 |
| Delay and packet loss | Up to 300 ms, 5% loss | Table II, p. 7 |
| LSTM delay predictor layers | Yes | p. 7 |
| What the agent sees | Speed difference to a paired generator, angle, and 10 past samples | eq. 7, p. 5; p. 9 |
| Agent network size | Unclear: "32 layers of fully connected CNN" | Table III, p. 7 |
| Reward | Unclear: said to be largest when the power change is zero, but the formula is smallest there | eq. 5, p. 4 |
| Limits of the control signal | No values | eq. 5c, p. 4 |
| Which 39-bus generators are controlled and paired | Only one pair named, G32 and G36. Results are shown for generators 7 and 10 | pp. 9, 11 |
| Which 39-bus line has the fault | Not given | pp. 7, 9 |
| Local PSS and "traditional WADC" settings used for comparison | Not found | - |
| Switching quantity (zeta) | Called an oscillation rate, a chattering rate and damping in different places | pp. 3, 5, 6 |
| Time step of the agent | Unclear: 39-bus samples every 0.0000868 s with 128 steps per episode is about 0.01 s, but results run 20 s | pp. 6, 7, 9 |
| Noise level, replay buffer size, discount factor for the minimax agent | Not found | - |
| Code or data | None found | - |

**Training time reported for the 39-bus system** (Table V, p. 10): 5 days 5 hours for the minimax TD3 agent, 15 days for normal TD3, up to 20 days 12 hours for normal DDPG. With the LSTM part, 19 hours (Table IV, p. 7).

**Link to our model:** Paper 10's reference [26], cited for its 73-bus system, is the publication that the readme of our 39-bus File Exchange model names as its own source. For the 39-bus system it cites a different paper, [25]. So using the same 39-bus model is possible but not stated.

**Conclusion:** not enough to rebuild faithfully. Paper 2 also has gaps, but trains on a linear model instead of the full simulation, which is much faster.

**Update 2026-12-13:** the researcher chose Paper 2 (D-002). New candidates and help for Paper 2: `Candidate_Papers/README.md`.
