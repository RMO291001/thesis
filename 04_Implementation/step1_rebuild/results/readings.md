# Every reading tried

_Written by `run_step1.py`. The first two rows were fixed before the first comparison; the others were run afterwards to test the comparison, not to choose a reading._

| Run | Reactive loads at buses 7 and 16 | Reading | Reason or source | Modes | Eigenvalues | Largest gap | Result |
|---|---|---|---|---|---|---|---|
| printed | as printed | first reading (README) | README, table of the first reading | 5/5 | 75/75 | 0.0007 % | PASS |
| tenth | divided by ten | first reading (README) | README, table of the first reading | 0/5 | 24/75 | 14 % | FAIL |
| printed_gain1 | as printed | exciter gain 1 instead of 200 | the impression in an earlier version of the plan that neData.mat does not follow the gain | 0/5 | 2/75 | 1.1e+02 % | FAIL |
| tenth_gain1 | divided by ten | exciter gain 1 instead of 200 | the impression in an earlier version of the plan that neData.mat does not follow the gain | 0/5 | 1/75 | 1.1e+02 % | FAIL |
| printed_xqp | as printed | x'q set equal to x'd for every machine with a q-axis winding | switched-off option in PST's mac_tra.m | 0/5 | 42/75 | 56 % | FAIL |
| tenth_xqp | divided by ten | x'q set equal to x'd for every machine with a q-axis winding | switched-off option in PST's mac_tra.m | 0/5 | 23/75 | 50 % | FAIL |
| printed_bus29 | as printed | bus 29 as an ordinary load bus | it has no generator, although its type in the file is 2 | 0/5 | 75/75 | 0.95 % | FAIL |
| tenth_bus29 | divided by ten | bus 29 as an ordinary load bus | it has no generator, although its type in the file is 2 | 0/5 | 23/75 | 14 % | FAIL |
| printed_tap | as printed | transformer tap on the second bus of the line row | the other common convention | 0/5 | 31/75 | 9.8 % | FAIL |
| tenth_tap | divided by ten | transformer tap on the second bus of the line row | the other common convention | 0/5 | 24/75 | 24 % | FAIL |
