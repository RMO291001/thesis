# Which voltage dips make a plant trip? (96 points of seed 8601, true average, PSS alone)

Written by `report.py`. Runs of 20 s. Share of the points, in per cent, at which at least one plant trips; protection switched off in the runs, so that the first trip and the highest average are seen without the effect of a trip. After the slash: share of late trips, more than 0.5 s after the end of the dip. In brackets: highest average at any point.

## Dip at bus 6

| Voltage left (p.u.) | 0.10 s | 0.15 s | 0.25 s |
|---|---|---|---|
| 0.3 | 80 / 0 (1.28) | 89 / 0 (1.28) | 61 / 0 (1.27) |
| 0.4 | 15 / 0 (1.22) | 22 / 0 (1.23) | 24 / 0 (1.26) |
| 0.5 | 8 / 0 (1.21) | 31 / 0 (1.27) | 45 / 0 (1.28) |
| 0.6 | 17 / 0 (1.21) | 25 / 0 (1.24) | 25 / 0 (1.25) |
| 0.7 | 0 / 0 (1.18) | 1 / 0 (1.20) | 1 / 0 (1.20) |
| 0.8 | 0 / 0 (1.15) | 0 / 0 (1.17) | 14 / 0 (1.23) |

By plant mode and generators at 35 and 36, all three lengths together:

| Voltage left (p.u.) | on, Q | on, V | off, Q | off, V |
|---|---|---|---|---|
| 0.3 | 75 | 83 | 60 | 89 |
| 0.4 | 10 | 26 | 0 | 44 |
| 0.5 | 0 | 35 | 0 | 78 |
| 0.6 | 0 | 0 | 0 | 89 |
| 0.7 | 0 | 0 | 0 | 3 |
| 0.8 | 0 | 1 | 0 | 17 |

## Dip at bus 16

| Voltage left (p.u.) | 0.10 s | 0.15 s | 0.25 s |
|---|---|---|---|
| 0.3 | 62 / 0 (1.29) | 78 / 0 (1.30) | 84 / 0 (1.30) |
| 0.4 | 28 / 0 (1.24) | 36 / 0 (1.25) | 50 / 0 (1.27) |
| 0.5 | 1 / 0 (1.20) | 12 / 0 (1.23) | 30 / 0 (1.28) |
| 0.6 | 1 / 0 (1.20) | 27 / 0 (1.23) | 41 / 0 (1.24) |
| 0.7 | 0 / 0 (1.17) | 0 / 0 (1.19) | 0 / 0 (1.20) |
| 0.8 | 11 / 11 (1.20) | 25 / 0 (1.24) | 25 / 0 (1.25) |

By plant mode and generators at 35 and 36, all three lengths together:

| Voltage left (p.u.) | on, Q | on, V | off, Q | off, V |
|---|---|---|---|---|
| 0.3 | 68 | 44 | 88 | 100 |
| 0.4 | 19 | 3 | 31 | 100 |
| 0.5 | 4 | 4 | 3 | 47 |
| 0.6 | 0 | 29 | 0 | 62 |
| 0.7 | 0 | 0 | 0 | 0 |
| 0.8 | 0 | 0 | 0 | 82 |

## Whole ranges, late trips and causes

| Case | Result |
|---|---|
| whole range 0.3 to 0.8 p.u., 0.10 to 0.25 s, 3456 dips | trips: all 27.0 %, Q 14.9 %, V, all generators 18.9 %, V, 35 and 36 off 59.3 %; late trips: all 0.3 %, Q 0.0 %, V, all generators 0.0 %, V, 35 and 36 off 1.3 %; trip or within 0.02 p.u. of one: all 43.4 %, Q 25.6 %, V, all generators 36.6 %, V, 35 and 36 off 85.8 %; converter above 1.1 p.u. at 20 s: all 22.7 %, Q 0.0 %, V, all generators 31.8 %, V, 35 and 36 off 58.8 %; out of step: 0 |
| whole range 0.5 to 0.8 p.u., 0.10 to 0.25 s, 2304 dips | trips: all 14.2 %, Q 0.4 %, V, all generators 8.7 %, V, 35 and 36 off 47.2 %; late trips: all 0.5 %, Q 0.0 %, V, all generators 0.0 %, V, 35 and 36 off 1.9 %; trip or within 0.02 p.u. of one: all 27.1 %, Q 2.7 %, V, all generators 21.7 %, V, 35 and 36 off 81.2 %; converter above 1.1 p.u. at 20 s: all 33.6 %, Q 0.0 %, V, all generators 46.0 %, V, 35 and 36 off 88.2 %; out of step: 0 |
| whole range 0.5 to 0.8 p.u., 0.10 to 0.15 s, 1536 dips | trips: all 10.0 %, Q 0.0 %, V, all generators 3.1 %, V, 35 and 36 off 37.0 %; late trips: all 0.7 %, Q 0.0 %, V, all generators 0.0 %, V, 35 and 36 off 2.9 %; trip or within 0.02 p.u. of one: all 24.0 %, Q 0.8 %, V, all generators 14.8 %, V, 35 and 36 off 79.4 %; converter above 1.1 p.u. at 20 s: all 34.2 %, Q 0.0 %, V, all generators 48.7 %, V, 35 and 36 off 88.3 %; out of step: 0 |
| whole range 0.6 to 0.8 p.u., 0.10 to 0.15 s, 1152 dips | trips: all 8.9 %, Q 0.0 %, V, all generators 2.1 %, V, 35 and 36 off 33.7 %; late trips: all 1.0 %, Q 0.0 %, V, all generators 0.0 %, V, 35 and 36 off 3.8 %; trip or within 0.02 p.u. of one: all 22.1 %, Q 0.0 %, V, all generators 14.2 %, V, 35 and 36 off 74.3 %; converter above 1.1 p.u. at 20 s: all 39.0 %, Q 0.0 %, V, all generators 55.9 %, V, 35 and 36 off 100.0 %; out of step: 0 |
| whole range 0.7 to 0.8 p.u., 0.10 to 0.15 s, 768 dips | trips: all 4.7 %, Q 0.0 %, V, all generators 0.0 %, V, 35 and 36 off 18.8 %; late trips: all 1.4 %, Q 0.0 %, V, all generators 0.0 %, V, 35 and 36 off 5.7 %; trip or within 0.02 p.u. of one: all 17.1 %, Q 0.0 %, V, all generators 3.1 %, V, 35 and 36 off 65.1 %; converter above 1.1 p.u. at 20 s: all 34.2 %, Q 0.0 %, V, all generators 37.0 %, V, 35 and 36 off 100.0 %; out of step: 0 |
| cause, the model: bus 16, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 11 of 24 points; highest average there 1.199 p.u.; voltage that the controls measure at the end of the dip 0.700 p.u.; reactive current command of the slow control +0.10 before, +0.13 at the end of the dip (medians) |
| cause, the model: bus 16, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.178 p.u.; voltage that the controls measure at the end of the dip 0.860 p.u.; reactive current command of the slow control +0.10 before, +0.15 at the end of the dip (medians) |
| cause, the model: bus 16, 0.8 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.234 p.u.; voltage that the controls measure at the end of the dip 1.019 p.u.; reactive current command of the slow control +0.10 before, +0.60 at the end of the dip (medians) |
| cause, the model: bus 6, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.204 p.u.; voltage that the controls measure at the end of the dip 0.681 p.u.; reactive current command of the slow control +0.03 before, +0.05 at the end of the dip (medians) |
| cause, the model: bus 6, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 1 of 24 points; highest average there 1.141 p.u.; voltage that the controls measure at the end of the dip 0.828 p.u.; reactive current command of the slow control +0.03 before, +0.06 at the end of the dip (medians) |
| cause, the model: bus 6, 0.8 p.u. left, 0.25 s, mode V, 35 and 36 off | trips at 12 of 24 points; highest average there 1.201 p.u.; voltage that the controls measure at the end of the dip 0.993 p.u.; reactive current command of the slow control +0.03 before, +0.50 at the end of the dip (medians) |
| cause, the model: bus 6, 0.3 p.u. left, 0.15 s, mode Q, 35 and 36 off | trips at 17 of 24 points; highest average there 1.214 p.u.; voltage that the controls measure at the end of the dip 0.505 p.u.; reactive current command of the slow control +0.01 before, +0.01 at the end of the dip (medians) |
| cause, the model: bus 16, 0.3 p.u. left, 0.15 s, mode Q, 35 and 36 off | trips at 21 of 24 points; highest average there 1.225 p.u.; voltage that the controls measure at the end of the dip 0.508 p.u.; reactive current command of the slow control +0.03 before, +0.03 at the end of the dip (medians) |
| cause, the model: bus 6, 0.3 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.243 p.u.; voltage that the controls measure at the end of the dip 0.530 p.u.; reactive current command of the slow control +0.03 before, +0.04 at the end of the dip (medians) |
| cause, the model: bus 16, 0.3 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.274 p.u.; voltage that the controls measure at the end of the dip 0.558 p.u.; reactive current command of the slow control +0.10 before, +0.13 at the end of the dip (medians) |
| cause, voltage control frozen earlier (below 0.98 instead of 0.9 p.u.): bus 16, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 1 of 24 points; highest average there 1.189 p.u.; voltage that the controls measure at the end of the dip 0.693 p.u.; reactive current command of the slow control +0.10 before, +0.11 at the end of the dip (medians) |
| cause, voltage control frozen earlier (below 0.98 instead of 0.9 p.u.): bus 16, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.132 p.u.; voltage that the controls measure at the end of the dip 0.834 p.u.; reactive current command of the slow control +0.10 before, +0.11 at the end of the dip (medians) |
| cause, voltage control frozen earlier (below 0.98 instead of 0.9 p.u.): bus 16, 0.8 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.116 p.u.; voltage that the controls measure at the end of the dip 0.902 p.u.; reactive current command of the slow control +0.10 before, +0.12 at the end of the dip (medians) |
| cause, voltage control frozen earlier (below 0.98 instead of 0.9 p.u.): bus 6, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.156 p.u.; voltage that the controls measure at the end of the dip 0.666 p.u.; reactive current command of the slow control +0.03 before, +0.03 at the end of the dip (medians) |
| cause, voltage control frozen earlier (below 0.98 instead of 0.9 p.u.): bus 6, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.106 p.u.; voltage that the controls measure at the end of the dip 0.806 p.u.; reactive current command of the slow control +0.03 before, +0.03 at the end of the dip (medians) |
| cause, voltage control frozen earlier (below 0.98 instead of 0.9 p.u.): bus 6, 0.8 p.u. left, 0.25 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.103 p.u.; voltage that the controls measure at the end of the dip 0.889 p.u.; reactive current command of the slow control +0.03 before, +0.04 at the end of the dip (medians) |
| cause, voltage control never frozen: bus 16, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.384 p.u.; voltage that the controls measure at the end of the dip 0.848 p.u.; reactive current command of the slow control +0.10 before, +1.11 at the end of the dip (medians) |
| cause, voltage control never frozen: bus 16, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.331 p.u.; voltage that the controls measure at the end of the dip 1.035 p.u.; reactive current command of the slow control +0.10 before, +0.92 at the end of the dip (medians) |
| cause, voltage control never frozen: bus 16, 0.8 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.245 p.u.; voltage that the controls measure at the end of the dip 1.060 p.u.; reactive current command of the slow control +0.10 before, +0.68 at the end of the dip (medians) |
| cause, voltage control never frozen: bus 6, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.399 p.u.; voltage that the controls measure at the end of the dip 0.872 p.u.; reactive current command of the slow control +0.03 before, +1.10 at the end of the dip (medians) |
| cause, voltage control never frozen: bus 6, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 24 of 24 points; highest average there 1.299 p.u.; voltage that the controls measure at the end of the dip 1.006 p.u.; reactive current command of the slow control +0.03 before, +0.86 at the end of the dip (medians) |
| cause, voltage control never frozen: bus 6, 0.8 p.u. left, 0.25 s, mode V, 35 and 36 off | trips at 22 of 24 points; highest average there 1.212 p.u.; voltage that the controls measure at the end of the dip 1.054 p.u.; reactive current command of the slow control +0.03 before, +0.57 at the end of the dip (medians) |
| cause, no extra reactive current in a dip: bus 16, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.096 p.u.; voltage that the controls measure at the end of the dip 0.450 p.u.; reactive current command of the slow control +0.10 before, +0.13 at the end of the dip (medians) |
| cause, no extra reactive current in a dip: bus 16, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.147 p.u.; voltage that the controls measure at the end of the dip 0.762 p.u.; reactive current command of the slow control +0.10 before, +0.15 at the end of the dip (medians) |
| cause, no extra reactive current in a dip: bus 16, 0.8 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.145 p.u.; voltage that the controls measure at the end of the dip 0.896 p.u.; reactive current command of the slow control +0.10 before, +0.22 at the end of the dip (medians) |
| cause, no extra reactive current in a dip: bus 6, 0.5 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.054 p.u.; voltage that the controls measure at the end of the dip 0.429 p.u.; reactive current command of the slow control +0.03 before, +0.05 at the end of the dip (medians) |
| cause, no extra reactive current in a dip: bus 6, 0.7 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 1 of 24 points; highest average there 1.107 p.u.; voltage that the controls measure at the end of the dip 0.733 p.u.; reactive current command of the slow control +0.03 before, +0.06 at the end of the dip (medians) |
| cause, no extra reactive current in a dip: bus 6, 0.8 p.u. left, 0.25 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.103 p.u.; voltage that the controls measure at the end of the dip 0.867 p.u.; reactive current command of the slow control +0.03 before, +0.10 at the end of the dip (medians) |
| cause, no extra reactive current in a dip: bus 6, 0.3 p.u. left, 0.15 s, mode Q, 35 and 36 off | trips at 0 of 24 points; highest average there 1.029 p.u.; voltage that the controls measure at the end of the dip 0.077 p.u.; reactive current command of the slow control +0.01 before, +0.01 at the end of the dip (medians) |
| cause, no extra reactive current in a dip: bus 16, 0.3 p.u. left, 0.15 s, mode Q, 35 and 36 off | trips at 0 of 24 points; highest average there 1.061 p.u.; voltage that the controls measure at the end of the dip 0.081 p.u.; reactive current command of the slow control +0.03 before, +0.03 at the end of the dip (medians) |
| cause, no extra reactive current in a dip: bus 6, 0.3 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.051 p.u.; voltage that the controls measure at the end of the dip 0.116 p.u.; reactive current command of the slow control +0.03 before, +0.04 at the end of the dip (medians) |
| cause, no extra reactive current in a dip: bus 16, 0.3 p.u. left, 0.15 s, mode V, 35 and 36 off | trips at 0 of 24 points; highest average there 1.102 p.u.; voltage that the controls measure at the end of the dip 0.139 p.u.; reactive current command of the slow control +0.10 before, +0.13 at the end of the dip (medians) |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 16, 0.8 p.u. left, 0.10 s, step 2.5 ms | trips right after the dip at 0, later at 11 of 24 points (from 9.9 to 18.6 s); at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.187); reactive current command of the slow control of plant 16 +0.10 before, +0.46 at 20 s (medians) |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 16, 0.8 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 24, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.216); reactive current command of the slow control of plant 16 +0.10 before, +0.61 at 20 s (medians) |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 6, 0.8 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 0, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.167); reactive current command of the slow control of plant 16 +0.10 before, +0.31 at 20 s (medians) |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 16, 0.7 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 0, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.163); reactive current command of the slow control of plant 16 +0.10 before, +0.07 at 20 s (medians) |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 16, 0.6 p.u. left, 0.10 s, step 2.5 ms | trips right after the dip at 1, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.174); reactive current command of the slow control of plant 16 +0.10 before, +0.06 at 20 s (medians) |
| late trips, not frozen above 1.1 p.u.: bus 16, 0.8 p.u. left, 0.10 s, step 2.5 ms | trips right after the dip at 0, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) |
| late trips, not frozen above 1.1 p.u.: bus 16, 0.8 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 24, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) |
| late trips, not frozen above 1.1 p.u.: bus 6, 0.8 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 0, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) |
| late trips, not frozen above 1.1 p.u.: bus 16, 0.7 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 0, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) |
| late trips, not frozen above 1.1 p.u.: bus 16, 0.6 p.u. left, 0.10 s, step 2.5 ms | trips right after the dip at 1, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) |
| late trips, frozen below 0.8 and above 1.2 p.u. (default values of REEC_B in ANDES): bus 16, 0.8 p.u. left, 0.10 s, step 2.5 ms | trips right after the dip at 24, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 1 points (highest 1.210); reactive current command of the slow control of plant 16 +0.10 before, +0.11 at 20 s (medians) |
| late trips, frozen below 0.8 and above 1.2 p.u. (default values of REEC_B in ANDES): bus 16, 0.8 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 24, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 14 points (highest 1.222); reactive current command of the slow control of plant 16 +0.10 before, +0.63 at 20 s (medians) |
| late trips, frozen below 0.8 and above 1.2 p.u. (default values of REEC_B in ANDES): bus 6, 0.8 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 24, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) |
| late trips, frozen below 0.8 and above 1.2 p.u. (default values of REEC_B in ANDES): bus 16, 0.7 p.u. left, 0.15 s, step 2.5 ms | trips right after the dip at 24, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.274); reactive current command of the slow control of plant 16 +0.10 before, +0.90 at 20 s (medians) |
| late trips, frozen below 0.8 and above 1.2 p.u. (default values of REEC_B in ANDES): bus 16, 0.6 p.u. left, 0.10 s, step 2.5 ms | trips right after the dip at 21, later at 0 of 24 points; at 20 s a converter is above 1.1 p.u. at 0 points (highest 1.068); reactive current command of the slow control of plant 16 +0.10 before, +0.10 at 20 s (medians) |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 16, 0.8 p.u. left, 0.10 s, step 2 ms | trips right after the dip at 0, later at 10 of 24 points (from 9.9 to 18.1 s); at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.187); reactive current command of the slow control of plant 16 +0.10 before, +0.46 at 20 s (medians) |
| late trips, the model (frozen below 0.9 and above 1.1 p.u.): bus 16, 0.8 p.u. left, 0.10 s, step 5 ms | trips right after the dip at 0, later at 10 of 24 points (from 9.9 to 18.9 s); at 20 s a converter is above 1.1 p.u. at 24 points (highest 1.185); reactive current command of the slow control of plant 16 +0.10 before, +0.46 at 20 s (medians) |
