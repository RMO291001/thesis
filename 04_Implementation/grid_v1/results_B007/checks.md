# Grid version 1: all measured values

Written by `report.py` from the saved results; marks and ways of measuring: `06_Documenttaion/pss_drl_plan.md`, sections 2A and 2B. "Python / Simulink" values stand in this order.

| Check | Judged cases that pass | Result |
|---|---|---|
| W1 Nothing else changed | 62 of 64 | **FAIL** |
| W2 The average itself | 17 of 17 | pass |
| W3 Trips on purpose | 10 of 10 | pass |
| W4 Time step | 24 of 24 | pass |
| W5 Short circuit at bus 26, Simulink against Python | 5 of 5 | pass |
| W6 Hard case bus 16, Simulink against Python | 5 of 5 | pass |
| W7, V1 Same model | 14 of 14 | pass |
| W7, V2 At rest | 10 of 10 | pass |
| W7, V3 Settled frequency | 4 of 4 | pass |
| W7, V4 Time step | 16 of 16 | pass |
| W7, V5 Simulink against Python | 19 of 19 | pass |
| W7, V6 Limits and protection | 3 of 3 | pass |
| W7, V7 Outside check, ANDES 2.0.0 | 2 of 2 | pass |
| W7, V8 Linear model | 4 of 4 | pass |
| 96 random points (reported) | - | reported only |
| Other places for a short circuit (reported) | - | reported only |
| Dips on 96 points (reported) | - | reported only |
| Side runs (reported) | - | reported only |
| Computing time (reported) | - | reported only |

## W1: Nothing else changed

| Case | Measured | Mark | Result |
|---|---|---|---|
| only the default changed, (a) lag, T09 Q loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, T09 Q loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, T09 Q dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, T09 Q short16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, S09 Q loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, S09 Q loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, S09 Q dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, S09 Q short16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, T09 V loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, T09 V loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, T09 V dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, T09 V short16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, S09 V loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, S09 V loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, S09 V dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (a) lag, S09 V short16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (b) true average, T09 Q loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (b) true average, T09 Q loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (b) true average, T09 Q dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (b) true average, T09 Q short16 | largest gap 0.0e+00 (angle bus 30); trips before - / 1.1160 s, after - / 1.1160 s; until the first trip 0.0e+00 | 1e-9 | pass |
| only the default changed, (b) true average, S09 Q loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (b) true average, S09 Q loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (b) true average, S09 Q dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (b) true average, S09 Q short16 | largest gap 0.0e+00 (angle bus 30); trips before - / 1.1140 s, after - / 1.1140 s; until the first trip 0.0e+00 | 1e-9 | pass |
| only the default changed, (b) true average, T09 V loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (b) true average, T09 V loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (b) true average, T09 V dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (b) true average, T09 V short16 | largest gap 0.0e+00 (angle bus 30); trips before - / 1.1160 s, after - / 1.1160 s; until the first trip 0.0e+00 | 1e-9 | pass |
| only the default changed, (b) true average, S09 V loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (b) true average, S09 V loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| only the default changed, (b) true average, S09 V dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / 1.1660 s, after - / 1.1660 s; until the first trip 0.0e+00 | 1e-9 | pass |
| only the default changed, (b) true average, S09 V short16 | largest gap 0.0e+00 (angle bus 30); trips before - / 1.1140 s, after - / 1.1140 s; until the first trip 0.0e+00 | 1e-9 | pass |
| final code, (a) lag, T09 Q loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, T09 Q loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, T09 Q dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, T09 Q short16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, S09 Q loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, S09 Q loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, S09 Q dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, S09 Q short16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, T09 V loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, T09 V loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, T09 V dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, T09 V short16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, S09 V loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, S09 V loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, S09 V dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (a) lag, S09 V short16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (b) true average, all eight runs in one batch, T09 Q loss400 | largest gap 2.8e-08 (Efd bus 33); trips before - / -, after - / - | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, T09 Q loss6 | largest gap 2.0e-07 (Efd bus 34); trips before - / -, after - / - | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, T09 Q dip16 | largest gap 7.7e-08 (Efd bus 33); trips before - / -, after - / - | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, T09 Q short16 | largest gap 3.2e-06 (Efd bus 33); trips before - / 1.1160 s, after - / 1.1160 s; until the first trip 0.0e+00 | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, S09 Q loss400 | largest gap 1.1e-07 (Efd bus 34); trips before - / -, after - / - | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, S09 Q loss6 | largest gap 8.4e-07 (Efd bus 34); trips before - / -, after - / - | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, S09 Q dip16 | largest gap 6.5e-08 (Efd bus 33); trips before - / -, after - / - | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, S09 Q short16 | largest gap 2.1e-01 (Efd bus 33); trips before - / 1.1140 s, after - / 1.1160 s; until the first trip 0.0e+00 | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, T09 V loss400 | largest gap 8.9e-08 (Efd bus 33); trips before - / -, after - / - | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, T09 V loss6 | largest gap 3.3e-07 (Efd bus 33); trips before - / -, after - / - | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, T09 V dip16 | largest gap 7.4e-07 (Efd bus 33); trips before - / -, after - / - | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, T09 V short16 | largest gap 5.9e-07 (Efd bus 33); trips before - / 1.1160 s, after - / 1.1160 s; until the first trip 0.0e+00 | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, S09 V loss400 | largest gap 1.4e-07 (Efd bus 33); trips before - / -, after - / - | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, S09 V loss6 | largest gap 5.4e-07 (Efd bus 33); trips before - / -, after - / - | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, S09 V dip16 | largest gap 8.5e-01 (pll_int plant 16); trips before - / 1.1660 s, after - / 1.1680 s; until the first trip 0.0e+00 | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, all eight runs in one batch, S09 V short16 | largest gap 1.3e-06 (Efd bus 34); trips before - / 1.1140 s, after - / 1.1140 s; until the first trip 0.0e+00 | reported (first way of running, misses 1e-9) | reported |
| final code, (b) true average, each run alone, T09 Q loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (b) true average, each run alone, T09 Q loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (b) true average, each run alone, T09 Q dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (b) true average, each run alone, T09 Q short16 | largest gap 0.0e+00 (angle bus 30); trips before - / 1.1160 s, after - / 1.1160 s; until the first trip 0.0e+00 | 1e-9 | pass |
| final code, (b) true average, each run alone, S09 Q loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (b) true average, each run alone, S09 Q loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (b) true average, each run alone, S09 Q dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (b) true average, each run alone, S09 Q short16 | largest gap 2.1e-01 (Efd bus 33); trips before - / 1.1140 s, after - / 1.1160 s; until the first trip 0.0e+00 | 1e-9 | **FAIL** |
| final code, (b) true average, each run alone, T09 V loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (b) true average, each run alone, T09 V loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (b) true average, each run alone, T09 V dip16 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (b) true average, each run alone, T09 V short16 | largest gap 0.0e+00 (angle bus 30); trips before - / 1.1160 s, after - / 1.1160 s; until the first trip 0.0e+00 | 1e-9 | pass |
| final code, (b) true average, each run alone, S09 V loss400 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (b) true average, each run alone, S09 V loss6 | largest gap 0.0e+00 (angle bus 30); trips before - / -, after - / - | 1e-9 | pass |
| final code, (b) true average, each run alone, S09 V dip16 | largest gap 8.5e-01 (pll_int plant 16); trips before - / 1.1660 s, after - / 1.1680 s; until the first trip 0.0e+00 | 1e-9 | **FAIL** |
| final code, (b) true average, each run alone, S09 V short16 | largest gap 0.0e+00 (angle bus 30); trips before - / 1.1140 s, after - / 1.1140 s; until the first trip 0.0e+00 | 1e-9 | pass |

## W2: The average itself

| Case | Measured | Mark | Result |
|---|---|---|---|
| (a) voltage step 1.0 to 0.5 p.u., step 1 ms | largest gap to the calculation by hand 1.1e-16 p.u.; with the average of 29 December (straight lines through the jump) 0.0150 | 0.001 p.u. | pass |
| (a) pulse of 10 ms, 1.0 to 1.5 p.u., step 1 ms | largest gap to the calculation by hand 2.2e-16 p.u.; with the average of 29 December (straight lines through the jump) 0.0150 | 0.001 p.u. | pass |
| (a) voltage step 1.0 to 0.5 p.u., step 2 ms | largest gap to the calculation by hand 2.2e-16 p.u.; with the average of 29 December (straight lines through the jump) 0.0300 | 0.001 p.u. | pass |
| (a) pulse of 10 ms, 1.0 to 1.5 p.u., step 2 ms | largest gap to the calculation by hand 2.2e-16 p.u.; with the average of 29 December (straight lines through the jump) 0.0300 | 0.001 p.u. | pass |
| (a) voltage step 1.0 to 0.5 p.u., step 2.5 ms | largest gap to the calculation by hand 1.1e-16 p.u.; with the average of 29 December (straight lines through the jump) 0.0375 | 0.001 p.u. | pass |
| (a) pulse of 10 ms, 1.0 to 1.5 p.u., step 2.5 ms | largest gap to the calculation by hand 4.4e-16 p.u.; with the average of 29 December (straight lines through the jump) 0.0375 | 0.001 p.u. | pass |
| (a) voltage step 1.0 to 0.5 p.u., step 5 ms | largest gap to the calculation by hand 1.1e-16 p.u.; with the average of 29 December (straight lines through the jump) 0.0750 | 0.001 p.u. | pass |
| (a) pulse of 10 ms, 1.0 to 1.5 p.u., step 5 ms | largest gap to the calculation by hand 2.2e-16 p.u.; with the average of 29 December (straight lines through the jump) 0.0750 | 0.001 p.u. | pass |
| (a) in the model, T09, short circuit at bus 26, protection off | highest average at steps of 0.5, 1, 2, 2.5 and 5 ms: plant 6 1.073, 1.073, 1.073, 1.072, 1.071; plant 16 1.108, 1.108, 1.107, 1.107, 1.105 p.u. | reported | reported |
| (a) in the model, S09, short circuit at bus 26, protection off | highest average at steps of 0.5, 1, 2, 2.5 and 5 ms: plant 6 1.088, 1.088, 1.087, 1.087, 1.085; plant 16 1.126, 1.126, 1.125, 1.125, 1.120 p.u. | reported | reported |
| (a) in the model, T09, short circuit at bus 16, protection off | highest average at steps of 0.5, 1, 2, 2.5 and 5 ms: plant 6 1.176, 1.176, 1.175, 1.175, 1.171; plant 16 1.315, 1.315, 1.314, 1.314, 1.309 p.u. | reported | reported |
| (a) in the model, S09, short circuit at bus 16, protection off | highest average at steps of 0.5, 1, 2, 2.5 and 5 ms: plant 6 1.197, 1.197, 1.196, 1.196, 1.190; plant 16 1.400, 1.400, 1.399, 1.399, 1.387 p.u. | reported | reported |
| (b) T09_Q_short circuit at bus 26, plant 6 | protection reads at most 1.0846, average from the bus voltage 1.0846 p.u. (+0.0000) at 1.1201 s; largest gap at any time 0.0000; bus voltage at most 1.128; 2168 solver steps. Python reads at most 1.0726; trips - / -, Simulink - / - | 0.01 p.u. | pass |
| (b) T09_Q_short circuit at bus 26, plant 16 | protection reads at most 1.1211, average from the bus voltage 1.1211 p.u. (+0.0000) at 1.1198 s; largest gap at any time 0.0000; bus voltage at most 1.186; 2168 solver steps. Python reads at most 1.1078; trips - / -, Simulink - / - | 0.01 p.u. | pass |
| (b) S09_Q_short circuit at bus 26, plant 6 | protection reads at most 1.1028, average from the bus voltage 1.1028 p.u. (+0.0000) at 1.1207 s; largest gap at any time 0.0000; bus voltage at most 1.132; 2101 solver steps. Python reads at most 1.0879; trips - / -, Simulink - / - | 0.01 p.u. | pass |
| (b) S09_Q_short circuit at bus 26, plant 16 | protection reads at most 1.1432, average from the bus voltage 1.1432 p.u. (+0.0000) at 1.1207 s; largest gap at any time 0.0000; bus voltage at most 1.180; 2101 solver steps. Python reads at most 1.1265; trips - / -, Simulink - / - | 0.01 p.u. | pass |
| (b) T09_Q_short circuit at bus 16, plant 6 | protection reads at most 1.1761, average from the bus voltage 1.1761 p.u. (+0.0000) at 1.1201 s; largest gap at any time 0.0000; bus voltage at most 1.543; 2608 solver steps. Python reads at most 1.1691; trips - / 1.1155 s, Simulink - / 1.1157 s | 0.01 p.u. | pass |
| (b) T09_Q_short circuit at bus 16, plant 16 | protection reads at most 1.2768, average from the bus voltage 1.2768 p.u. (+0.0000) at 1.1199 s; largest gap at any time 0.0000; bus voltage at most 1.874; 2608 solver steps. Python reads at most 1.2933; trips - / 1.1155 s, Simulink - / 1.1157 s | 0.01 p.u. | pass |
| (b) S09_Q_short circuit at bus 16, plant 6 | protection reads at most 1.1812, average from the bus voltage 1.1812 p.u. (+0.0000) at 1.1205 s; largest gap at any time 0.0000; bus voltage at most 1.274; 2339 solver steps. Python reads at most 1.1761; trips - / 1.1145 s, Simulink - / 1.1152 s | 0.01 p.u. | pass |
| (b) S09_Q_short circuit at bus 16, plant 16 | protection reads at most 1.3058, average from the bus voltage 1.3058 p.u. (+0.0000) at 1.1201 s; largest gap at any time 0.0000; bus voltage at most 1.524; 2339 solver steps. Python reads at most 1.3396; trips - / 1.1145 s, Simulink - / 1.1152 s | 0.01 p.u. | pass |
| Simulink runs from the model and data files as they are now | model MD5 03b107b6; other files: none | none | pass |

## W3: Trips on purpose

| Case | Measured | Mark | Result |
|---|---|---|---|
| plant 16, below 0.9 for 6 s, Python | average passes 0.9 p.u. at 1.0071 s (7.1 ms after the event), stays between 0.713 and 0.881; trip at 7.0070 s, -0.0001 s against the table | within 0.02 s | pass |
| plant 16, below 0.9 for 6 s, Simulink | average passes 0.9 p.u. at 1.0082 s (8.2 ms after the event), stays between 0.706 and 0.897; trip at 7.0083 s, +0.0000 s against the table | within 0.02 s | pass |
| plant 16, below 0.9 for 6 s, both programs | trips +0.0013 s apart; plant 6: None / None | within 0.02 s | pass |
| plant 16, above 1.1 for 1 s, Python | average passes 1.1 p.u. at 1.0056 s (5.6 ms after the event), stays between 1.103 and 1.177; trip at 2.0060 s, +0.0004 s against the table | within 0.02 s | pass |
| plant 16, above 1.1 for 1 s, Simulink | average passes 1.1 p.u. at 1.0072 s (7.2 ms after the event), stays between 1.101 and 1.180; trip at 2.0072 s, +0.0000 s against the table | within 0.02 s | pass |
| plant 16, above 1.1 for 1 s, both programs | trips +0.0012 s apart; plant 6: None / None | within 0.02 s | pass |
| plant 16, above 1.2 at once, Python | average passes 1.2 p.u. at 1.0114 s (11.4 ms after the event); trip at 1.0120 s, +0.0006 s against the table | within 0.02 s | pass |
| plant 16, above 1.2 at once, Simulink | average passes 1.2 p.u. at 1.0129 s (12.9 ms after the event); trip at 1.0130 s, +0.0001 s against the table | within 0.02 s | pass |
| plant 16, above 1.2 at once, both programs | trips +0.0010 s apart; plant 6: None / None | within 0.02 s | pass |
| Simulink runs from the model and data files as they are now | model MD5 03b107b6; other files: none | none | pass |
| plant 6, reactance of 100 p.u., Python | trip at 2.214 s; calculated apart from the voltage: 2.2127 s (below 0.5 p.u. for 1.2 s) | reported | reported |
| plant 6, reactance of 250 p.u., Python | trip at 1.335 s; calculated apart from the voltage: 1.3348 s (below 0.25 p.u. for 0.32 s) | reported | reported |
| plant 6, reactance of 1000 p.u., Python | trip at 1.333 s; calculated apart from the voltage: 1.3329 s (below 0.25 p.u. for 0.32 s) | reported | reported |
| plant 6, reactance of 5000 p.u., Python | trip at 1.332 s; calculated apart from the voltage: 1.3323 s (below 0.25 p.u. for 0.32 s) | reported | reported |
| plant 6, capacitor of 12 p.u., Python | trip at 1.009 s; calculated apart from the voltage: 1.0081 s (above 1.2 p.u. for 0 s) | reported | reported |
| plant 6, capacitor of 20 p.u., Python | trip at 1.005 s; calculated apart from the voltage: 1.0036 s (above 1.2 p.u. for 0 s) | reported | reported |
| plant 16, reactance of 100 p.u., Python | trip at 4.010 s; calculated apart from the voltage: 4.0087 s (below 0.7 p.u. for 3 s) | reported | reported |
| plant 16, reactance of 250 p.u., Python | trip at 1.842 s; calculated apart from the voltage: 1.8428 s (below 0.25 p.u. for 0.32 s) | reported | reported |
| plant 16, reactance of 1000 p.u., Python | trip at 1.333 s; calculated apart from the voltage: 1.3331 s (below 0.25 p.u. for 0.32 s) | reported | reported |
| plant 16, reactance of 5000 p.u., Python | trip at 1.332 s; calculated apart from the voltage: 1.3324 s (below 0.25 p.u. for 0.32 s) | reported | reported |
| plant 16, capacitor of 12 p.u., Python | trip at 1.010 s; calculated apart from the voltage: 1.0091 s (above 1.2 p.u. for 0 s) | reported | reported |
| plant 16, capacitor of 20 p.u., Python | trip at 1.005 s; calculated apart from the voltage: 1.0043 s (above 1.2 p.u. for 0 s) | reported | reported |

## W4: Time step

| Case | Measured | Mark | Result |
|---|---|---|---|
| 2 ms against 1 ms, T09 Q short26 | lowest 60.00000 (+0.000000) Hz, largest angle change 17.414 deg (+0.1269 %); trips - / - against - / -; highest average plant 6 1.0725/1.0726, plant 16 1.1073/1.1078; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2 ms against 1 ms, T09 V short26 | lowest 60.00000 (+0.000000) Hz, largest angle change 17.166 deg (+0.1515 %); trips - / - against - / -; highest average plant 6 1.0880/1.0883, plant 16 1.1062/1.1068; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2 ms against 1 ms, S09 Q short26 | lowest 60.00000 (+0.000000) Hz, largest angle change 26.220 deg (+0.0932 %); trips - / - against - / -; highest average plant 6 1.0872/1.0879, plant 16 1.1249/1.1264; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2 ms against 1 ms, S09 V short26 | lowest 60.00000 (+0.000000) Hz, largest angle change 25.955 deg (+0.0379 %); trips - / - against - / -; highest average plant 6 1.1080/1.1083, plant 16 1.1539/1.1548; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2 ms against 1 ms, T09 Q dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 11.743 deg (+0.1388 %); trips - / - against - / -; highest average plant 6 1.1152/1.1160, plant 16 1.1781/1.1799; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2 ms against 1 ms, T09 V dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 11.380 deg (+0.0931 %); trips - / - against - / -; highest average plant 6 1.1281/1.1284, plant 16 1.1742/1.1755; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2 ms against 1 ms, S09 Q dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 14.320 deg (+0.1163 %); trips - / - against - / -; highest average plant 6 1.1161/1.1169, plant 16 1.1805/1.1826; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2 ms against 1 ms, S09 V dip16 | lowest 58.88278 (+0.000013) Hz, largest angle change 46.258 deg (+0.1024 %); trips - / 1.1680 s against - / 1.1670 s; highest average plant 6 1.1410/1.1447, plant 16 1.2091/1.2132; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2.5 ms against 2 ms, T09 Q short26 | lowest 60.00000 (+0.000000) Hz, largest angle change 17.427 deg (+0.0736 %); trips - / - against - / -; highest average plant 6 1.0725/1.0725, plant 16 1.1074/1.1073; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2.5 ms against 2 ms, T09 V short26 | lowest 60.00000 (+0.000000) Hz, largest angle change 17.172 deg (+0.0364 %); trips - / - against - / -; highest average plant 6 1.0874/1.0880, plant 16 1.1060/1.1062; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2.5 ms against 2 ms, S09 Q short26 | lowest 60.00000 (+0.000000) Hz, largest angle change 26.225 deg (+0.0196 %); trips - / - against - / -; highest average plant 6 1.0875/1.0872, plant 16 1.1254/1.1249; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2.5 ms against 2 ms, S09 V short26 | lowest 60.00000 (+0.000000) Hz, largest angle change 25.970 deg (+0.0584 %); trips - / - against - / -; highest average plant 6 1.1084/1.1080, plant 16 1.1544/1.1539; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2.5 ms against 2 ms, T09 Q dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 11.746 deg (+0.0303 %); trips - / - against - / -; highest average plant 6 1.1155/1.1152, plant 16 1.1788/1.1781; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2.5 ms against 2 ms, T09 V dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 11.363 deg (-0.1498 %); trips - / - against - / -; highest average plant 6 1.1286/1.1281, plant 16 1.1754/1.1742; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2.5 ms against 2 ms, S09 Q dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 14.327 deg (+0.0472 %); trips - / - against - / -; highest average plant 6 1.1164/1.1161, plant 16 1.1814/1.1805; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 2.5 ms against 2 ms, S09 V dip16 | lowest 58.88277 (-0.000004) Hz, largest angle change 46.243 deg (-0.0341 %); trips - / 1.1675 s against - / 1.1680 s; highest average plant 6 1.1418/1.1410, plant 16 1.2108/1.2091; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 5 ms against 2 ms, T09 Q short26 | lowest 60.00000 (+0.000000) Hz, largest angle change 17.477 deg (+0.3605 %); trips - / - against - / -; highest average plant 6 1.0712/1.0725, plant 16 1.1051/1.1073; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 5 ms against 2 ms, T09 V short26 | lowest 60.00000 (+0.000000) Hz, largest angle change 17.242 deg (+0.4447 %); trips - / - against - / -; highest average plant 6 1.0862/1.0880, plant 16 1.1042/1.1062; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 5 ms against 2 ms, S09 Q short26 | lowest 60.00000 (+0.000000) Hz, largest angle change 26.291 deg (+0.2714 %); trips - / - against - / -; highest average plant 6 1.0845/1.0872, plant 16 1.1198/1.1249; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 5 ms against 2 ms, S09 V short26 | lowest 60.00000 (+0.000000) Hz, largest angle change 26.040 deg (+0.3277 %); trips - / - against - / -; highest average plant 6 1.1043/1.1080, plant 16 1.1479/1.1539; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 5 ms against 2 ms, T09 Q dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 11.784 deg (+0.3498 %); trips - / - against - / -; highest average plant 6 1.1125/1.1152, plant 16 1.1732/1.1781; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 5 ms against 2 ms, T09 V dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 11.440 deg (+0.5252 %); trips - / - against - / -; highest average plant 6 1.1264/1.1281, plant 16 1.1693/1.1742; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 5 ms against 2 ms, S09 Q dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 14.339 deg (+0.1319 %); trips - / - against - / -; highest average plant 6 1.1132/1.1161, plant 16 1.1743/1.1805; out of step None/None | 0.005 Hz, 1 %, same trips | pass |
| 5 ms against 2 ms, S09 V dip16 | lowest 58.88277 (-0.000007) Hz, largest angle change 46.277 deg (+0.0403 %); trips - / 1.1700 s against - / 1.1680 s; highest average plant 6 1.1442/1.1410, plant 16 1.2078/1.2091; out of step None/None | 0.005 Hz, 1 %, same trips | pass |

## W5: Short circuit at bus 26, Simulink against Python

| Case | Measured | Mark | Result |
|---|---|---|---|
| T09_Q_short26: start | largest gap of 39 voltages 5.6e-06 p.u., of generator and plant power 8.2e-04 % | reported | reported |
| T09_Q_short26 | settled 60.0429/60.0425 Hz (-0.0004); lowest 60.0000/59.9994 (-0.0006); swing 0.627/0.626 Hz (-0.2 %); largest angle change 17.41/16.95 deg (-0.46, -2.6 %); trips of plants 6 and 16: Python - / -, Simulink - / -; highest average that the protection reads, plant 6 1.073/1.085, plant 16 1.107/1.121 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, no trip | pass |
| T09_V_short26: start | largest gap of 39 voltages 6.5e-06 p.u., of generator and plant power 7.2e-04 % | reported | reported |
| T09_V_short26 | settled 60.0407/60.0404 Hz (-0.0003); lowest 60.0000/59.9994 (-0.0006); swing 0.627/0.626 Hz (-0.1 %); largest angle change 17.16/16.71 deg (-0.45, -2.6 %); trips of plants 6 and 16: Python - / -, Simulink - / -; highest average that the protection reads, plant 6 1.088/1.099, plant 16 1.106/1.120 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, no trip | pass |
| S09_Q_short26: start | largest gap of 39 voltages 2.7e-06 p.u., of generator and plant power 4.1e-04 % | reported | reported |
| S09_Q_short26 | settled 60.0543/60.0537 Hz (-0.0006); lowest 60.0000/59.9995 (-0.0005); swing 0.676/0.675 Hz (-0.1 %); largest angle change 26.22/25.71 deg (-0.50, -1.9 %); trips of plants 6 and 16: Python - / -, Simulink - / -; highest average that the protection reads, plant 6 1.087/1.103, plant 16 1.125/1.143 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, no trip | pass |
| S09_V_short26: start | largest gap of 39 voltages 3.1e-06 p.u., of generator and plant power 3.5e-04 % | reported | reported |
| S09_V_short26 | settled 60.0431/60.0427 Hz (-0.0004); lowest 60.0000/59.9995 (-0.0005); swing 0.682/0.682 Hz (+0.0 %); largest angle change 25.95/25.47 deg (-0.48, -1.8 %); trips of plants 6 and 16: Python - / -, Simulink - / -; highest average that the protection reads, plant 6 1.108/1.122, plant 16 1.154/1.171 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, no trip | pass |
| Simulink runs from the model and data files as they are now | model MD5 03b107b6; other files: none | none | pass |

## W6: Hard case bus 16, Simulink against Python

| Case | Measured | Mark | Result |
|---|---|---|---|
| T09_Q_short16: start | largest gap of 39 voltages 5.6e-06 p.u., of generator and plant power 8.2e-04 % | reported | reported |
| T09_Q_short16 | settled 59.3292/59.3349 Hz (+0.0057); lowest 59.0154/59.0274 (+0.0120); swing 0.576/0.579 Hz (+0.5 %); largest angle change 44.63/44.31 deg (-0.32, -0.7 %); trips of plants 6 and 16: Python - / 1.1160 s, Simulink - / 1.1157 s; highest average that the protection reads, plant 6 1.166/1.176, plant 16 1.287/1.277 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, same trips within 0.02 s | pass |
| S09_Q_short16: start | largest gap of 39 voltages 2.7e-06 p.u., of generator and plant power 4.1e-04 % | reported | reported |
| S09_Q_short16 | settled 59.2674/59.2750 Hz (+0.0076); lowest 58.9443/58.9597 (+0.0154); swing 0.628/0.631 Hz (+0.4 %); largest angle change 72.83/72.42 deg (-0.41, -0.6 %); trips of plants 6 and 16: Python - / 1.1160 s, Simulink - / 1.1152 s; highest average that the protection reads, plant 6 1.180/1.181, plant 16 1.352/1.306 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, same trips within 0.02 s | pass |
| T09_Q_short16off: start | largest gap of 39 voltages 5.6e-06 p.u., of generator and plant power 8.2e-04 % | reported | reported |
| T09_Q_short16off | settled 60.0546/60.0542 Hz (-0.0005); lowest 60.0000/59.9972 (-0.0028); swing 0.585/0.584 Hz (-0.1 %); largest angle change 41.16/40.61 deg (-0.55, -1.3 %); trips of plants 6 and 16: Python - / -, Simulink - / -; highest average that the protection reads, plant 6 1.175/1.191, plant 16 1.314/1.327 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, same trips within 0.02 s | pass |
| S09_Q_short16off: start | largest gap of 39 voltages 2.7e-06 p.u., of generator and plant power 4.1e-04 % | reported | reported |
| S09_Q_short16off | settled 60.0480/60.0475 Hz (-0.0005); lowest 60.0000/59.9990 (-0.0010); swing 0.652/0.651 Hz (-0.2 %); largest angle change 22.18/21.33 deg (-0.85, -3.8 %); trips of plants 6 and 16: Python - / -, Simulink - / -; highest average that the protection reads, plant 6 1.196/1.208, plant 16 1.399/1.406 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, same trips within 0.02 s | pass |
| Simulink runs from the model and data files as they are now | model MD5 03b107b6; other files: none | none | pass |
| T09_Q_short16off: when the protection would have tripped | Python - / 1.1160 s | reported | reported |
| S09_Q_short16off: when the protection would have tripped | Python - / 1.1160 s | reported | reported |
| T09_Q_short16lag: new model with the lag against the model of 29 December, 10 s | largest gap: speeds 8.9e-06 Hz, angles 1.2e-03 deg; trips - / - | reported | reported |
| S09_Q_short16lag: new model with the lag against the model of 29 December, 10 s | largest gap: speeds 7.4e-06 Hz, angles 7.8e-04 deg; trips - / - | reported | reported |

## W7, V1: Same model

| Case | Measured | Mark | Result |
|---|---|---|---|
| (b) version 1 with the lag, grid5, T09 Q loss400 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1 with the lag, grid5, T09 Q loss6 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1 with the lag, grid5, T09 Q dip16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1 with the lag, grid5, T09 Q short16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1 with the lag, grid5, S09 Q loss400 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1 with the lag, grid5, S09 Q loss6 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1 with the lag, grid5, S09 Q dip16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1 with the lag, grid5, S09 Q short16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1 with the lag, grid5, T09 V loss400 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1 with the lag, grid5, T09 V loss6 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1 with the lag, grid5, T09 V dip16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1 with the lag, grid5, T09 V short16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1 with the lag, grid5, S09 V loss400 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1 with the lag, grid5, S09 V loss6 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1 with the lag, grid5, S09 V dip16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1 with the lag, grid5, S09 V short16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (a) all parts off, grid4, T09 Q loss6 | largest gap 0.0e+00 (angle bus 30; 112 states) | 1e-9 | pass |
| (a) all parts off, grid4, T09 Q loss400 | largest gap 0.0e+00 (angle bus 30; 112 states) | 1e-9 | pass |
| (a) all parts off, grid4, T09 Q dip16 | largest gap 0.0e+00 (angle bus 30; 112 states) | 1e-9 | pass |
| (a) all parts off, grid4, S09 Q loss6 | largest gap 0.0e+00 (angle bus 30; 112 states) | 1e-9 | pass |
| (a) all parts off, grid4, S09 Q loss400 | largest gap 0.0e+00 (angle bus 30; 112 states) | 1e-9 | pass |
| (a) all parts off, grid4, S09 Q dip16 | largest gap 0.0e+00 (angle bus 30; 112 states) | 1e-9 | pass |
| (a) all parts off, grid4, T09 V loss6 | largest gap 0.0e+00 (angle bus 30; 112 states) | 1e-9 | reported |
| (a) all parts off, grid4, T09 V loss400 | largest gap 0.0e+00 (angle bus 30; 112 states) | 1e-9 | reported |
| (a) all parts off, grid4, T09 V dip16 | largest gap 0.0e+00 (angle bus 30; 112 states) | 1e-9 | reported |
| (a) all parts off, grid4, S09 V loss6 | largest gap 0.0e+00 (angle bus 30; 112 states) | 1e-9 | reported |
| (a) all parts off, grid4, S09 V loss400 | largest gap 0.0e+00 (angle bus 30; 112 states) | 1e-9 | reported |
| (a) all parts off, grid4, S09 V dip16 | largest gap 0.0e+00 (angle bus 30; 112 states) | 1e-9 | reported |
| control: temporary droop time 6.3 -> 6.3001 s | largest gap 3.5e-08 (Efd bus 30) | reported: a changed value must show, an unused one must not | reported |
| control: dead band 0.036 -> 0.03601 Hz | largest gap 2.1e-05 (Efd bus 30) | reported: a changed value must show, an unused one must not | reported |
| control: main transformer 0.09 -> 0.090001 | largest gap 2.1e-05 (Efd bus 31) | reported: a changed value must show, an unused one must not | reported |
| control: valve limits off by 0.001 (never reached) | largest gap 0.0e+00 (angle bus 30) | reported: a changed value must show, an unused one must not | reported |

## W7, V2: At rest

| Case | Measured | Mark | Result |
|---|---|---|---|
| T09_Q | largest movement 4.5e-09 Hz in 20 s | 0.001 Hz | pass |
| T12_Q | largest movement 7.3e-09 Hz in 20 s | 0.001 Hz | pass |
| T30_Q | largest movement 2.9e-08 Hz in 20 s | 0.001 Hz | pass |
| S09_Q | largest movement 9.5e-08 Hz in 20 s | 0.001 Hz | pass |
| S12_Q | largest movement 6.4e-07 Hz in 20 s | 0.001 Hz | pass |
| T09_V | largest movement 4.9e-09 Hz in 20 s | 0.001 Hz | pass |
| T12_V | largest movement 8.1e-09 Hz in 20 s | 0.001 Hz | pass |
| T30_V | largest movement 3.0e-08 Hz in 20 s | 0.001 Hz | pass |
| S09_V | largest movement 9.7e-08 Hz in 20 s | 0.001 Hz | pass |
| S12_V | largest movement 5.9e-07 Hz in 20 s | 0.001 Hz | pass |

## W7, V3: Settled frequency

| Case | Measured | Mark | Result |
|---|---|---|---|
| T09_Q_loss400 | settled 59.7575, formula 59.7576 Hz (+0.023 % of the deviation); last 5 s 8.4e-06 Hz; highest valve 61.1 % of its limit; power taken over 412 MW | 5 %, 0.0001 Hz, no valve at its limit | pass |
| T09_V_loss400 | settled 59.7609, formula 59.7610 Hz (+0.023 % of the deviation); last 5 s 8.1e-06 Hz; highest valve 61.7 % of its limit; power taken over 405 MW | 5 %, 0.0001 Hz, no valve at its limit | pass |
| S09_Q_loss400 | settled 59.7239, formula 59.7240 Hz (+0.023 % of the deviation); last 5 s 9.8e-06 Hz; highest valve 75.0 % of its limit; power taken over 415 MW | 5 %, 0.0001 Hz, no valve at its limit | pass |
| S09_V_loss400 | settled 59.7300, formula 59.7301 Hz (+0.023 % of the deviation); last 5 s 9.4e-06 Hz; highest valve 75.8 % of its limit; power taken over 405 MW | 5 %, 0.0001 Hz, no valve at its limit | pass |

## W7, V4: Time step

| Case | Measured | Mark | Result |
|---|---|---|---|
| 2 ms against 1 ms, T09 loss400 | lowest 59.64769 (-0.000000) Hz, largest angle change 9.485 deg (+0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, T09 loss6 | lowest 59.08290 (-0.000000) Hz, largest angle change 26.862 deg (-0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, T09 dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 11.743 deg (+0.1388 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, T09 short16 | lowest 59.01540 (+0.000000) Hz, largest angle change 44.628 deg (+0.0292 %); out of step None/None, trips [None, 1.116]/[None, 1.116] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, S09 loss400 | lowest 59.60123 (-0.000000) Hz, largest angle change 9.150 deg (+0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, S09 loss6 | lowest 58.96489 (-0.000000) Hz, largest angle change 25.627 deg (-0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, S09 dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 14.320 deg (+0.1163 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, S09 short16 | lowest 58.94432 (-0.000004) Hz, largest angle change 72.838 deg (-0.0128 %); out of step None/None, trips [None, 1.116]/[None, 1.115] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, T09 loss400 | lowest 59.64769 (-0.000000) Hz, largest angle change 9.485 deg (+0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, T09 loss6 | lowest 59.08290 (-0.000000) Hz, largest angle change 26.862 deg (-0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, T09 dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 11.784 deg (+0.3498 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, T09 short16 | lowest 59.01540 (-0.000001) Hz, largest angle change 44.660 deg (+0.0717 %); out of step None/None, trips [None, 1.12]/[None, 1.116] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, S09 loss400 | lowest 59.60123 (-0.000000) Hz, largest angle change 9.150 deg (+0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, S09 loss6 | lowest 58.96489 (-0.000000) Hz, largest angle change 25.627 deg (-0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, S09 dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 14.339 deg (+0.1319 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, S09 short16 | lowest 58.94433 (+0.000008) Hz, largest angle change 72.864 deg (+0.0359 %); out of step None/None, trips [None, 1.115]/[None, 1.116] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, T09 loss400, voltage control | lowest 59.63014 (-0.000000) Hz, largest angle change 10.427 deg (+0.0000 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, T09 loss6, voltage control | lowest 59.04242 (+0.000000) Hz, largest angle change 27.012 deg (-0.0000 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, T09 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 11.380 deg (+0.0931 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, T09 short16, voltage control | lowest 58.96621 (-0.000000) Hz, largest angle change 42.917 deg (+0.0236 %); trips - / 1.1160 s against - / 1.1160 s; the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, S09 loss400, voltage control | lowest 59.57623 (-0.000000) Hz, largest angle change 9.975 deg (+0.0000 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, S09 loss6, voltage control | lowest 58.90119 (-0.000000) Hz, largest angle change 25.445 deg (+0.0000 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, S09 dip16, voltage control | lowest 58.88278 (+0.000013) Hz, largest angle change 46.258 deg (+0.1024 %); trips - / 1.1680 s against - / 1.1670 s; the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, S09 short16, voltage control | lowest 58.90381 (-0.000001) Hz, largest angle change 71.539 deg (-0.0045 %); trips - / 1.1140 s against - / 1.1140 s; the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, T12 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 20.096 deg (+0.1542 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, S12 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 24.056 deg (-0.0910 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, T09 loss400, voltage control | lowest 59.63014 (-0.000000) Hz, largest angle change 10.427 deg (-0.0000 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, T09 loss6, voltage control | lowest 59.04242 (+0.000000) Hz, largest angle change 27.012 deg (+0.0000 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, T09 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 11.363 deg (-0.0569 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, T09 short16, voltage control | lowest 58.96621 (+0.000000) Hz, largest angle change 42.931 deg (+0.0565 %); trips - / 1.1175 s against - / 1.1160 s; the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, S09 loss400, voltage control | lowest 59.57623 (-0.000000) Hz, largest angle change 9.975 deg (-0.0000 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, S09 loss6, voltage control | lowest 58.90119 (-0.000000) Hz, largest angle change 25.445 deg (-0.0000 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, S09 dip16, voltage control | lowest 58.88277 (+0.000009) Hz, largest angle change 46.243 deg (+0.0682 %); trips - / 1.1675 s against - / 1.1670 s; the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, S09 short16, voltage control | lowest 58.90381 (-0.000000) Hz, largest angle change 71.538 deg (-0.0060 %); trips - / 1.1150 s against - / 1.1140 s; the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, T12 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 20.101 deg (+0.1798 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, S12 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 24.139 deg (+0.2548 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, T09 loss400, voltage control | lowest 59.63014 (+0.000000) Hz, largest angle change 10.427 deg (-0.0000 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, T09 loss6, voltage control | lowest 59.04242 (+0.000000) Hz, largest angle change 27.012 deg (-0.0000 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, T09 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 11.440 deg (+0.5252 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, T09 short16, voltage control | lowest 58.96621 (-0.000000) Hz, largest angle change 42.957 deg (+0.0936 %); trips - / 1.1200 s against - / 1.1160 s; the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, S09 loss400, voltage control | lowest 59.57623 (+0.000000) Hz, largest angle change 9.975 deg (-0.0000 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, S09 loss6, voltage control | lowest 58.90119 (+0.000000) Hz, largest angle change 25.445 deg (-0.0000 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, S09 dip16, voltage control | lowest 58.88277 (-0.000007) Hz, largest angle change 46.277 deg (+0.0403 %); trips - / 1.1700 s against - / 1.1680 s; the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, S09 short16, voltage control | lowest 58.90381 (+0.000000) Hz, largest angle change 71.526 deg (-0.0190 %); trips - / 1.1150 s against - / 1.1140 s; the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, T12 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 20.156 deg (+0.2973 %); trips - / - against - / -; the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, S12 dip16, voltage control | lowest 60.00000 (-0.000000) Hz, largest angle change 24.292 deg (+0.9788 %); trips - / - against - / -; the limits of the check would be met | reported | reported |

## W7, V5: Simulink against Python

| Case | Measured | Mark | Result |
|---|---|---|---|
| T09_Q_loss400: start | largest gap of 39 voltages 5.6e-06 p.u., of generator and plant power 8.3e-04 % | 0.001 p.u., 0.5 % | pass |
| T09_Q_loss400 | settled 59.7498/59.7519 Hz (+0.0021); lowest 59.6477/59.6523 (+0.0046); swing 0.632/0.633 Hz (+0.1 %); largest angle change 9.49/9.43 deg (-0.06, -0.6 %); trips of plants 6 and 16: Python - / -, Simulink - / -; highest average that the protection reads, plant 6 1.053/1.052, plant 16 1.060/1.060 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, same trips within 0.02 s | pass |
| T09_Q_loss6: start | largest gap of 39 voltages 5.6e-06 p.u., of generator and plant power 8.3e-04 % | 0.001 p.u., 0.5 % | pass |
| T09_Q_loss6 | settled 59.3755/59.3806 Hz (+0.0052); lowest 59.0829/59.0941 (+0.0112); swing 0.624/0.625 Hz (+0.2 %); largest angle change 26.86/26.99 deg (+0.12, +0.5 %); trips of plants 6 and 16: Python - / -, Simulink - / -; highest average that the protection reads, plant 6 1.057/1.055, plant 16 1.061/1.060 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, same trips within 0.02 s | pass |
| T09_Q_dip16: start | largest gap of 39 voltages 5.6e-06 p.u., of generator and plant power 8.3e-04 % | 0.001 p.u., 0.5 % | pass |
| T09_Q_dip16 | settled 60.0157/60.0128 Hz (-0.0028); lowest 60.0000/59.9998 (-0.0002); swing 0.624/0.624 Hz (+0.0 %); largest angle change 11.74/11.42 deg (-0.32, -2.7 %); trips of plants 6 and 16: Python - / -, Simulink - / -; highest average that the protection reads, plant 6 1.115/1.130, plant 16 1.178/1.195 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, same trips within 0.02 s | pass |
| S09_Q_loss400: start | largest gap of 39 voltages 2.7e-06 p.u., of generator and plant power 4.1e-04 % | 0.001 p.u., 0.5 % | pass |
| S09_Q_loss400 | settled 59.7136/59.7165 Hz (+0.0029); lowest 59.6012/59.6074 (+0.0062); swing 0.674/0.674 Hz (+0.1 %); largest angle change 9.15/9.09 deg (-0.06, -0.7 %); trips of plants 6 and 16: Python - / -, Simulink - / -; highest average that the protection reads, plant 6 1.049/1.048, plant 16 1.044/1.044 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, same trips within 0.02 s | pass |
| S09_Q_loss6: start | largest gap of 39 voltages 2.7e-06 p.u., of generator and plant power 4.1e-04 % | 0.001 p.u., 0.5 % | pass |
| S09_Q_loss6 | settled 59.2839/59.2912 Hz (+0.0073); lowest 58.9649/58.9799 (+0.0150); swing 0.660/0.661 Hz (+0.2 %); largest angle change 25.63/25.79 deg (+0.16, +0.6 %); trips of plants 6 and 16: Python - / -, Simulink - / -; highest average that the protection reads, plant 6 1.053/1.051, plant 16 1.045/1.044 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, same trips within 0.02 s | pass |
| S09_Q_dip16: start | largest gap of 39 voltages 2.7e-06 p.u., of generator and plant power 4.1e-04 % | 0.001 p.u., 0.5 % | pass |
| S09_Q_dip16 | settled 60.0174/60.0139 Hz (-0.0035); lowest 60.0000/60.0000 (-0.0000); swing 0.668/0.668 Hz (+0.0 %); largest angle change 14.32/13.97 deg (-0.35, -2.4 %); trips of plants 6 and 16: Python - / -, Simulink - / -; highest average that the protection reads, plant 6 1.116/1.132, plant 16 1.181/1.198 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, same trips within 0.02 s | pass |
| S09_V_loss400: start | largest gap of 39 voltages 3.1e-06 p.u., of generator and plant power 3.5e-04 % | 0.001 p.u., 0.5 % | pass |
| S09_V_loss400 | settled 59.7204/59.7228 Hz (+0.0024); lowest 59.5762/59.5825 (+0.0063); swing 0.685/0.686 Hz (+0.2 %); largest angle change 9.98/9.92 deg (-0.05, -0.5 %); trips of plants 6 and 16: Python - / -, Simulink - / -; highest average that the protection reads, plant 6 1.044/1.044, plant 16 1.047/1.047 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, same trips within 0.02 s | pass |
| S09_V_dip16: start | largest gap of 39 voltages 3.1e-06 p.u., of generator and plant power 3.5e-04 % | 0.001 p.u., 0.5 % | pass |
| S09_V_dip16 | settled 59.2550/59.2620 Hz (+0.0069); lowest 58.8828/58.8978 (+0.0151); swing 0.657/0.659 Hz (+0.3 %); largest angle change 46.26/46.22 deg (-0.04, -0.1 %); trips of plants 6 and 16: Python - / 1.1680 s, Simulink - / 1.1675 s; highest average that the protection reads, plant 6 1.141/1.135, plant 16 1.209/1.201 p.u. | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg, same trips within 0.02 s | pass |
| test signal at exciter 30 | generator 37: peak -3.2916/-3.2815 mHz (-0.31 %) at 2.39/2.39 s | same direction, 10 % | pass |
| test signal at plant 16 | generator 33: peak -8.1660/-8.1091 mHz (-0.70 %) at 2.31/2.32 s | same direction, 10 % | pass |
| T09_Q_none, Simulink | largest movement 3.3e-05 Hz in 20 s | reported (0.001 Hz in Python) | reported |
| S09_Q_none, Simulink | largest movement 2.0e-05 Hz in 20 s | reported (0.001 Hz in Python) | reported |
| S09_V_shallow: dip at bus 16 to 0.8 p.u. for 0.10 s, late trip | trips of plants 6 and 16: Python - / 11.3460 s, Simulink - / 12.6031 s; at 5 s: converters of plant 16 1.175/1.173 p.u., bus 16 1.092/1.091 (before the dip 1.068 and 1.043); lowest 58.904/58.922 Hz | reported | reported |
| Simulink runs from the model and data files as they are now | model MD5 03b107b6; other files: none | none | pass |

## W7, V6: Limits and protection

| Case | Measured | Mark | Result |
|---|---|---|---|
| (a) forced, Python, 8 runs | above or below the limit: field +0.000000 (at the limit), PSS +0.000000 (at the limit), valve +0.000000 (at the limit), current -0.000000 (at the limit) p.u. | 0.000001 p.u. | pass |
| (a) second way of solving the load voltages | used 852 times in the forced runs; largest gap between both ways at 80 moments of the dip and the short circuit 6.2e-10 p.u. | reported | reported |
| (a) events, Python (V2 to V5, W4 to W6), 126 runs | above or below the limit: field +0.000000 (at the limit), PSS -4.671515, valve -0.012219, current -0.000376 p.u. | 0.000001 p.u. | pass |
| (a) events, Simulink (V5, W5, W6), 18 runs | above or below the limit: field +0.000000 (at the limit), PSS -4.535287, valve -0.014941, current +0.000000 (at the limit) p.u. | 0.000001 p.u. | pass |

## W7, V7: Outside check, ANDES 2.0.0

| Case | Measured | Mark | Result |
|---|---|---|---|
| ANDES runs | the saved runs of 29 December; input file the same as then; W1 for the loss of plant 6 holds | reported | reported |
| T09: ANDES before the event | voltage gap 2.4e-07 p.u., largest movement in 5 s 0.0e+00 Hz; run finished True, 60 s | reported | reported |
| T09: our phase-locked loop on | settled 59.3963/59.3963 Hz (-0.0000); lowest 59.1759/59.1757 (+0.0002); swing 0.6256/0.6252 Hz (+0.06 %); largest gap of any speed 0.0012 Hz | 0.02 Hz, 0.05 Hz, 5 % | pass |
| T09: our phase-locked loop off (like for like) | settled 59.3963/59.3963 Hz (-0.0000); lowest 59.1759/59.1757 (+0.0002); swing 0.6256/0.6252 Hz (+0.06 %); largest gap of any speed 0.0008 Hz | 0.02 Hz, 0.05 Hz, 5 % (reported) | reported |
| T09: ANDES 10 ms against 5 ms, 12 s | average frequency differs by at most 6.7e-05 Hz | reported | reported |
| S09: ANDES before the event | voltage gap 3.4e-07 p.u., largest movement in 5 s 0.0e+00 Hz; run finished True, 60 s | reported | reported |
| S09: our phase-locked loop on | settled 59.3113/59.3113 Hz (-0.0000); lowest 59.0867/59.0864 (+0.0003); swing 0.6626/0.6618 Hz (+0.12 %); largest gap of any speed 0.0018 Hz | 0.02 Hz, 0.05 Hz, 5 % | pass |
| S09: our phase-locked loop off (like for like) | settled 59.3113/59.3113 Hz (+0.0000); lowest 59.0866/59.0864 (+0.0002); swing 0.6626/0.6618 Hz (+0.12 %); largest gap of any speed 0.0010 Hz | 0.02 Hz, 0.05 Hz, 5 % (reported) | reported |
| S09: ANDES 10 ms against 5 ms, 12 s | average frequency differs by at most 6.4e-05 Hz | reported | reported |

## W7, V8: Linear model

| Case | Measured | Mark | Result |
|---|---|---|---|
| linear() against the model: version 1, dead band off | largest gap 0.0008 % of the largest movement (98 states) | reported | reported |
| linear() against the model: all parts off | largest gap 0.0007 % of the largest movement (107 states) | reported | reported |
| linear() against the model: without hydro governor | largest gap 0.0008 % of the largest movement (97 states) | reported | reported |
| linear() against the model: without constant-current loads | largest gap 0.0008 % of the largest movement (98 states) | reported | reported |
| linear() against the model: without plant connection | largest gap 0.0008 % of the largest movement (98 states) | reported | reported |
| linear() against the model: current follows the voltage at once | largest gap 0.0008 % of the largest movement (94 states) | reported | reported |
| linear() against the model: version 1, voltage control | largest gap 0.0008 % of the largest movement (98 states) | reported | reported |
| T09 Q, dead band off | least damped swing 1.0568 Hz, 8.796 % (advisor 1.057 Hz, 8.80 %); angle bus 30, speed bus 30; 98 states, largest real part +1e-08 per s | 0.005 Hz, 0.1 points | pass |
| T09 V, dead band off | least damped swing 1.0566 Hz, 8.851 %; angle bus 30, speed bus 30; 98 states, largest real part +4e-09 per s | reported | reported |
| S09 Q, dead band off | least damped swing 1.0546 Hz, 10.550 % (advisor 1.055 Hz, 10.55 %); angle bus 30, speed bus 30; 80 states, largest real part +3e-09 per s | 0.005 Hz, 0.1 points | pass |
| S09 V, dead band off | least damped swing 1.0481 Hz, 10.773 %; angle bus 30, speed bus 30; 80 states, largest real part +5e-09 per s | reported | reported |
| T12 Q, dead band off | least damped swing 1.0528 Hz, 9.979 % (advisor 1.053 Hz, 9.98 %); angle bus 30, speed bus 30; 98 states, largest real part +1e-09 per s | 0.005 Hz, 0.1 points | pass |
| T12 V, dead band off | least damped swing 1.0519 Hz, 10.046 %; angle bus 30, speed bus 30; 98 states, largest real part -6e-09 per s | reported | reported |
| T30 Q, dead band off | least damped swing 1.0529 Hz, 11.050 % (advisor 1.053 Hz, 11.05 %); angle bus 30, speed bus 30; 98 states, largest real part -5e-11 per s | 0.005 Hz, 0.1 points | pass |
| T30 V, dead band off | least damped swing 1.0503 Hz, 11.167 %; angle bus 30, speed bus 30; 98 states, largest real part +5e-09 per s | reported | reported |
| S12 Q, dead band off | least damped swing 1.0554 Hz, 11.599 %; angle bus 30, speed bus 30; 80 states, largest real part -4e-09 per s | reported | reported |
| S12 V, dead band off | least damped swing 1.0475 Hz, 11.861 %; angle bus 30, speed bus 30; 80 states, largest real part +7e-09 per s | reported | reported |
| T09 Q, dead band on | least damped swing 1.0696 Hz, 9.561 %; angle bus 30, speed bus 30; 98 states, largest real part +6e-05 per s | reported | reported |
| T09 V, dead band on | least damped swing 1.0695 Hz, 9.591 %; angle bus 30, speed bus 30; 98 states, largest real part +4e-05 per s | reported | reported |
| S09 Q, dead band on | least damped swing 1.0666 Hz, 11.240 %; angle bus 30, speed bus 30; 80 states, largest real part +3e-05 per s | reported | reported |
| S09 V, dead band on | least damped swing 1.0605 Hz, 11.414 %; angle bus 30, speed bus 30; 80 states, largest real part +4e-05 per s | reported | reported |
| T12 Q, dead band on | least damped swing 1.0653 Hz, 10.730 %; angle bus 30, speed bus 30; 98 states, largest real part +2e-05 per s | reported | reported |
| T12 V, dead band on | least damped swing 1.0644 Hz, 10.770 %; angle bus 30, speed bus 30; 98 states, largest real part +2e-09 per s | reported | reported |
| T30 Q, dead band on | least damped swing 0.6408 Hz, 11.011 %; angle bus 39, speed bus 39; 98 states, largest real part -7e-09 per s | reported | reported |
| T30 V, dead band on | least damped swing 1.0622 Hz, 11.852 %; angle bus 30, speed bus 30; 98 states, largest real part +4e-05 per s | reported | reported |
| S12 Q, dead band on | least damped swing 1.0668 Hz, 12.262 %; angle bus 30, speed bus 30; 80 states, largest real part -2e-09 per s | reported | reported |
| S12 V, dead band on | least damped swing 1.0590 Hz, 12.477 %; angle bus 30, speed bus 30; 80 states, largest real part +5e-05 per s | reported | reported |

## 96 random points (reported)

| Case | Measured | Mark | Result |
|---|---|---|---|
| 400 MW loss, all generators, 48 points | trips: plant 6 at 0, plant 16 at 0; highest average 1.055 / 1.066 p.u.; largest angle change 7.7 to 10.8 deg (R13), median 10.3; lowest 59.628 Hz (R67), median 59.644; highest 60.000 Hz (R03); below 59.5 Hz: 0; out of step: 0; a valve reaches its limit: 0; average between 1.15 and 1.25: 0, above 1.18: 0; a converter above 1.1 p.u. at the end: 0 | reported | reported |
| 400 MW loss, 35 and 36 off, 48 points | trips: plant 6 at 0, plant 16 at 0; highest average 1.049 / 1.049 p.u.; largest angle change 7.6 to 12.8 deg (R06), median 10.4; lowest 59.575 Hz (R04), median 59.594; highest 60.000 Hz (R06); below 59.5 Hz: 0; out of step: 0; a valve reaches its limit: 3; average between 1.15 and 1.25: 0, above 1.18: 0; a converter above 1.1 p.u. at the end: 0 | reported | reported |
| short circuit at bus 26, line 26-27 off, all generators, 48 points | trips: plant 6 at 0, plant 16 at 0; highest average 1.103 / 1.117 p.u.; largest angle change 17.1 to 32.2 deg (R41), median 25.1; lowest 60.000 Hz (R01), median 60.000; highest 60.070 Hz (R77); below 59.5 Hz: 0; out of step: 0; a valve reaches its limit: 0; average between 1.15 and 1.25: 0, above 1.18: 0; a converter above 1.1 p.u. at the end: 0 | reported; stop and ask if a plant trips or a generator loses synchronism | reported |
| short circuit at bus 26, line 26-27 off, 35 and 36 off, 48 points | trips: plant 6 at 0, plant 16 at 0; highest average 1.119 / 1.160 p.u.; largest angle change 26.0 to 49.8 deg (R02), median 35.9; lowest 60.000 Hz (R02), median 60.000; highest 60.108 Hz (R02); below 59.5 Hz: 0; out of step: 0; a valve reaches its limit: 0; average between 1.15 and 1.25: 7, above 1.18: 0; a converter above 1.1 p.u. at the end: 0 | reported; stop and ask if a plant trips or a generator loses synchronism | reported |
| short circuit at bus 2, line 2-3 off, all generators, 48 points | trips: plant 6 at 0, plant 16 at 0; highest average 1.124 / 1.134 p.u.; largest angle change 12.0 to 19.8 deg (R41), median 15.0; lowest 60.000 Hz (R01), median 60.000; highest 60.085 Hz (R41); below 59.5 Hz: 0; out of step: 0; a valve reaches its limit: 0; average between 1.15 and 1.25: 0, above 1.18: 0; a converter above 1.1 p.u. at the end: 0 | reported | reported |
| short circuit at bus 2, line 2-3 off, 35 and 36 off, 48 points | trips: plant 6 at 0, plant 16 at 2; highest average 1.163 / 1.206 p.u.; largest angle change 15.2 to 56.5 deg (R60), median 22.4; lowest 58.953 Hz (R60), median 60.000; highest 60.141 Hz (R02); below 59.5 Hz: 2; out of step: 0; a valve reaches its limit: 1; average between 1.15 and 1.25: 31, above 1.18: 17; a converter above 1.1 p.u. at the end: 0 | reported | reported |
| hard case: bus 16, line 16-17 off, with the trip, all generators, 48 points | trips: plant 6 at 0, plant 16 at 48; highest average 1.190 / 1.315 p.u.; largest angle change 29.7 to 48.0 deg (R93), median 37.1; lowest 58.977 Hz (R19), median 59.349; highest 60.092 Hz (R43); below 59.5 Hz: 48; out of step: 0; a valve reaches its limit: 0; average between 1.15 and 1.25: 36, above 1.18: 48; a converter above 1.1 p.u. at the end: 0 | reported | reported |
| hard case: bus 16, line 16-17 off, with the trip, 35 and 36 off, 48 points | trips: plant 6 at 0, plant 16 at 48; highest average 1.186 / 1.362 p.u.; largest angle change 55.8 to 78.2 deg (R32), median 70.1; lowest 58.903 Hz (R76), median 59.124; highest 60.103 Hz (R02); below 59.5 Hz: 47; out of step: 0; a valve reaches its limit: 30; average between 1.15 and 1.25: 45, above 1.18: 48; a converter above 1.1 p.u. at the end: 0 | reported | reported |
| hard case: bus 16, line 16-17 off, protection switched off, all generators, 48 points | trips: plant 6 at 0, plant 16 at 0; highest average 1.198 / 1.339 p.u.; largest angle change 31.7 to 55.5 deg (R93), median 40.8; lowest 60.000 Hz (R01), median 60.000; highest 60.098 Hz (R41); below 59.5 Hz: 0; out of step: 0; a valve reaches its limit: 0; average between 1.15 and 1.25: 48, above 1.18: 48; a converter above 1.1 p.u. at the end: 0 | reported | reported |
| hard case: bus 16, line 16-17 off, protection switched off, 35 and 36 off, 48 points | trips: plant 6 at 0, plant 16 at 0; highest average 1.216 / 1.449 p.u.; largest angle change 19.7 to 44.8 deg (R02), median 28.8; lowest 60.000 Hz (R02), median 60.000; highest 60.126 Hz (R02); below 59.5 Hz: 0; out of step: 0; a valve reaches its limit: 0; average between 1.15 and 1.25: 48, above 1.18: 48; a converter above 1.1 p.u. at the end: 0 | reported | reported |
| points that cannot start | 0: none | reported | reported |

## Other places for a short circuit (reported)

| Case | Measured | Mark | Result |
|---|---|---|---|
| short circuit at bus 26, line 26-29 off, 12 points | trips at 0, 0 of them late; highest average 1.113 / 1.150 p.u.; out of step 0 | reported | reported |
| short circuit at bus 26, line 26-28 off, 12 points | trips at 0, 0 of them late; highest average 1.115 / 1.153 p.u.; out of step 0 | reported | reported |
| short circuit at bus 26, line 26-27 off, 12 points | trips at 0, 0 of them late; highest average 1.114 / 1.154 p.u.; out of step 0 | reported | reported |
| short circuit at bus 26, line 25-26 off, 12 points | trips at 0, 0 of them late; highest average 1.115 / 1.155 p.u.; out of step 0 | reported | reported |
| short circuit at bus 25, line 25-26 off, 12 points | trips at 0, 0 of them late; highest average 1.122 / 1.160 p.u.; out of step 0 | reported | reported |
| short circuit at bus 25, line 2-25 off, 12 points | trips at 0, 0 of them late; highest average 1.128 / 1.161 p.u.; out of step 0 | reported | reported |
| short circuit at bus 2, line 2-25 off, 12 points | trips at 0, 0 of them late; highest average 1.142 / 1.180 p.u.; out of step 0 | reported | reported |
| short circuit at bus 29, line 26-29 off, 12 points | trips at 6, 6 of them late; highest average 1.166 / 1.182 p.u.; out of step 0 | reported | reported |
| short circuit at bus 27, line 26-27 off, 12 points | trips at 0, 0 of them late; highest average 1.128 / 1.182 p.u.; out of step 0 | reported | reported |
| short circuit at bus 23, line 23-24 off, 12 points | trips at 0, 0 of them late; highest average 1.130 / 1.183 p.u.; out of step 0 | reported | reported |
| short circuit at bus 29, line 28-29 off, 12 points | trips at 6, 6 of them late; highest average 1.168 / 1.186 p.u.; out of step 0 | reported | reported |
| short circuit at bus 23, line 22-23 off, 12 points | trips at 0, 0 of them late; highest average 1.132 / 1.188 p.u.; out of step 0 | reported | reported |
| short circuit at bus 22, line 21-22 off, 12 points | trips at 0, 0 of them late; highest average 1.134 / 1.191 p.u.; out of step 0 | reported | reported |
| short circuit at bus 2, line 2-3 off, 12 points | trips at 0, 0 of them late; highest average 1.151 / 1.192 p.u.; out of step 0 | reported | reported |
| short circuit at bus 22, line 22-23 off, 12 points | trips at 0, 0 of them late; highest average 1.135 / 1.193 p.u.; out of step 0 | reported | reported |
| short circuit at bus 2, line 1-2 off, 12 points | trips at 0, 0 of them late; highest average 1.148 / 1.193 p.u.; out of step 0 | reported | reported |
| short circuit at bus 28, line 26-28 off, 12 points | trips at 10, 10 of them late; highest average 1.170 / 1.196 p.u.; out of step 0 | reported | reported |
| short circuit at bus 27, line 17-27 off, 12 points | trips at 0, 0 of them late; highest average 1.136 / 1.198 p.u.; out of step 0 | reported | reported |
| short circuit at bus 28, line 28-29 off, 12 points | trips at 9, 9 of them late; highest average 1.171 / 1.198 p.u.; out of step 0 | reported | reported |
| short circuit at bus 9, line 8-9 off, 12 points | trips at 12, 0 of them late; highest average 1.178 / 1.211 p.u.; out of step 0 | reported | reported |
| short circuit at bus 9, line 9-39 off, 12 points | trips at 12, 0 of them late; highest average 1.189 / 1.216 p.u.; out of step 0 | reported | reported |
| short circuit at bus 21, line 16-21 off, 12 points | trips at 10, 0 of them late; highest average 1.147 / 1.223 p.u.; out of step 0 | reported | reported |
| short circuit at bus 3, line 3-4 off, 12 points | trips at 10, 0 of them late; highest average 1.182 / 1.225 p.u.; out of step 0 | reported | reported |
| short circuit at bus 1, line 1-2 off, 12 points | trips at 12, 0 of them late; highest average 1.199 / 1.226 p.u.; out of step 0 | reported | reported |
| short circuit at bus 1, line 1-39 off, 12 points | trips at 12, 0 of them late; highest average 1.204 / 1.234 p.u.; out of step 0 | reported | reported |
| short circuit at bus 21, line 21-22 off, 12 points | trips at 12, 0 of them late; highest average 1.152 / 1.234 p.u.; out of step 0 | reported | reported |
| short circuit at bus 3, line 3-18 off, 12 points | trips at 12, 0 of them late; highest average 1.174 / 1.247 p.u.; out of step 0 | reported | reported |
| short circuit at bus 3, line 2-3 off, 12 points | trips at 12, 0 of them late; highest average 1.196 / 1.248 p.u.; out of step 0 | reported | reported |
| short circuit at bus 13, line 13-14 off, 12 points | trips at 12, 0 of them late; highest average 1.253 / 1.238 p.u.; out of step 0 | reported | reported |
| short circuit at bus 24, line 16-24 off, 12 points | trips at 12, 0 of them late; highest average 1.154 / 1.254 p.u.; out of step 0 | reported | reported |
| short circuit at bus 13, line 10-13 off, 12 points | trips at 12, 0 of them late; highest average 1.259 / 1.241 p.u.; out of step 0 | reported | reported |
| short circuit at bus 14, line 13-14 off, 12 points | trips at 12, 0 of them late; highest average 1.241 / 1.264 p.u.; out of step 0 | reported | reported |
| short circuit at bus 4, line 4-14 off, 12 points | trips at 12, 0 of them late; highest average 1.266 / 1.260 p.u.; out of step 0 | reported | reported |
| short circuit at bus 14, line 14-15 off, 12 points | trips at 12, 0 of them late; highest average 1.243 / 1.266 p.u.; out of step 0 | reported | reported |
| short circuit at bus 24, line 23-24 off, 12 points | trips at 12, 0 of them late; highest average 1.160 / 1.267 p.u.; out of step 0 | reported | reported |
| short circuit at bus 14, line 4-14 off, 12 points | trips at 12, 0 of them late; highest average 1.253 / 1.272 p.u.; out of step 0 | reported | reported |
| short circuit at bus 18, line 3-18 off, 12 points | trips at 12, 0 of them late; highest average 1.165 / 1.273 p.u.; out of step 0 | reported | reported |
| short circuit at bus 16, line 16-24 off, 12 points | trips at 12, 0 of them late; highest average 1.187 / 1.277 p.u.; out of step 0 | reported | reported |
| short circuit at bus 18, line 17-18 off, 12 points | trips at 12, 0 of them late; highest average 1.166 / 1.281 p.u.; out of step 0 | reported | reported |
| short circuit at bus 10, line 10-13 off, 12 points | trips at 12, 0 of them late; highest average 1.284 / 1.249 p.u.; out of step 0 | reported | reported |
| short circuit at bus 16, line 16-21 off, 12 points | trips at 12, 0 of them late; highest average 1.190 / 1.285 p.u.; out of step 0 | reported | reported |
| short circuit at bus 4, line 4-5 off, 12 points | trips at 12, 0 of them late; highest average 1.290 / 1.238 p.u.; out of step 0 | reported | reported |
| short circuit at bus 4, line 3-4 off, 12 points | trips at 12, 0 of them late; highest average 1.290 / 1.255 p.u.; out of step 0 | reported | reported |
| short circuit at bus 8, line 5-8 off, 12 points | trips at 12, 0 of them late; highest average 1.291 / 1.233 p.u.; out of step 0 | reported | reported |
| short circuit at bus 8, line 7-8 off, 12 points | trips at 12, 0 of them late; highest average 1.295 / 1.230 p.u.; out of step 0 | reported | reported |
| short circuit at bus 15, line 14-15 off, 12 points | trips at 12, 0 of them late; highest average 1.150 / 1.295 p.u.; out of step 0 | reported | reported |
| short circuit at bus 7, line 7-8 off, 12 points | trips at 12, 0 of them late; highest average 1.301 / 1.233 p.u.; out of step 0 | reported | reported |
| short circuit at bus 7, line 6-7 off, 12 points | trips at 12, 0 of them late; highest average 1.302 / 1.232 p.u.; out of step 0 | reported | reported |
| short circuit at bus 17, line 17-27 off, 12 points | trips at 12, 0 of them late; highest average 1.188 / 1.307 p.u.; out of step 0 | reported | reported |
| short circuit at bus 10, line 10-11 off, 12 points | trips at 12, 0 of them late; highest average 1.312 / 1.250 p.u.; out of step 0 | reported | reported |
| short circuit at bus 17, line 17-18 off, 12 points | trips at 12, 0 of them late; highest average 1.171 / 1.312 p.u.; out of step 0 | reported | reported |
| short circuit at bus 5, line 5-8 off, 12 points | trips at 12, 0 of them late; highest average 1.321 / 1.273 p.u.; out of step 0 | reported | reported |
| short circuit at bus 6, line 6-7 off, 12 points | trips at 12, 0 of them late; highest average 1.329 / 1.275 p.u.; out of step 0 | reported | reported |
| short circuit at bus 5, line 5-6 off, 12 points | trips at 12, 0 of them late; highest average 1.330 / 1.259 p.u.; out of step 0 | reported | reported |
| short circuit at bus 11, line 10-11 off, 12 points | trips at 12, 0 of them late; highest average 1.332 / 1.255 p.u.; out of step 0 | reported | reported |
| short circuit at bus 6, line 5-6 off, 12 points | trips at 12, 0 of them late; highest average 1.335 / 1.263 p.u.; out of step 0 | reported | reported |
| short circuit at bus 5, line 4-5 off, 12 points | trips at 12, 0 of them late; highest average 1.348 / 1.246 p.u.; out of step 0 | reported | reported |
| short circuit at bus 11, line 6-11 off, 12 points | trips at 12, 0 of them late; highest average 1.348 / 1.251 p.u.; out of step 0 | reported | reported |
| short circuit at bus 15, line 15-16 off, 12 points | trips at 12, 0 of them late; highest average 1.142 / 1.353 p.u.; out of step 0 | reported | reported |
| short circuit at bus 6, line 6-11 off, 12 points | trips at 12, 0 of them late; highest average 1.359 / 1.262 p.u.; out of step 0 | reported | reported |
| short circuit at bus 8, line 8-9 off, 12 points | trips at 12, 0 of them late; highest average 1.363 / 1.264 p.u.; out of step 0 | reported | reported |
| short circuit at bus 16, line 15-16 off, 12 points | trips at 12, 0 of them late; highest average 1.150 / 1.378 p.u.; out of step 0 | reported | reported |
| short circuit at bus 17, line 16-17 off, 12 points | trips at 12, 0 of them late; highest average 1.186 / 1.390 p.u.; out of step 0 | reported | reported |
| short circuit at bus 16, line 16-17 off, 12 points | trips at 12, 0 of them late; highest average 1.207 / 1.419 p.u.; out of step 0 | reported | reported |
| bus 25, line 2-25 off, all generators, 48 points | trips: plant 6 at 0, plant 16 at 0, of them late 0; highest average 1.116 / 1.124 p.u.; average between 1.15 and 1.25 at 0, above 1.18 at 0; largest angle change 24.6 to 40.7 deg, median 33.0; lowest 60.000 Hz; out of step 0 | reported | reported |
| bus 25, line 2-25 off, 35 and 36 off, 48 points | trips: plant 6 at 0, plant 16 at 0, of them late 0; highest average 1.138 / 1.170 p.u.; average between 1.15 and 1.25 at 24, above 1.18 at 0; largest angle change 31.5 to 60.2 deg, median 39.8; lowest 60.000 Hz; out of step 0 | reported | reported |
| bus 23, line 23-24 off, all generators, 48 points | trips: plant 6 at 0, plant 16 at 0, of them late 0; highest average 1.123 / 1.158 p.u.; average between 1.15 and 1.25 at 3, above 1.18 at 0; largest angle change 25.6 to 39.3 deg, median 33.0; lowest 59.935 Hz; out of step 0 | reported | reported |
| bus 23, line 23-24 off, 35 and 36 off, 48 points | trips: plant 6 at 0, plant 16 at 0, of them late 0; highest average 1.132 / 1.187 p.u.; average between 1.15 and 1.25 at 27, above 1.18 at 3; largest angle change 10.2 to 23.0 deg, median 15.4; lowest 60.000 Hz; out of step 0 | reported | reported |
| bus 29, line 26-29 off, all generators, 48 points | trips: plant 6 at 0, plant 16 at 0, of them late 0; highest average 1.147 / 1.163 p.u.; average between 1.15 and 1.25 at 4, above 1.18 at 0; largest angle change 25.1 to 46.8 deg, median 34.8; lowest 59.867 Hz; out of step 0 | reported | reported |
| bus 29, line 26-29 off, 35 and 36 off, 48 points | trips: plant 6 at 0, plant 16 at 12, of them late 12; highest average 1.167 / 1.200 p.u.; average between 1.15 and 1.25 at 22, above 1.18 at 4; largest angle change 36.1 to 132755.8 deg, median 49.6; lowest 58.909 Hz; out of step 2 | reported | reported |

## Dips on 96 points (reported)

| Case | Measured | Mark | Result |
|---|---|---|---|
| bus 6, 0.3 p.u. left, 0.10 s | trips at 77 of 96 points, 0 of them late (plant 6 at 77, plant 16 at 14); all generators Q 17 of 24, V 19 of 24; 35 and 36 off Q 17 of 24, V 24 of 24; highest average 1.276 / 1.225; close cases 96; a converter above 1.1 p.u. at 20 s at 0, of them without a trip 0 | reported | reported |
| bus 6, 0.3 p.u. left, 0.15 s | trips at 85 of 96 points, 0 of them late (plant 6 at 85, plant 16 at 19); all generators Q 20 of 24, V 24 of 24; 35 and 36 off Q 17 of 24, V 24 of 24; highest average 1.277 / 1.232; close cases 96; a converter above 1.1 p.u. at 20 s at 0, of them without a trip 0; protection on: the same first trips, both plants trip at 19, lowest 57.762 Hz, out of step 0 | reported | reported |
| bus 6, 0.3 p.u. left, 0.25 s | trips at 59 of 96 points, 0 of them late (plant 6 at 59, plant 16 at 21); all generators Q 17 of 24, V 17 of 24; 35 and 36 off Q 9 of 24, V 16 of 24; highest average 1.274 / 1.235; close cases 94; a converter above 1.1 p.u. at 20 s at 0, of them without a trip 0 | reported | reported |
| bus 6, 0.4 p.u. left, 0.10 s | trips at 14 of 96 points, 0 of them late (plant 6 at 14, plant 16 at 0); all generators Q 0 of 24, V 3 of 24; 35 and 36 off Q 0 of 24, V 11 of 24; highest average 1.222 / 1.193; close cases 89; a converter above 1.1 p.u. at 20 s at 0, of them without a trip 0 | reported | reported |
| bus 6, 0.4 p.u. left, 0.15 s | trips at 21 of 96 points, 0 of them late (plant 6 at 21, plant 16 at 1); all generators Q 3 of 24, V 5 of 24; 35 and 36 off Q 0 of 24, V 13 of 24; highest average 1.230 / 1.202; close cases 95; a converter above 1.1 p.u. at 20 s at 0, of them without a trip 0; protection on: the same first trips, both plants trip at 1, lowest 58.393 Hz, out of step 0 | reported | reported |
| bus 6, 0.4 p.u. left, 0.25 s | trips at 23 of 96 points, 0 of them late (plant 6 at 22, plant 16 at 16); all generators Q 4 of 24, V 11 of 24; 35 and 36 off Q 0 of 24, V 8 of 24; highest average 1.255 / 1.254; close cases 87; a converter above 1.1 p.u. at 20 s at 10, of them without a trip 0 | reported | reported |
| bus 6, 0.5 p.u. left, 0.10 s | trips at 8 of 96 points, 0 of them late (plant 6 at 1, plant 16 at 8); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 8 of 24; highest average 1.202 / 1.214; close cases 39; a converter above 1.1 p.u. at 20 s at 33, of them without a trip 25 | reported | reported |
| bus 6, 0.5 p.u. left, 0.15 s | trips at 30 of 96 points, 0 of them late (plant 6 at 18, plant 16 at 30); all generators Q 0 of 24, V 6 of 24; 35 and 36 off Q 0 of 24, V 24 of 24; highest average 1.226 / 1.266; close cases 63; a converter above 1.1 p.u. at 20 s at 40, of them without a trip 10; protection on: the same first trips, both plants trip at 5, lowest 57.784 Hz, out of step 0 | reported | reported |
| bus 6, 0.5 p.u. left, 0.25 s | trips at 43 of 96 points, 0 of them late (plant 6 at 15, plant 16 at 43); all generators Q 0 of 24, V 19 of 24; 35 and 36 off Q 0 of 24, V 24 of 24; highest average 1.226 / 1.280; close cases 70; a converter above 1.1 p.u. at 20 s at 48, of them without a trip 5 | reported | reported |
| bus 6, 0.6 p.u. left, 0.10 s | trips at 16 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 16); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 16 of 24; highest average 1.177 / 1.214; close cases 38; a converter above 1.1 p.u. at 20 s at 48, of them without a trip 32 | reported | reported |
| bus 6, 0.6 p.u. left, 0.15 s | trips at 24 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 24); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 24 of 24; highest average 1.190 / 1.242; close cases 48; a converter above 1.1 p.u. at 20 s at 48, of them without a trip 24; protection on: the same first trips, both plants trip at 0, lowest 58.884 Hz, out of step 0 | reported | reported |
| bus 6, 0.6 p.u. left, 0.25 s | trips at 24 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 24); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 24 of 24; highest average 1.185 / 1.246; close cases 55; a converter above 1.1 p.u. at 20 s at 38, of them without a trip 14 | reported | reported |
| bus 6, 0.7 p.u. left, 0.10 s | trips at 0 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 0); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 0 of 24; highest average 1.144 / 1.179; close cases 24; a converter above 1.1 p.u. at 20 s at 28, of them without a trip 28 | reported | reported |
| bus 6, 0.7 p.u. left, 0.15 s | trips at 1 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 1); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 1 of 24; highest average 1.155 / 1.203; close cases 32; a converter above 1.1 p.u. at 20 s at 31, of them without a trip 30; protection on: the same first trips, both plants trip at 0, lowest 58.883 Hz, out of step 0 | reported | reported |
| bus 6, 0.7 p.u. left, 0.25 s | trips at 1 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 1); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 1 of 24; highest average 1.159 / 1.204; close cases 28; a converter above 1.1 p.u. at 20 s at 24, of them without a trip 23 | reported | reported |
| bus 6, 0.8 p.u. left, 0.10 s | trips at 0 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 0); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 0 of 24; highest average 1.118 / 1.145; close cases 0; a converter above 1.1 p.u. at 20 s at 24, of them without a trip 24 | reported | reported |
| bus 6, 0.8 p.u. left, 0.15 s | trips at 0 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 0); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 0 of 24; highest average 1.171 / 1.172; close cases 12; a converter above 1.1 p.u. at 20 s at 25, of them without a trip 25; protection on: the same first trips, both plants trip at 0, lowest 59.814 Hz, out of step 0 | reported | reported |
| bus 6, 0.8 p.u. left, 0.25 s | trips at 13 of 96 points, 0 of them late (plant 6 at 13, plant 16 at 0); all generators Q 0 of 24, V 1 of 24; 35 and 36 off Q 0 of 24, V 12 of 24; highest average 1.233 / 1.193; close cases 17; a converter above 1.1 p.u. at 20 s at 28, of them without a trip 15 | reported | reported |
| bus 16, 0.3 p.u. left, 0.10 s | trips at 60 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 60); all generators Q 12 of 24, V 3 of 24; 35 and 36 off Q 21 of 24, V 24 of 24; highest average 1.181 / 1.287; close cases 95; a converter above 1.1 p.u. at 20 s at 0, of them without a trip 0 | reported | reported |
| bus 16, 0.3 p.u. left, 0.15 s | trips at 75 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 75); all generators Q 17 of 24, V 13 of 24; 35 and 36 off Q 21 of 24, V 24 of 24; highest average 1.190 / 1.297; close cases 94; a converter above 1.1 p.u. at 20 s at 0, of them without a trip 0; protection on: the same first trips, both plants trip at 0, lowest 58.884 Hz, out of step 0 | reported | reported |
| bus 16, 0.3 p.u. left, 0.25 s | trips at 81 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 81); all generators Q 20 of 24, V 16 of 24; 35 and 36 off Q 21 of 24, V 24 of 24; highest average 1.195 / 1.304; close cases 95; a converter above 1.1 p.u. at 20 s at 0, of them without a trip 0 | reported | reported |
| bus 16, 0.4 p.u. left, 0.10 s | trips at 27 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 27); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 3 of 24, V 24 of 24; highest average 1.158 / 1.243; close cases 90; a converter above 1.1 p.u. at 20 s at 0, of them without a trip 0 | reported | reported |
| bus 16, 0.4 p.u. left, 0.15 s | trips at 35 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 35); all generators Q 4 of 24, V 0 of 24; 35 and 36 off Q 7 of 24, V 24 of 24; highest average 1.168 / 1.253; close cases 96; a converter above 1.1 p.u. at 20 s at 0, of them without a trip 0; protection on: the same first trips, both plants trip at 0, lowest 58.884 Hz, out of step 0 | reported | reported |
| bus 16, 0.4 p.u. left, 0.25 s | trips at 48 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 48); all generators Q 10 of 24, V 2 of 24; 35 and 36 off Q 12 of 24, V 24 of 24; highest average 1.180 / 1.267; close cases 96; a converter above 1.1 p.u. at 20 s at 0, of them without a trip 0 | reported | reported |
| bus 16, 0.5 p.u. left, 0.10 s | trips at 1 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 1); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 1 of 24; highest average 1.140 / 1.204; close cases 41; a converter above 1.1 p.u. at 20 s at 0, of them without a trip 0 | reported | reported |
| bus 16, 0.5 p.u. left, 0.15 s | trips at 12 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 12); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 12 of 24; highest average 1.186 / 1.230; close cases 77; a converter above 1.1 p.u. at 20 s at 4, of them without a trip 1; protection on: the same first trips, both plants trip at 0, lowest 58.884 Hz, out of step 0 | reported | reported |
| bus 16, 0.5 p.u. left, 0.25 s | trips at 29 of 96 points, 0 of them late (plant 6 at 17, plant 16 at 29); all generators Q 3 of 24, V 3 of 24; 35 and 36 off Q 2 of 24, V 21 of 24; highest average 1.267 / 1.276; close cases 87; a converter above 1.1 p.u. at 20 s at 18, of them without a trip 0 | reported | reported |
| bus 16, 0.6 p.u. left, 0.10 s | trips at 1 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 1); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 1 of 24; highest average 1.191 / 1.201; close cases 33; a converter above 1.1 p.u. at 20 s at 42, of them without a trip 41 | reported | reported |
| bus 16, 0.6 p.u. left, 0.15 s | trips at 26 of 96 points, 0 of them late (plant 6 at 25, plant 16 at 18); all generators Q 0 of 24, V 6 of 24; 35 and 36 off Q 0 of 24, V 20 of 24; highest average 1.225 / 1.225; close cases 57; a converter above 1.1 p.u. at 20 s at 48, of them without a trip 22; protection on: the same first trips, both plants trip at 17, lowest 57.761 Hz, out of step 0 | reported | reported |
| bus 16, 0.6 p.u. left, 0.25 s | trips at 39 of 96 points, 0 of them late (plant 6 at 37, plant 16 at 31); all generators Q 0 of 24, V 15 of 24; 35 and 36 off Q 0 of 24, V 24 of 24; highest average 1.226 / 1.239; close cases 87; a converter above 1.1 p.u. at 20 s at 48, of them without a trip 9 | reported | reported |
| bus 16, 0.7 p.u. left, 0.10 s | trips at 0 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 0); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 0 of 24; highest average 1.163 / 1.170; close cases 23; a converter above 1.1 p.u. at 20 s at 48, of them without a trip 48 | reported | reported |
| bus 16, 0.7 p.u. left, 0.15 s | trips at 0 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 0); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 0 of 24; highest average 1.191 / 1.192; close cases 48; a converter above 1.1 p.u. at 20 s at 48, of them without a trip 48; protection on: the same first trips, both plants trip at 0, lowest 59.853 Hz, out of step 0 | reported | reported |
| bus 16, 0.7 p.u. left, 0.25 s | trips at 0 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 0); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 0 of 24; highest average 1.181 / 1.200; close cases 63; a converter above 1.1 p.u. at 20 s at 18, of them without a trip 18 | reported | reported |
| bus 16, 0.8 p.u. left, 0.10 s | trips at 11 of 96 points, 11 of them late (plant 6 at 0, plant 16 at 11); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 11 of 24; highest average 1.156 / 1.196; close cases 24; a converter above 1.1 p.u. at 20 s at 30, of them without a trip 19 | reported | reported |
| bus 16, 0.8 p.u. left, 0.15 s | trips at 24 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 24); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 24 of 24; highest average 1.182 / 1.241; close cases 24; a converter above 1.1 p.u. at 20 s at 29, of them without a trip 5; protection on: the same first trips, both plants trip at 0, lowest 58.883 Hz, out of step 0 | reported | reported |
| bus 16, 0.8 p.u. left, 0.25 s | trips at 24 of 96 points, 0 of them late (plant 6 at 0, plant 16 at 24); all generators Q 0 of 24, V 0 of 24; 35 and 36 off Q 0 of 24, V 24 of 24; highest average 1.155 / 1.248; close cases 37; a converter above 1.1 p.u. at 20 s at 25, of them without a trip 1 | reported | reported |
| whole range 0.3 to 0.8 p.u., 0.10 to 0.25 s, 3456 dips | trips: all 27.0 %, Q 14.9 %, V, all generators 18.9 %, V, 35 and 36 off 59.3 %; late trips: all 0.3 %, Q 0.0 %, V, all generators 0.0 %, V, 35 and 36 off 1.3 %; trip or within 0.02 p.u. of one: all 43.4 %, Q 25.6 %, V, all generators 36.6 %, V, 35 and 36 off 85.8 %; converter above 1.1 p.u. at 20 s: all 22.7 %, Q 0.0 %, V, all generators 31.8 %, V, 35 and 36 off 58.8 %; out of step: 0 | reported | reported |
| whole range 0.5 to 0.8 p.u., 0.10 to 0.25 s, 2304 dips | trips: all 14.2 %, Q 0.4 %, V, all generators 8.7 %, V, 35 and 36 off 47.2 %; late trips: all 0.5 %, Q 0.0 %, V, all generators 0.0 %, V, 35 and 36 off 1.9 %; trip or within 0.02 p.u. of one: all 27.1 %, Q 2.7 %, V, all generators 21.7 %, V, 35 and 36 off 81.2 %; converter above 1.1 p.u. at 20 s: all 33.6 %, Q 0.0 %, V, all generators 46.0 %, V, 35 and 36 off 88.2 %; out of step: 0 | reported | reported |
| whole range 0.5 to 0.8 p.u., 0.10 to 0.15 s, 1536 dips | trips: all 10.0 %, Q 0.0 %, V, all generators 3.1 %, V, 35 and 36 off 37.0 %; late trips: all 0.7 %, Q 0.0 %, V, all generators 0.0 %, V, 35 and 36 off 2.9 %; trip or within 0.02 p.u. of one: all 24.0 %, Q 0.8 %, V, all generators 14.8 %, V, 35 and 36 off 79.4 %; converter above 1.1 p.u. at 20 s: all 34.2 %, Q 0.0 %, V, all generators 48.7 %, V, 35 and 36 off 88.3 %; out of step: 0 | reported | reported |
| whole range 0.6 to 0.8 p.u., 0.10 to 0.15 s, 1152 dips | trips: all 8.9 %, Q 0.0 %, V, all generators 2.1 %, V, 35 and 36 off 33.7 %; late trips: all 1.0 %, Q 0.0 %, V, all generators 0.0 %, V, 35 and 36 off 3.8 %; trip or within 0.02 p.u. of one: all 22.1 %, Q 0.0 %, V, all generators 14.2 %, V, 35 and 36 off 74.3 %; converter above 1.1 p.u. at 20 s: all 39.0 %, Q 0.0 %, V, all generators 55.9 %, V, 35 and 36 off 100.0 %; out of step: 0 | reported | reported |
| whole range 0.7 to 0.8 p.u., 0.10 to 0.15 s, 768 dips | trips: all 4.7 %, Q 0.0 %, V, all generators 0.0 %, V, 35 and 36 off 18.8 %; late trips: all 1.4 %, Q 0.0 %, V, all generators 0.0 %, V, 35 and 36 off 5.7 %; trip or within 0.02 p.u. of one: all 17.1 %, Q 0.0 %, V, all generators 3.1 %, V, 35 and 36 off 65.1 %; converter above 1.1 p.u. at 20 s: all 34.2 %, Q 0.0 %, V, all generators 37.0 %, V, 35 and 36 off 100.0 %; out of step: 0 | reported | reported |
| cause, the model: bus 16, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 11 of 24 points; highest average there 1.199 p.u.; voltage that the controls measure at the end of the dip 0.700 p.u.; reactive current command of the slow control +0.10 before, +0.13 at the end of the dip (medians) | reported | reported |
| cause, the model: bus 16, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.178 p.u.; voltage that the controls measure at the end of the dip 0.860 p.u.; reactive current command of the slow control +0.10 before, +0.15 at the end of the dip (medians) | reported | reported |
| cause, the model: bus 16, 0.8 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.234 p.u.; voltage that the controls measure at the end of the dip 1.019 p.u.; reactive current command of the slow control +0.10 before, +0.60 at the end of the dip (medians) | reported | reported |
| cause, the model: bus 6, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.204 p.u.; voltage that the controls measure at the end of the dip 0.681 p.u.; reactive current command of the slow control +0.03 before, +0.05 at the end of the dip (medians) | reported | reported |
| cause, the model: bus 6, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 1 of 24 points; highest average there 1.141 p.u.; voltage that the controls measure at the end of the dip 0.828 p.u.; reactive current command of the slow control +0.03 before, +0.06 at the end of the dip (medians) | reported | reported |
| cause, the model: bus 6, 0.8 p.u. left, 0.25 s, mode V, 35 and 36 off | trips at 12 of 24 points; highest average there 1.201 p.u.; voltage that the controls measure at the end of the dip 0.993 p.u.; reactive current command of the slow control +0.03 before, +0.50 at the end of the dip (medians) | reported | reported |
| cause, the model: bus 6, 0.3 p.u. left, 0.15 s, mode Q, 35 and 36 off | trips at 17 of 24 points; highest average there 1.214 p.u.; voltage that the controls measure at the end of the dip 0.505 p.u.; reactive current command of the slow control +0.01 before, +0.01 at the end of the dip (medians) | reported | reported |
| cause, the model: bus 16, 0.3 p.u. left, 0.15 s, mode Q, 35 and 36 off | trips at 21 of 24 points; highest average there 1.225 p.u.; voltage that the controls measure at the end of the dip 0.508 p.u.; reactive current command of the slow control +0.03 before, +0.03 at the end of the dip (medians) | reported | reported |
| cause, the model: bus 6, 0.3 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.243 p.u.; voltage that the controls measure at the end of the dip 0.530 p.u.; reactive current command of the slow control +0.03 before, +0.04 at the end of the dip (medians) | reported | reported |
| cause, the model: bus 16, 0.3 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.274 p.u.; voltage that the controls measure at the end of the dip 0.558 p.u.; reactive current command of the slow control +0.10 before, +0.13 at the end of the dip (medians) | reported | reported |
| cause, voltage control frozen earlier (below 0.98 instead of 0.9 p.u.): bus 16, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 1 of 24 points; highest average there 1.189 p.u.; voltage that the controls measure at the end of the dip 0.693 p.u.; reactive current command of the slow control +0.10 before, +0.11 at the end of the dip (medians) | reported | reported |
| cause, voltage control frozen earlier (below 0.98 instead of 0.9 p.u.): bus 16, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.132 p.u.; voltage that the controls measure at the end of the dip 0.834 p.u.; reactive current command of the slow control +0.10 before, +0.11 at the end of the dip (medians) | reported | reported |
| cause, voltage control frozen earlier (below 0.98 instead of 0.9 p.u.): bus 16, 0.8 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.116 p.u.; voltage that the controls measure at the end of the dip 0.902 p.u.; reactive current command of the slow control +0.10 before, +0.12 at the end of the dip (medians) | reported | reported |
| cause, voltage control frozen earlier (below 0.98 instead of 0.9 p.u.): bus 6, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.156 p.u.; voltage that the controls measure at the end of the dip 0.666 p.u.; reactive current command of the slow control +0.03 before, +0.03 at the end of the dip (medians) | reported | reported |
| cause, voltage control frozen earlier (below 0.98 instead of 0.9 p.u.): bus 6, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.106 p.u.; voltage that the controls measure at the end of the dip 0.806 p.u.; reactive current command of the slow control +0.03 before, +0.03 at the end of the dip (medians) | reported | reported |
| cause, voltage control frozen earlier (below 0.98 instead of 0.9 p.u.): bus 6, 0.8 p.u. left, 0.25 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.103 p.u.; voltage that the controls measure at the end of the dip 0.889 p.u.; reactive current command of the slow control +0.03 before, +0.04 at the end of the dip (medians) | reported | reported |
| cause, voltage control never frozen: bus 16, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.384 p.u.; voltage that the controls measure at the end of the dip 0.848 p.u.; reactive current command of the slow control +0.10 before, +1.11 at the end of the dip (medians) | reported | reported |
| cause, voltage control never frozen: bus 16, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.331 p.u.; voltage that the controls measure at the end of the dip 1.035 p.u.; reactive current command of the slow control +0.10 before, +0.92 at the end of the dip (medians) | reported | reported |
| cause, voltage control never frozen: bus 16, 0.8 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.245 p.u.; voltage that the controls measure at the end of the dip 1.060 p.u.; reactive current command of the slow control +0.10 before, +0.68 at the end of the dip (medians) | reported | reported |
| cause, voltage control never frozen: bus 6, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.399 p.u.; voltage that the controls measure at the end of the dip 0.872 p.u.; reactive current command of the slow control +0.03 before, +1.10 at the end of the dip (medians) | reported | reported |
| cause, voltage control never frozen: bus 6, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.299 p.u.; voltage that the controls measure at the end of the dip 1.006 p.u.; reactive current command of the slow control +0.03 before, +0.86 at the end of the dip (medians) | reported | reported |
| cause, voltage control never frozen: bus 6, 0.8 p.u. left, 0.25 s, mode V, 35 and 36 off | trips at 22 of 24 points; highest average there 1.212 p.u.; voltage that the controls measure at the end of the dip 1.054 p.u.; reactive current command of the slow control +0.03 before, +0.57 at the end of the dip (medians) | reported | reported |
| cause, no extra reactive current in a dip: bus 16, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.096 p.u.; voltage that the controls measure at the end of the dip 0.450 p.u.; reactive current command of the slow control +0.10 before, +0.13 at the end of the dip (medians) | reported | reported |
| cause, no extra reactive current in a dip: bus 16, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.147 p.u.; voltage that the controls measure at the end of the dip 0.762 p.u.; reactive current command of the slow control +0.10 before, +0.15 at the end of the dip (medians) | reported | reported |
| cause, no extra reactive current in a dip: bus 16, 0.8 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.145 p.u.; voltage that the controls measure at the end of the dip 0.896 p.u.; reactive current command of the slow control +0.10 before, +0.22 at the end of the dip (medians) | reported | reported |
| cause, no extra reactive current in a dip: bus 6, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.054 p.u.; voltage that the controls measure at the end of the dip 0.429 p.u.; reactive current command of the slow control +0.03 before, +0.05 at the end of the dip (medians) | reported | reported |
| cause, no extra reactive current in a dip: bus 6, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 1 of 24 points; highest average there 1.107 p.u.; voltage that the controls measure at the end of the dip 0.733 p.u.; reactive current command of the slow control +0.03 before, +0.06 at the end of the dip (medians) | reported | reported |
| cause, no extra reactive current in a dip: bus 6, 0.8 p.u. left, 0.25 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.103 p.u.; voltage that the controls measure at the end of the dip 0.867 p.u.; reactive current command of the slow control +0.03 before, +0.10 at the end of the dip (medians) | reported | reported |
| cause, no extra reactive current in a dip: bus 6, 0.3 p.u. left, 0.15 s, mode Q, 35 and 36 off | trips at 0 of 24 points; highest average there 1.029 p.u.; voltage that the controls measure at the end of the dip 0.077 p.u.; reactive current command of the slow control +0.01 before, +0.01 at the end of the dip (medians) | reported | reported |
| cause, no extra reactive current in a dip: bus 16, 0.3 p.u. left, 0.15 s, mode Q, 35 and 36 off | trips at 0 of 24 points; highest average there 1.061 p.u.; voltage that the controls measure at the end of the dip 0.081 p.u.; reactive current command of the slow control +0.03 before, +0.03 at the end of the dip (medians) | reported | reported |
| cause, no extra reactive current in a dip: bus 6, 0.3 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.051 p.u.; voltage that the controls measure at the end of the dip 0.116 p.u.; reactive current command of the slow control +0.03 before, +0.04 at the end of the dip (medians) | reported | reported |
| cause, no extra reactive current in a dip: bus 16, 0.3 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.102 p.u.; voltage that the controls measure at the end of the dip 0.139 p.u.; reactive current command of the slow control +0.10 before, +0.13 at the end of the dip (medians) | reported | reported |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 16, 0.8 p.u. left, 0.10 s, step 2.5 ms | trips right after the dip at 0, later at 11 of 24 points (from 9.9 to 18.6 s); at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.187); reactive current command of the slow control of plant 16 +0.10 before, +0.46 at 20 s (medians) | reported | reported |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 16, 0.8 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 24, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.216); reactive current command of the slow control of plant 16 +0.10 before, +0.61 at 20 s (medians) | reported | reported |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 6, 0.8 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 0, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.167); reactive current command of the slow control of plant 16 +0.10 before, +0.31 at 20 s (medians) | reported | reported |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 16, 0.7 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 0, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.163); reactive current command of the slow control of plant 16 +0.10 before, +0.07 at 20 s (medians) | reported | reported |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 16, 0.6 p.u. left, 0.10 s, step 2.5 ms | trips right after the dip at 1, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.174); reactive current command of the slow control of plant 16 +0.10 before, +0.06 at 20 s (medians) | reported | reported |
| late trips, not frozen above 1.1 p.u.: bus 16, 0.8 p.u. left, 0.10 s, step 2.5 ms | trips right after the dip at 0, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) | reported | reported |
| late trips, not frozen above 1.1 p.u.: bus 16, 0.8 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 24, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) | reported | reported |
| late trips, not frozen above 1.1 p.u.: bus 6, 0.8 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 0, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) | reported | reported |
| late trips, not frozen above 1.1 p.u.: bus 16, 0.7 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 0, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) | reported | reported |
| late trips, not frozen above 1.1 p.u.: bus 16, 0.6 p.u. left, 0.10 s, step 2.5 ms | trips right after the dip at 1, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) | reported | reported |
| late trips, frozen below 0.8 and above 1.2 p.u. (default values of REEC_B in ANDES): bus 16, 0.8 p.u. left, 0.10 s, step 2.5 ms | trips right after the dip at 24, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 1 points (highest 1.210); reactive current command of the slow control of plant 16 +0.10 before, +0.11 at 20 s (medians) | reported | reported |
| late trips, frozen below 0.8 and above 1.2 p.u. (default values of REEC_B in ANDES): bus 16, 0.8 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 24, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 14 points (highest 1.222); reactive current command of the slow control of plant 16 +0.10 before, +0.63 at 20 s (medians) | reported | reported |
| late trips, frozen below 0.8 and above 1.2 p.u. (default values of REEC_B in ANDES): bus 6, 0.8 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 24, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) | reported | reported |
| late trips, frozen below 0.8 and above 1.2 p.u. (default values of REEC_B in ANDES): bus 16, 0.7 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 24, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.274); reactive current command of the slow control of plant 16 +0.10 before, +0.90 at 20 s (medians) | reported | reported |
| late trips, frozen below 0.8 and above 1.2 p.u. (default values of REEC_B in ANDES): bus 16, 0.6 p.u. left, 0.10 s, step 2.5 ms | trips right after the dip at 21, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) | reported | reported |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 16, 0.8 p.u. left, 0.10 s, step 2 ms | trips right after the dip at 0, later at 10 of 24 points (from 9.9 to 18.1 s); at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.187); reactive current command of the slow control of plant 16 +0.10 before, +0.46 at 20 s (medians) | reported | reported |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 16, 0.8 p.u. left, 0.10 s, step 5 ms | trips right after the dip at 0, later at 10 of 24 points (from 9.9 to 18.9 s); at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.185); reactive current command of the slow control of plant 16 +0.10 before, +0.46 at 20 s (medians) | reported | reported |

## Side runs (reported)

| Case | Measured | Mark | Result |
|---|---|---|---|
| standard: T09_Q_dip16 | largest angle change 11.74 deg, lowest 60.000, highest 60.048 Hz, out of step None, trips - / -, highest average 1.115 / 1.178 p.u. | reported | reported |
| standard: T09_Q_short26 | largest angle change 17.41 deg, lowest 60.000, highest 60.051 Hz, out of step None, trips - / -, highest average 1.073 / 1.107 p.u. | reported | reported |
| standard: S09_Q_dip16 | largest angle change 14.32 deg, lowest 60.000, highest 60.055 Hz, out of step None, trips - / -, highest average 1.116 / 1.181 p.u. | reported | reported |
| standard: S09_Q_short26 | largest angle change 26.22 deg, lowest 60.000, highest 60.066 Hz, out of step None, trips - / -, highest average 1.087 / 1.125 p.u. | reported | reported |
| return 1 p.u. per second: T09_Q_dip16 | largest angle change 11.29 deg, lowest 60.000, highest 60.042 Hz, out of step None, trips - / -, highest average 1.117 / 1.180 p.u. | reported | reported |
| return 1 p.u. per second: T09_Q_short26 | largest angle change 17.38 deg, lowest 60.000, highest 60.045 Hz, out of step None, trips - / -, highest average 1.082 / 1.111 p.u. | reported | reported |
| return 1 p.u. per second: S09_Q_dip16 | largest angle change 13.80 deg, lowest 60.000, highest 60.048 Hz, out of step None, trips - / -, highest average 1.117 / 1.180 p.u. | reported | reported |
| return 1 p.u. per second: S09_Q_short26 | largest angle change 26.14 deg, lowest 60.000, highest 60.060 Hz, out of step None, trips - / -, highest average 1.095 / 1.129 p.u. | reported | reported |
| loads are impedances below 0.5 p.u.: T09_Q_dip16 | largest angle change 11.74 deg, lowest 60.000, highest 60.048 Hz, out of step None, trips - / -, highest average 1.115 / 1.178 p.u. | reported | reported |
| loads are impedances below 0.5 p.u.: T09_Q_short26 | largest angle change 19.52 deg, lowest 60.000, highest 60.053 Hz, out of step None, trips - / -, highest average 1.072 / 1.106 p.u. | reported | reported |
| loads are impedances below 0.5 p.u.: S09_Q_dip16 | largest angle change 14.35 deg, lowest 60.000, highest 60.055 Hz, out of step None, trips - / -, highest average 1.116 / 1.181 p.u. | reported | reported |
| loads are impedances below 0.5 p.u.: S09_Q_short26 | largest angle change 28.34 deg, lowest 60.000, highest 60.069 Hz, out of step None, trips - / -, highest average 1.086 / 1.123 p.u. | reported | reported |
| loads are impedances below 0.7 p.u.: T09_Q_dip16 | largest angle change 13.53 deg, lowest 60.000, highest 60.056 Hz, out of step None, trips - / -, highest average 1.114 / 1.177 p.u. | reported | reported |
| loads are impedances below 0.7 p.u.: T09_Q_short26 | largest angle change 20.60 deg, lowest 60.000, highest 60.055 Hz, out of step None, trips - / -, highest average 1.071 / 1.105 p.u. | reported | reported |
| loads are impedances below 0.7 p.u.: S09_Q_dip16 | largest angle change 17.11 deg, lowest 60.000, highest 60.068 Hz, out of step None, trips - / -, highest average 1.114 / 1.179 p.u. | reported | reported |
| loads are impedances below 0.7 p.u.: S09_Q_short26 | largest angle change 29.51 deg, lowest 60.000, highest 60.076 Hz, out of step None, trips - / -, highest average 1.081 / 1.115 p.u. | reported | reported |
| collector value of the source taken on 100 MVA instead of the plant rating: T09_Q_dip16 | largest angle change 11.83 deg, lowest 59.933, highest 60.047 Hz, out of step None, trips - / -, highest average 1.097 / 1.153 p.u. | reported | reported |
| collector value of the source taken on 100 MVA instead of the plant rating: T09_Q_short26 | largest angle change 17.37 deg, lowest 59.946, highest 60.045 Hz, out of step None, trips - / -, highest average 1.074 / 1.095 p.u. | reported | reported |
| collector value of the source taken on 100 MVA instead of the plant rating: S09_Q_dip16 | largest angle change 14.40 deg, lowest 59.910, highest 60.053 Hz, out of step None, trips - / -, highest average 1.097 / 1.151 p.u. | reported | reported |
| collector value of the source taken on 100 MVA instead of the plant rating: S09_Q_short26 | largest angle change 26.00 deg, lowest 59.930, highest 60.053 Hz, out of step None, trips - / -, highest average 1.072 / 1.104 p.u. | reported | reported |
| standard: T09_Q_loss400 | lowest 59.6477 Hz, largest angle change 9.49 deg | reported | reported |
| standard: S09_Q_loss400 | lowest 59.6012 Hz, largest angle change 9.15 deg | reported | reported |
| temporary droop 0.42 (rule on the 1,200 MVA of the plant): T09_Q_loss400 | lowest 59.6454 Hz, largest angle change 9.57 deg | reported | reported |
| temporary droop 0.42 (rule on the 1,200 MVA of the plant): S09_Q_loss400 | lowest 59.5979 Hz, largest angle change 9.24 deg | reported | reported |
| temporary droop 0.46 (average of the source): T09_Q_loss400 | lowest 59.6443 Hz, largest angle change 9.61 deg | reported | reported |
| temporary droop 0.46 (average of the source): S09_Q_loss400 | lowest 59.5964 Hz, largest angle change 9.28 deg | reported | reported |
| true average (the model): T09_Q_short26 | largest angle change 17.41 deg, lowest 60.000, highest 60.051 Hz, out of step None, trips - / -, highest average 1.073 / 1.107 p.u. | reported | reported |
| true average (the model): T09_V_short26 | largest angle change 17.17 deg, lowest 60.000, highest 60.047 Hz, out of step None, trips - / -, highest average 1.088 / 1.106 p.u. | reported | reported |
| true average (the model): S09_Q_short26 | largest angle change 26.22 deg, lowest 60.000, highest 60.066 Hz, out of step None, trips - / -, highest average 1.087 / 1.125 p.u. | reported | reported |
| true average (the model): S09_V_short26 | largest angle change 25.96 deg, lowest 60.000, highest 60.055 Hz, out of step None, trips - / -, highest average 1.108 / 1.154 p.u. | reported | reported |
| true average (the model): T09_Q_dip16 | largest angle change 11.74 deg, lowest 60.000, highest 60.048 Hz, out of step None, trips - / -, highest average 1.115 / 1.178 p.u. | reported | reported |
| true average (the model): T09_V_dip16 | largest angle change 11.38 deg, lowest 60.000, highest 60.047 Hz, out of step None, trips - / -, highest average 1.128 / 1.174 p.u. | reported | reported |
| true average (the model): S09_Q_dip16 | largest angle change 14.32 deg, lowest 60.000, highest 60.055 Hz, out of step None, trips - / -, highest average 1.116 / 1.181 p.u. | reported | reported |
| true average (the model): S09_V_dip16 | largest angle change 46.26 deg, lowest 58.883, highest 60.051 Hz, out of step None, trips - / 1.1680 s, highest average 1.141 / 1.209 p.u. | reported | reported |
| true average (the model): T09_Q_short16 | largest angle change 44.63 deg, lowest 59.015, highest 60.048 Hz, out of step None, trips - / 1.1160 s, highest average 1.166 / 1.287 p.u. | reported | reported |
| true average (the model): T09_V_short16 | largest angle change 42.92 deg, lowest 58.966, highest 60.047 Hz, out of step None, trips - / 1.1160 s, highest average 1.174 / 1.287 p.u. | reported | reported |
| true average (the model): S09_Q_short16 | largest angle change 72.84 deg, lowest 58.944, highest 60.057 Hz, out of step None, trips - / 1.1160 s, highest average 1.180 / 1.352 p.u. | reported | reported |
| true average (the model): S09_V_short16 | largest angle change 71.54 deg, lowest 58.904, highest 60.057 Hz, out of step None, trips - / 1.1140 s, highest average 1.175 / 1.322 p.u. | reported | reported |
| old lag (comparison): T09_Q_short26 | largest angle change 17.41 deg, lowest 60.000, highest 60.051 Hz, out of step None, trips - / -, highest average 1.054 / 1.066 p.u. | reported | reported |
| old lag (comparison): T09_V_short26 | largest angle change 17.17 deg, lowest 60.000, highest 60.047 Hz, out of step None, trips - / -, highest average 1.073 / 1.072 p.u. | reported | reported |
| old lag (comparison): S09_Q_short26 | largest angle change 26.22 deg, lowest 60.000, highest 60.066 Hz, out of step None, trips - / -, highest average 1.051 / 1.046 p.u. | reported | reported |
| old lag (comparison): S09_V_short26 | largest angle change 25.96 deg, lowest 60.000, highest 60.055 Hz, out of step None, trips - / -, highest average 1.073 / 1.083 p.u. | reported | reported |
| old lag (comparison): T09_Q_dip16 | largest angle change 11.74 deg, lowest 60.000, highest 60.048 Hz, out of step None, trips - / -, highest average 1.073 / 1.095 p.u. | reported | reported |
| old lag (comparison): T09_V_dip16 | largest angle change 11.38 deg, lowest 60.000, highest 60.047 Hz, out of step None, trips - / -, highest average 1.094 / 1.098 p.u. | reported | reported |
| old lag (comparison): S09_Q_dip16 | largest angle change 14.32 deg, lowest 60.000, highest 60.055 Hz, out of step None, trips - / -, highest average 1.071 / 1.087 p.u. | reported | reported |
| old lag (comparison): S09_V_dip16 | largest angle change 13.47 deg, lowest 60.000, highest 60.051 Hz, out of step None, trips - / -, highest average 1.101 / 1.117 p.u. | reported | reported |
| old lag (comparison): T09_Q_short16 | largest angle change 41.16 deg, lowest 60.000, highest 60.060 Hz, out of step None, trips - / -, highest average 1.084 / 1.129 p.u. | reported | reported |
| old lag (comparison): T09_V_short16 | largest angle change 41.10 deg, lowest 60.000, highest 60.047 Hz, out of step None, trips - / -, highest average 1.093 / 1.124 p.u. | reported | reported |
| old lag (comparison): S09_Q_short16 | largest angle change 22.18 deg, lowest 60.000, highest 60.057 Hz, out of step None, trips - / -, highest average 1.087 / 1.142 p.u. | reported | reported |
| old lag (comparison): S09_V_short16 | largest angle change 20.38 deg, lowest 60.000, highest 60.057 Hz, out of step None, trips - / -, highest average 1.101 / 1.161 p.u. | reported | reported |
| voltage after the event: T09 short26, plant 6 | converters: peak 1.10 p.u., 0 ms above 1.2, 0 ms above 1.3; 345 kV bus: peak 1.08, 0 ms above 1.2; the protection reads: average 1.073, 0 ms above 1.2; old lag 1.047 | reported | reported |
| voltage after the event: T09 short26, plant 16 | converters: peak 1.17 p.u., 0 ms above 1.2, 0 ms above 1.3; 345 kV bus: peak 1.11, 0 ms above 1.2; the protection reads: average 1.108, 0 ms above 1.2; old lag 1.063 | reported | reported |
| voltage after the event: S09 short26, plant 6 | converters: peak 1.12 p.u., 0 ms above 1.2, 0 ms above 1.3; 345 kV bus: peak 1.09, 0 ms above 1.2; the protection reads: average 1.088, 0 ms above 1.2; old lag 1.039 | reported | reported |
| voltage after the event: S09 short26, plant 16 | converters: peak 1.21 p.u., 9 ms above 1.2, 0 ms above 1.3; 345 kV bus: peak 1.14, 0 ms above 1.2; the protection reads: average 1.126, 0 ms above 1.2; old lag 1.041 | reported | reported |
| voltage after the event: T09 short16, plant 6 | converters: peak 1.25 p.u., 19 ms above 1.2, 0 ms above 1.3; 345 kV bus: peak 1.19, 0 ms above 1.2; the protection reads: average 1.176, 0 ms above 1.2; old lag 1.079 | reported | reported |
| voltage after the event: T09 short16, plant 16 | converters: peak 1.51 p.u., 45 ms above 1.2, 28 ms above 1.3; 345 kV bus: peak 1.33, 29 ms above 1.2; the protection reads: average 1.315, 22 ms above 1.2; old lag 1.118 | reported | reported |
| voltage after the event: S09 short16, plant 6 | converters: peak 1.27 p.u., 20 ms above 1.2, 0 ms above 1.3; 345 kV bus: peak 1.21, 8 ms above 1.2; the protection reads: average 1.197, 0 ms above 1.2; old lag 1.081 | reported | reported |
| voltage after the event: S09 short16, plant 16 | converters: peak 1.60 p.u., 42 ms above 1.2, 29 ms above 1.3; 345 kV bus: peak 1.43, 30 ms above 1.2; the protection reads: average 1.400, 24 ms above 1.2; old lag 1.126 | reported | reported |

## Computing time (reported)

| Case | Measured | Mark | Result |
|---|---|---|---|
| 3 runs of 20 s together, one process, step 2 ms | 37.1 s | reported | reported |
| 20 s run alone, step 2 ms | 31.9 s | reported | reported |
| batches of 64, four processes, step 2 ms, whole 20 s | 4.32 s per run in one process; 3330 runs per hour | reported | reported |
| 3 runs of 20 s together, one process, step 2.5 ms | 30.9 s | reported | reported |
| 20 s run alone, step 2.5 ms | 26.2 s | reported | reported |
| batches of 64, four processes, step 2.5 ms, whole 20 s | 3.48 s per run in one process; 4137 runs per hour | reported | reported |
| batches of 256, four processes, step 2.5 ms, whole 20 s | 2.79 s per run in one process; 5168 runs per hour | reported | reported |
| 3 runs of 20 s together, one process, step 5 ms | 16.7 s | reported | reported |
| 20 s run alone, step 5 ms | 13.3 s | reported | reported |
| batches of 64, four processes, step 5 ms, whole 20 s | 1.87 s per run in one process; 7700 runs per hour | reported | reported |

## When, and with which files

All parts were made with the present files: yes (every result stores the checksums of all files; `plots.py` and `report.py` do not count).

| Part | Finished |
|---|---|
| W1 | 2026-12-30 08:27:24 |
| W2 | 2026-12-30 16:25:58 |
| W3 | 2026-12-30 16:27:20 |
| W4 | 2026-12-30 08:36:43 |
| W5 | 2026-12-30 16:29:45 |
| W6 | 2026-12-30 16:32:13 |
| V1 | 2026-12-30 08:30:01 |
| V2 | 2026-12-30 08:31:12 |
| V3 | 2026-12-30 08:43:04 |
| V4 | 2026-12-30 08:46:33 |
| V5 | 2026-12-30 16:38:10 |
| V6 | 2026-12-30 16:38:54 |
| V7 | 2026-12-30 08:56:53 |
| V8 | 2026-12-30 08:48:46 |
| points | 2026-12-30 17:59:53 |
| places | 2026-12-30 17:43:15 |
| dips | 2026-12-30 19:04:29 |
| side | 2026-12-30 16:25:00 |
| timing | 2026-12-30 19:29:41 |

| File | SHA-256 |
|---|---|
| grid_v1/andes_check.py | 44f9435137ba31511098784766ef6768f346f34ec8c4d335fef949848abdfc9c |
| grid_v1/andes_data.py | cf455a5b15a2c373c92f7ec076d46555952d840d381ddb5320692191360de112 |
| grid_v1/check_simulink.py | ec869c60ef744a09d88f2b015ed59c0a6a524fc0269c233635abb2e931ea58e8 |
| grid_v1/export_data.py | 34bef581fdb4b2faa0352998c14d959ac35849a6a0c00dea6efc43cdd740333b |
| grid_v1/gridv1.py | 24f383b909c367d622a2bb4b2a2fa6b0837d7ac5723f0c306a8f7027ba5488bc |
| grid_v1/paths.py | 8fa984b98797561221deb42a5636d394d73d716610fac722963cfda811844831 |
| grid_v1/run_checks.py | ee006208835c8e08db2cc877da32ebc027e0e4671cf5b0ff585b5fdd2edba1c7 |
| step4_grid/measure.py | a6610d254d0f3b4f1687611a39a78c06d5ce02c71143011e2c4cef207208f822 |
| step2_points/grid.py | b3d1251e630c83f52c1a4e3493bb06b8b538490e05dc2a8204287c09c6c10ecb |
| step1_rebuild/model39.py | 5d8afd368e08992a9d9b09ebff808243e07a276441f1e14a6f45c01bf2060206 |
| model/wc_build.m | a7e2911f13fdf3e657eda7ccb2dddaaaf5207b2e76fd5440643099f862cbac96 |
| model/wc_case.m | 3b254e607d4498aa1fb8c9d11bfe89ae9eb7fcd74a1be182b64bfd0bfa8c80d0 |
| model/wc_checks.m | ed445f02cbd1d391df6d3f438d064490346c145a909cd2fbca64fc13288f3733 |
| model/wc_run.m | 9bd689680fd9fbb447abd60c6e6c8f080929daf5f1594d003e9cfbd8bf929a76 |
| model/wc_update.m | 8979e50db47ccc4d2ed0928eaa9aec25afb6969e88f8a53617c6470ba11238dd |
| model/wc_data.json | 88d6ea77b5572ad2f65bf6abb5b0a69cf20e958f73b516d89e8620f6fe431898 |
| model/thesis_wc.slx | 2804f784a26e3426b42d8563658ff07abd314aa142649b0b8c398a54117330fc |
