# Grid version 1: all measured values

Written by `report.py` from the saved results; marks and ways of measuring: `06_Documenttaion/pss_drl_plan.md`, section 2A. "Python / Simulink" values stand in this order.

| Check | Judged cases that pass | Result |
|---|---|---|
| V1 Same model | 14 of 14 | pass |
| V2 At rest | 10 of 10 | pass |
| V3 Settled frequency | 4 of 4 | pass |
| V4 Time step | 16 of 16 | pass |
| V5 Simulink against Python | 23 of 23 | pass |
| V6 Limits and protection | 10 of 10 | pass |
| V7 Outside check, ANDES 2.0.0 | 2 of 2 | pass |
| V8 Linear model | 4 of 4 | pass |
| 96 random points (reported) | - | reported only |
| Side runs (reported) | - | reported only |
| Computing time (reported) | - | reported only |

## V1: Same model

| Case | Measured | Mark | Result |
|---|---|---|---|
| (b) version 1, grid5, T09 Q loss400 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1, grid5, T09 Q loss6 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1, grid5, T09 Q dip16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1, grid5, T09 Q short16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1, grid5, S09 Q loss400 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1, grid5, S09 Q loss6 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1, grid5, S09 Q dip16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1, grid5, S09 Q short16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | pass |
| (b) version 1, grid5, T09 V loss400 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1, grid5, T09 V loss6 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1, grid5, T09 V dip16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1, grid5, T09 V short16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1, grid5, S09 V loss400 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1, grid5, S09 V loss6 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1, grid5, S09 V dip16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
| (b) version 1, grid5, S09 V short16 | largest gap 0.0e+00 (angle bus 30; 113 states) | 1e-9 | reported |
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

## V2: At rest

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

## V3: Settled frequency

| Case | Measured | Mark | Result |
|---|---|---|---|
| T09_Q_loss400 | settled 59.7575, formula 59.7576 Hz (+0.023 % of the deviation); last 5 s 8.4e-06 Hz; highest valve 61.1 % of its limit; power taken over 412 MW | 5 %, 0.0001 Hz, no valve at its limit | pass |
| T09_V_loss400 | settled 59.7609, formula 59.7610 Hz (+0.023 % of the deviation); last 5 s 8.1e-06 Hz; highest valve 61.7 % of its limit; power taken over 405 MW | 5 %, 0.0001 Hz, no valve at its limit | pass |
| S09_Q_loss400 | settled 59.7239, formula 59.7240 Hz (+0.023 % of the deviation); last 5 s 9.8e-06 Hz; highest valve 75.0 % of its limit; power taken over 415 MW | 5 %, 0.0001 Hz, no valve at its limit | pass |
| S09_V_loss400 | settled 59.7300, formula 59.7301 Hz (+0.023 % of the deviation); last 5 s 9.4e-06 Hz; highest valve 75.8 % of its limit; power taken over 405 MW | 5 %, 0.0001 Hz, no valve at its limit | pass |

## V4: Time step

| Case | Measured | Mark | Result |
|---|---|---|---|
| 2 ms against 1 ms, T09 loss400 | lowest 59.64769 (-0.000000) Hz, largest angle change 9.485 deg (+0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, T09 loss6 | lowest 59.08290 (-0.000000) Hz, largest angle change 26.862 deg (+0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, T09 dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 11.743 deg (+0.1388 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, T09 short16 | lowest 60.00000 (+0.000000) Hz, largest angle change 41.162 deg (+0.1656 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, S09 loss400 | lowest 59.60123 (-0.000000) Hz, largest angle change 9.150 deg (+0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, S09 loss6 | lowest 58.96489 (-0.000000) Hz, largest angle change 25.627 deg (+0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, S09 dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 14.320 deg (+0.1163 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, S09 short16 | lowest 60.00000 (+0.000000) Hz, largest angle change 22.181 deg (-0.0323 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, T09 loss400 | lowest 59.64769 (-0.000000) Hz, largest angle change 9.485 deg (+0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, T09 loss6 | lowest 59.08290 (-0.000000) Hz, largest angle change 26.862 deg (-0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, T09 dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 11.784 deg (+0.3498 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, T09 short16 | lowest 60.00000 (+0.000000) Hz, largest angle change 41.199 deg (+0.0880 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, S09 loss400 | lowest 59.60123 (-0.000000) Hz, largest angle change 9.150 deg (+0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, S09 loss6 | lowest 58.96489 (-0.000000) Hz, largest angle change 25.627 deg (-0.0000 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, S09 dip16 | lowest 60.00000 (+0.000000) Hz, largest angle change 14.339 deg (+0.1319 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 5 ms against 2 ms, S09 short16 | lowest 60.00000 (+0.000000) Hz, largest angle change 22.223 deg (+0.1878 %); out of step None/None, trips [None, None]/[None, None] | 0.005 Hz, 1 % | pass |
| 2 ms against 1 ms, T09 loss400, voltage control | lowest 59.63014 (-0.000000) Hz, largest angle change 10.427 deg (+0.0000 %); the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, T09 loss6, voltage control | lowest 59.04242 (-0.000000) Hz, largest angle change 27.012 deg (+0.0000 %); the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, T09 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 11.380 deg (+0.0931 %); the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, T09 short16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 41.099 deg (+0.1022 %); the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, S09 loss400, voltage control | lowest 59.57623 (-0.000000) Hz, largest angle change 9.975 deg (+0.0000 %); the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, S09 loss6, voltage control | lowest 58.90119 (-0.000000) Hz, largest angle change 25.445 deg (-0.0000 %); the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, S09 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 13.466 deg (+0.6643 %); the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, S09 short16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 20.384 deg (-0.4183 %); the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, T12 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 20.096 deg (+0.1542 %); the limits of the check would be met | reported | reported |
| 2 ms against 1 ms, S12 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 24.056 deg (-0.0910 %); the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, T09 loss400, voltage control | lowest 59.63014 (-0.000000) Hz, largest angle change 10.427 deg (+0.0000 %); the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, T09 loss6, voltage control | lowest 59.04242 (-0.000000) Hz, largest angle change 27.012 deg (+0.0000 %); the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, T09 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 11.363 deg (-0.0569 %); the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, T09 short16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 41.034 deg (-0.0560 %); the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, S09 loss400, voltage control | lowest 59.57623 (-0.000000) Hz, largest angle change 9.975 deg (+0.0000 %); the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, S09 loss6, voltage control | lowest 58.90119 (-0.000000) Hz, largest angle change 25.445 deg (-0.0000 %); the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, S09 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 13.446 deg (+0.5086 %); the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, S09 short16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 20.484 deg (+0.0721 %); the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, T12 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 20.101 deg (+0.1798 %); the limits of the check would be met | reported | reported |
| 2.5 ms against 1 ms, S12 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 24.139 deg (+0.2548 %); the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, T09 loss400, voltage control | lowest 59.63014 (-0.000000) Hz, largest angle change 10.427 deg (+0.0000 %); the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, T09 loss6, voltage control | lowest 59.04242 (+0.000000) Hz, largest angle change 27.012 deg (-0.0000 %); the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, T09 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 11.440 deg (+0.5252 %); the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, T09 short16, voltage control | lowest 60.00000 (-0.000000) Hz, largest angle change 41.041 deg (-0.1394 %); the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, S09 loss400, voltage control | lowest 59.57623 (-0.000000) Hz, largest angle change 9.975 deg (+0.0000 %); the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, S09 loss6, voltage control | lowest 58.90119 (+0.000000) Hz, largest angle change 25.445 deg (-0.0000 %); the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, S09 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 13.312 deg (-1.1473 %); the limits of the check would be **exceeded** | reported | reported |
| 5 ms against 2 ms, S09 short16, voltage control | lowest 60.00000 (-0.000000) Hz, largest angle change 20.487 deg (+0.5051 %); the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, T12 dip16, voltage control | lowest 60.00000 (+0.000000) Hz, largest angle change 20.156 deg (+0.2973 %); the limits of the check would be met | reported | reported |
| 5 ms against 2 ms, S12 dip16, voltage control | lowest 60.00000 (-0.000000) Hz, largest angle change 24.292 deg (+0.9788 %); the limits of the check would be met | reported | reported |

## V5: Simulink against Python

| Case | Measured | Mark | Result |
|---|---|---|---|
| T09_Q_loss400: start | largest gap of 39 voltages 5.8e-06 p.u., of generator and plant power 7.9e-04 % | 0.001 p.u., 0.5 % | pass |
| T09_Q_loss400 | settled 59.7498/59.7519 Hz (+0.0021); lowest 59.6477/59.6523 (+0.0046); swing 0.632/0.633 Hz (+0.1 %); largest angle change 9.49/9.43 deg (-0.06, -0.6 %); plant trips [None, None]/[None, None] | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg | pass |
| T09_Q_loss6: start | largest gap of 39 voltages 5.8e-06 p.u., of generator and plant power 7.9e-04 % | 0.001 p.u., 0.5 % | pass |
| T09_Q_loss6 | settled 59.3755/59.3806 Hz (+0.0052); lowest 59.0829/59.0941 (+0.0112); swing 0.624/0.625 Hz (+0.2 %); largest angle change 26.86/26.99 deg (+0.12, +0.5 %); plant trips [None, None]/[None, None] | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg | pass |
| T09_Q_dip16: start | largest gap of 39 voltages 5.8e-06 p.u., of generator and plant power 7.9e-04 % | 0.001 p.u., 0.5 % | pass |
| T09_Q_dip16 | settled 60.0157/60.0128 Hz (-0.0028); lowest 60.0000/59.9998 (-0.0002); swing 0.624/0.624 Hz (+0.0 %); largest angle change 11.74/11.42 deg (-0.32, -2.7 %); plant trips [None, None]/[None, None] | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg | pass |
| T09_Q_short16: start | largest gap of 39 voltages 5.8e-06 p.u., of generator and plant power 7.9e-04 % | 0.001 p.u., 0.5 % | pass |
| T09_Q_short16 | settled 60.0546/60.0542 Hz (-0.0005); lowest 60.0000/59.9972 (-0.0028); swing 0.585/0.584 Hz (-0.1 %); largest angle change 41.16/40.61 deg (-0.55, -1.3 %); plant trips [None, None]/[None, None] | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg | pass |
| S09_Q_loss400: start | largest gap of 39 voltages 2.3e-06 p.u., of generator and plant power 4.2e-04 % | 0.001 p.u., 0.5 % | pass |
| S09_Q_loss400 | settled 59.7136/59.7165 Hz (+0.0029); lowest 59.6012/59.6074 (+0.0062); swing 0.674/0.674 Hz (+0.1 %); largest angle change 9.15/9.09 deg (-0.06, -0.7 %); plant trips [None, None]/[None, None] | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg | pass |
| S09_Q_loss6: start | largest gap of 39 voltages 2.3e-06 p.u., of generator and plant power 4.2e-04 % | 0.001 p.u., 0.5 % | pass |
| S09_Q_loss6 | settled 59.2839/59.2912 Hz (+0.0073); lowest 58.9649/58.9799 (+0.0150); swing 0.660/0.661 Hz (+0.2 %); largest angle change 25.63/25.79 deg (+0.16, +0.6 %); plant trips [None, None]/[None, None] | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg | pass |
| S09_Q_dip16: start | largest gap of 39 voltages 2.3e-06 p.u., of generator and plant power 4.2e-04 % | 0.001 p.u., 0.5 % | pass |
| S09_Q_dip16 | settled 60.0174/60.0139 Hz (-0.0035); lowest 60.0000/60.0000 (-0.0000); swing 0.668/0.668 Hz (+0.0 %); largest angle change 14.32/13.97 deg (-0.35, -2.4 %); plant trips [None, None]/[None, None] | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg | pass |
| S09_Q_short16: start | largest gap of 39 voltages 2.3e-06 p.u., of generator and plant power 4.2e-04 % | 0.001 p.u., 0.5 % | pass |
| S09_Q_short16 | settled 60.0480/60.0475 Hz (-0.0005); lowest 60.0000/59.9990 (-0.0010); swing 0.652/0.651 Hz (-0.2 %); largest angle change 22.18/21.33 deg (-0.85, -3.8 %); plant trips [None, None]/[None, None] | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg | pass |
| S09_V_loss400: start | largest gap of 39 voltages 2.8e-06 p.u., of generator and plant power 3.4e-04 % | 0.001 p.u., 0.5 % | pass |
| S09_V_loss400 | settled 59.7204/59.7228 Hz (+0.0024); lowest 59.5762/59.5825 (+0.0063); swing 0.685/0.686 Hz (+0.2 %); largest angle change 9.98/9.92 deg (-0.05, -0.5 %); plant trips [None, None]/[None, None] | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg | pass |
| S09_V_dip16: start | largest gap of 39 voltages 2.8e-06 p.u., of generator and plant power 3.4e-04 % | 0.001 p.u., 0.5 % | pass |
| S09_V_dip16 | settled 60.0177/60.0139 Hz (-0.0037); lowest 60.0000/60.0000 (-0.0000); swing 0.675/0.675 Hz (+0.0 %); largest angle change 13.47/13.06 deg (-0.40, -3.0 %); plant trips [None, None]/[None, None] | 0.02 Hz, 0.05 Hz, 5 %, 5 % or 0.5 deg | pass |
| test signal at exciter 30 | generator 37: peak -3.2916/-3.2812 mHz (-0.32 %) at 2.39/2.39 s | same direction, 10 % | pass |
| test signal at plant 16 | generator 33: peak -8.1660/-8.1080 mHz (-0.71 %) at 2.31/2.32 s | same direction, 10 % | pass |
| T09_Q_none, Simulink | largest movement 3.2e-05 Hz in 20 s | reported (0.001 Hz in Python) | reported |
| S09_Q_none, Simulink | largest movement 2.1e-05 Hz in 20 s | reported (0.001 Hz in Python) | reported |
| T09_Q_short16: highest voltage at the converters | plant 6 1.25/1.41, plant 16 1.50/1.86 p.u. (Python every 10 ms, Simulink every step) | reported | reported |
| S09_Q_short16: highest voltage at the converters | plant 6 1.26/1.33, plant 16 1.59/1.69 p.u. (Python every 10 ms, Simulink every step) | reported | reported |
| S09_Q_dip16: highest voltage at the converters | plant 6 1.14/1.19, plant 16 1.27/1.34 p.u. (Python every 10 ms, Simulink every step) | reported | reported |
| S09_V_dip16: highest voltage at the converters | plant 6 1.17/1.22, plant 16 1.32/1.39 p.u. (Python every 10 ms, Simulink every step) | reported | reported |
| T09 short circuit, voltage of bus 16 every 0.5 ms | peak 1.33/1.53 p.u.; true average over one cycle: highest 1.315/1.326, above 1.2 for 23/24 ms; the lag used by the protection: highest 1.118/1.123 | reported | reported |
| S09 short circuit, voltage of bus 16 every 0.5 ms | peak 1.43/1.52 p.u.; true average over one cycle: highest 1.400/1.405, above 1.2 for 25/27 ms; the lag used by the protection: highest 1.126/1.138 | reported | reported |
| all runs from the model and data files as they are now | model MD5 4e1115a4; other files: none | none | pass |

## V6: Limits and protection

| Case | Measured | Mark | Result |
|---|---|---|---|
| (a) forced, Python, 8 runs | above or below the limit: field +0.000000 (at the limit), PSS +0.000000 (at the limit), valve +0.000000 (at the limit), current -0.000000 (at the limit) p.u. | 0.000001 p.u. | pass |
| (a) second way of solving the load voltages | used 869 times in the forced runs, 0 times in the trip runs; largest gap between both ways at 80 moments of the dip and the short circuit 6.4e-10 p.u. | reported | reported |
| (a) events, Python (V2 to V5), 88 runs | above or below the limit: field +0.000000 (at the limit), PSS -4.691965, valve -0.015409, current -0.000376 p.u. | 0.000001 p.u. | pass |
| (a) events, Simulink (V5), 12 runs | above or below the limit: field +0.000000 (at the limit), PSS -4.573453, valve -0.029750, current -0.000401 p.u. | 0.000001 p.u. | pass |
| (b) plant 16, low voltage, Python | reading passes 0.9 p.u. at 1.0096 s (10 ms after the event), stays between 0.744 and 0.895; trip at 7.0080 s, -0.0016 s against the table | 6 s, within 0.02 s | pass |
| (b) plant 16, low voltage, Simulink | reading passes 0.9 p.u. at 1.0111 s (11 ms after the event), stays between 0.744 and 0.890; trip at 7.0108 s, -0.0003 s against the table | 6 s, within 0.02 s | pass |
| (b) plant 16, low voltage, both programs | trip +0.0028 s apart; plant 6: None / None | 0.02 s | pass |
| (b) plant 16, high voltage, Python | reading passes 1.1 p.u. at 1.0050 s (5 ms after the event), stays between 1.100 and 1.191; trip at 2.0040 s, -0.0010 s against the table | 1 s, within 0.02 s | pass |
| (b) plant 16, high voltage, Simulink | reading passes 1.1 p.u. at 1.0069 s (7 ms after the event), stays between 1.101 and 1.190; trip at 2.0068 s, -0.0001 s against the table | 1 s, within 0.02 s | pass |
| (b) plant 16, high voltage, both programs | trip +0.0028 s apart; plant 6: None / None | 0.02 s | pass |
| (b) plant 16, low voltage, with a true average over one cycle | below 0.9 p.u. first at 1.008 s | reported | reported |
| (b) plant 16, high voltage, with a true average over one cycle | above 1.2 p.u. first at 1.015 s | reported | reported |
| trip runs from the model and data files as they are now | model MD5 4e1115a4; other files: none | none | pass |
| (b) plant 6, reactance of 100 p.u., Python | trip at 2.225 s; calculated apart from the voltage: 2.226 s (below 0.5 p.u. for 1.2 s) | reported | reported |
| (b) plant 6, reactance of 250 p.u., Python | trip at 1.362 s; calculated apart from the voltage: 1.365 s (below 0.25 p.u. for 0.32 s) | reported | reported |
| (b) plant 6, reactance of 1000 p.u., Python | trip at 1.345 s; calculated apart from the voltage: 1.346 s (below 0.25 p.u. for 0.32 s) | reported | reported |
| (b) plant 6, reactance of 5000 p.u., Python | trip at 1.342 s; calculated apart from the voltage: 1.344 s (below 0.25 p.u. for 0.32 s) | reported | reported |
| (b) plant 6, capacitor of 12 p.u., Python | trip at 1.011 s; calculated apart from the voltage: 1.011 s (above 1.2 p.u. for 0 s) | reported | reported |
| (b) plant 6, capacitor of 20 p.u., Python | trip at 1.004 s; calculated apart from the voltage: 1.004 s (above 1.2 p.u. for 0 s) | reported | reported |
| (b) plant 16, reactance of 100 p.u., Python | trip at 4.012 s; calculated apart from the voltage: 4.013 s (below 0.7 p.u. for 3 s) | reported | reported |
| (b) plant 16, reactance of 250 p.u., Python | trip at 1.849 s; calculated apart from the voltage: 1.851 s (below 0.25 p.u. for 0.32 s) | reported | reported |
| (b) plant 16, reactance of 1000 p.u., Python | trip at 1.346 s; calculated apart from the voltage: 1.347 s (below 0.25 p.u. for 0.32 s) | reported | reported |
| (b) plant 16, reactance of 5000 p.u., Python | trip at 1.342 s; calculated apart from the voltage: 1.344 s (below 0.25 p.u. for 0.32 s) | reported | reported |
| (b) plant 16, capacitor of 12 p.u., Python | trip at 1.013 s; calculated apart from the voltage: 1.014 s (above 1.2 p.u. for 0 s) | reported | reported |
| (b) plant 16, capacitor of 20 p.u., Python | trip at 1.005 s; calculated apart from the voltage: 1.005 s (above 1.2 p.u. for 0 s) | reported | reported |

## V7: Outside check, ANDES 2.0.0

| Case | Measured | Mark | Result |
|---|---|---|---|
| T09: ANDES before the event | voltage gap 2.4e-07 p.u., largest movement in 5 s 0.0e+00 Hz; run finished True, 60 s | reported | reported |
| T09: our phase-locked loop on | settled 59.3963/59.3963 Hz (-0.0000); lowest 59.1759/59.1757 (+0.0002); swing 0.6256/0.6252 Hz (+0.06 %); largest gap of any speed 0.0012 Hz | 0.02 Hz, 0.05 Hz, 5 % | pass |
| T09: our phase-locked loop off (like for like) | settled 59.3963/59.3963 Hz (-0.0000); lowest 59.1759/59.1757 (+0.0002); swing 0.6256/0.6252 Hz (+0.06 %); largest gap of any speed 0.0008 Hz | 0.02 Hz, 0.05 Hz, 5 % (reported) | reported |
| T09: ANDES 10 ms against 5 ms, 12 s | average frequency differs by at most 6.7e-05 Hz | reported | reported |
| S09: ANDES before the event | voltage gap 3.4e-07 p.u., largest movement in 5 s 0.0e+00 Hz; run finished True, 60 s | reported | reported |
| S09: our phase-locked loop on | settled 59.3113/59.3113 Hz (-0.0000); lowest 59.0867/59.0864 (+0.0003); swing 0.6626/0.6618 Hz (+0.12 %); largest gap of any speed 0.0018 Hz | 0.02 Hz, 0.05 Hz, 5 % | pass |
| S09: our phase-locked loop off (like for like) | settled 59.3113/59.3113 Hz (+0.0000); lowest 59.0866/59.0864 (+0.0002); swing 0.6626/0.6618 Hz (+0.12 %); largest gap of any speed 0.0010 Hz | 0.02 Hz, 0.05 Hz, 5 % (reported) | reported |
| S09: ANDES 10 ms against 5 ms, 12 s | average frequency differs by at most 6.4e-05 Hz | reported | reported |

## V8: Linear model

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
| 400 MW loss, all generators, 48 points | lowest 59.628 Hz (R67), median 59.644; below 59.5 Hz: 0; out of step: 0; plant trips: 0; a valve reaches its limit: 0; largest angle change 10.8 deg (R13), median 10.3 | reported; stop and ask if a loss falls below 59.5 Hz or a generator loses synchronism | reported |
| 400 MW loss, 35 and 36 off, 48 points | lowest 59.575 Hz (R04), median 59.594; below 59.5 Hz: 0; out of step: 0; plant trips: 0; a valve reaches its limit: 3; largest angle change 12.8 deg (R06), median 10.4 | reported; stop and ask if a loss falls below 59.5 Hz or a generator loses synchronism | reported |
| short circuit, all generators, 48 points | highest 60.098 Hz (R41), median 60.073, lowest 60.000; below 59.5 Hz: 0; out of step: 0; plant trips: 0; a valve reaches its limit: 0; largest angle change 55.5 deg (R93), median 40.8 | reported; stop and ask if a loss falls below 59.5 Hz or a generator loses synchronism | reported |
| short circuit, 35 and 36 off, 48 points | highest 60.126 Hz (R02), median 60.081, lowest 60.000; below 59.5 Hz: 0; out of step: 0; plant trips: 0; a valve reaches its limit: 0; largest angle change 44.8 deg (R02), median 28.8 | reported; stop and ask if a loss falls below 59.5 Hz or a generator loses synchronism | reported |
| protection with a true average over one cycle: dip of 0.5 p.u., 0.15 s, all generators, 48 points | plant 16 trips at 0, plant 6 at 0 points; lowest 59.934 Hz (R67), median 60.000; below 59.5 Hz: 0; out of step: 0; largest angle change 23.6 deg (R41) | reported | reported |
| protection with a true average over one cycle: dip of 0.5 p.u., 0.15 s, 35 and 36 off, 48 points | plant 16 trips at 11, plant 6 at 0 points; lowest 58.884 Hz (R76), median 60.000; below 59.5 Hz: 11; out of step: 0; largest angle change 47.1 deg (R60) | reported | reported |
| protection with a true average over one cycle: short circuit, all generators, 48 points | plant 16 trips at 48, plant 6 at 0 points; lowest 58.977 Hz (R19), median 59.349; below 59.5 Hz: 48; out of step: 0; largest angle change 48.0 deg (R93) | reported | reported |
| protection with a true average over one cycle: short circuit, 35 and 36 off, 48 points | plant 16 trips at 48, plant 6 at 6 points; lowest 57.813 Hz (R40), median 59.093; below 59.5 Hz: 47; out of step: 0; largest angle change 95.8 deg (R40) | reported | reported |
| points that cannot start | 0: none | reported | reported |

## Side runs (reported)

| Case | Measured | Mark | Result |
|---|---|---|---|
| standard: T09_Q_dip16 | largest angle change 11.74 deg, lowest 60.000, highest 60.048 Hz, out of step None, trips [None, None] | reported | reported |
| standard: T09_Q_short16 | largest angle change 41.16 deg, lowest 60.000, highest 60.060 Hz, out of step None, trips [None, None] | reported | reported |
| standard: S09_Q_dip16 | largest angle change 14.32 deg, lowest 60.000, highest 60.055 Hz, out of step None, trips [None, None] | reported | reported |
| standard: S09_Q_short16 | largest angle change 22.18 deg, lowest 60.000, highest 60.057 Hz, out of step None, trips [None, None] | reported | reported |
| return 1 p.u. per second: T09_Q_dip16 | largest angle change 11.29 deg, lowest 60.000, highest 60.042 Hz, out of step None, trips [None, None] | reported | reported |
| return 1 p.u. per second: T09_Q_short16 | largest angle change 38.77 deg, lowest 59.869, highest 60.064 Hz, out of step None, trips [None, None] | reported | reported |
| return 1 p.u. per second: S09_Q_dip16 | largest angle change 13.80 deg, lowest 60.000, highest 60.048 Hz, out of step None, trips [None, None] | reported | reported |
| return 1 p.u. per second: S09_Q_short16 | largest angle change 34.15 deg, lowest 59.863, highest 60.056 Hz, out of step None, trips [None, None] | reported | reported |
| loads are impedances below 0.5 p.u.: T09_Q_dip16 | largest angle change 11.74 deg, lowest 60.000, highest 60.048 Hz, out of step None, trips [None, None] | reported | reported |
| loads are impedances below 0.5 p.u.: T09_Q_short16 | largest angle change 41.90 deg, lowest 60.000, highest 60.060 Hz, out of step None, trips [None, None] | reported | reported |
| loads are impedances below 0.5 p.u.: S09_Q_dip16 | largest angle change 14.35 deg, lowest 60.000, highest 60.055 Hz, out of step None, trips [None, None] | reported | reported |
| loads are impedances below 0.5 p.u.: S09_Q_short16 | largest angle change 24.12 deg, lowest 60.000, highest 60.061 Hz, out of step None, trips [None, None] | reported | reported |
| loads are impedances below 0.7 p.u.: T09_Q_dip16 | largest angle change 13.53 deg, lowest 60.000, highest 60.056 Hz, out of step None, trips [None, None] | reported | reported |
| loads are impedances below 0.7 p.u.: T09_Q_short16 | largest angle change 42.20 deg, lowest 60.000, highest 60.063 Hz, out of step None, trips [None, None] | reported | reported |
| loads are impedances below 0.7 p.u.: S09_Q_dip16 | largest angle change 17.11 deg, lowest 60.000, highest 60.068 Hz, out of step None, trips [None, None] | reported | reported |
| loads are impedances below 0.7 p.u.: S09_Q_short16 | largest angle change 25.67 deg, lowest 60.000, highest 60.072 Hz, out of step None, trips [None, None] | reported | reported |
| protection reads almost without averaging (2 ms): T09_Q_dip16 | largest angle change 11.74 deg, lowest 60.000, highest 60.048 Hz, out of step None, trips [None, None] | reported | reported |
| protection reads almost without averaging (2 ms): T09_Q_short16 | largest angle change 44.15 deg, lowest 59.015, highest 60.048 Hz, out of step None, trips [None, 1.1] | reported | reported |
| protection reads almost without averaging (2 ms): S09_Q_dip16 | largest angle change 14.32 deg, lowest 60.000, highest 60.055 Hz, out of step None, trips [None, None] | reported | reported |
| protection reads almost without averaging (2 ms): S09_Q_short16 | largest angle change 72.56 deg, lowest 58.944, highest 60.057 Hz, out of step None, trips [None, 1.1] | reported | reported |
| collector value of the source taken on 100 MVA instead of the plant rating: T09_Q_dip16 | largest angle change 11.83 deg, lowest 59.933, highest 60.047 Hz, out of step None, trips [None, None] | reported | reported |
| collector value of the source taken on 100 MVA instead of the plant rating: T09_Q_short16 | largest angle change 40.06 deg, lowest 60.000, highest 60.048 Hz, out of step None, trips [None, None] | reported | reported |
| collector value of the source taken on 100 MVA instead of the plant rating: S09_Q_dip16 | largest angle change 14.40 deg, lowest 59.910, highest 60.053 Hz, out of step None, trips [None, None] | reported | reported |
| collector value of the source taken on 100 MVA instead of the plant rating: S09_Q_short16 | largest angle change 20.52 deg, lowest 59.935, highest 60.057 Hz, out of step None, trips [None, None] | reported | reported |
| standard: T09_Q_loss400 | lowest 59.6477 Hz, largest angle change 9.49 deg | reported | reported |
| standard: S09_Q_loss400 | lowest 59.6012 Hz, largest angle change 9.15 deg | reported | reported |
| temporary droop 0.42 (rule on the 1,200 MVA of the plant): T09_Q_loss400 | lowest 59.6454 Hz, largest angle change 9.57 deg | reported | reported |
| temporary droop 0.42 (rule on the 1,200 MVA of the plant): S09_Q_loss400 | lowest 59.5979 Hz, largest angle change 9.24 deg | reported | reported |
| temporary droop 0.46 (average of the source): T09_Q_loss400 | lowest 59.6443 Hz, largest angle change 9.61 deg | reported | reported |
| temporary droop 0.46 (average of the source): S09_Q_loss400 | lowest 59.5964 Hz, largest angle change 9.28 deg | reported | reported |
| protection with a true average over one cycle: T09_Q_dip16 | trips [None, None], lowest 60.000 Hz, largest angle change 11.74 deg, out of step None | reported | reported |
| protection with a true average over one cycle: T09_Q_short16 | trips [None, 1.116], lowest 59.015 Hz, largest angle change 44.63 deg, out of step None | reported | reported |
| protection with a true average over one cycle: T09_V_dip16 | trips [None, None], lowest 60.000 Hz, largest angle change 11.38 deg, out of step None | reported | reported |
| protection with a true average over one cycle: T09_V_short16 | trips [None, 1.116], lowest 58.966 Hz, largest angle change 42.92 deg, out of step None | reported | reported |
| protection with a true average over one cycle: S09_Q_dip16 | trips [None, None], lowest 60.000 Hz, largest angle change 14.32 deg, out of step None | reported | reported |
| protection with a true average over one cycle: S09_Q_short16 | trips [None, 1.114], lowest 58.944 Hz, largest angle change 72.87 deg, out of step None | reported | reported |
| protection with a true average over one cycle: S09_V_dip16 | trips [None, 1.166], lowest 58.883 Hz, largest angle change 46.20 deg, out of step None | reported | reported |
| protection with a true average over one cycle: S09_V_short16 | trips [None, 1.114], lowest 58.904 Hz, largest angle change 71.54 deg, out of step None | reported | reported |
| the same, plant controls twice as fast (lags 0.01 s): T09_Q_dip16 | trips [None, None], lowest 60.000 Hz, largest angle change 11.68 deg, out of step None | reported | reported |
| the same, plant controls twice as fast (lags 0.01 s): T09_Q_short16 | trips [None, 1.116], lowest 59.015 Hz, largest angle change 44.20 deg, out of step None | reported | reported |
| the same, plant controls twice as fast (lags 0.01 s): T09_V_dip16 | trips [None, None], lowest 60.000 Hz, largest angle change 11.49 deg, out of step None | reported | reported |
| the same, plant controls twice as fast (lags 0.01 s): T09_V_short16 | trips [None, 1.116], lowest 58.966 Hz, largest angle change 42.53 deg, out of step None | reported | reported |
| the same, plant controls twice as fast (lags 0.01 s): S09_Q_dip16 | trips [None, None], lowest 60.000 Hz, largest angle change 14.29 deg, out of step None | reported | reported |
| the same, plant controls twice as fast (lags 0.01 s): S09_Q_short16 | trips [None, 1.114], lowest 58.944 Hz, largest angle change 72.48 deg, out of step None | reported | reported |
| the same, plant controls twice as fast (lags 0.01 s): S09_V_dip16 | trips [None, None], lowest 60.000 Hz, largest angle change 13.74 deg, out of step None | reported | reported |
| the same, plant controls twice as fast (lags 0.01 s): S09_V_short16 | trips [None, 1.114], lowest 58.904 Hz, largest angle change 71.22 deg, out of step None | reported | reported |
| voltage after the event: T09 dip16, plant 6 | converters: peak 1.15 p.u., 0 ms above 1.2, 0 ms above 1.3; 345 kV bus: peak 1.12, 0 ms above 1.2; highest value the protection reads 1.07; true average over one cycle: highest 1.12, 0 ms above 1.2 | reported | reported |
| voltage after the event: T09 dip16, plant 16 | converters: peak 1.29 p.u., 24 ms above 1.2, 0 ms above 1.3; 345 kV bus: peak 1.19, 0 ms above 1.2; highest value the protection reads 1.09; true average over one cycle: highest 1.18, 0 ms above 1.2 | reported | reported |
| voltage after the event: S09 dip16, plant 6 | converters: peak 1.15 p.u., 0 ms above 1.2, 0 ms above 1.3; 345 kV bus: peak 1.12, 0 ms above 1.2; highest value the protection reads 1.07; true average over one cycle: highest 1.12, 0 ms above 1.2 | reported | reported |
| voltage after the event: S09 dip16, plant 16 | converters: peak 1.29 p.u., 22 ms above 1.2, 0 ms above 1.3; 345 kV bus: peak 1.20, 0 ms above 1.2; highest value the protection reads 1.08; true average over one cycle: highest 1.18, 0 ms above 1.2 | reported | reported |
| voltage after the event: T09 short16, plant 6 | converters: peak 1.25 p.u., 19 ms above 1.2, 0 ms above 1.3; 345 kV bus: peak 1.19, 0 ms above 1.2; highest value the protection reads 1.08; true average over one cycle: highest 1.18, 0 ms above 1.2 | reported | reported |
| voltage after the event: T09 short16, plant 16 | converters: peak 1.51 p.u., 45 ms above 1.2, 28 ms above 1.3; 345 kV bus: peak 1.33, 29 ms above 1.2; highest value the protection reads 1.12; true average over one cycle: highest 1.31, 23 ms above 1.2 | reported | reported |
| voltage after the event: S09 short16, plant 6 | converters: peak 1.27 p.u., 20 ms above 1.2, 0 ms above 1.3; 345 kV bus: peak 1.21, 8 ms above 1.2; highest value the protection reads 1.08; true average over one cycle: highest 1.20, 0 ms above 1.2 | reported | reported |
| voltage after the event: S09 short16, plant 16 | converters: peak 1.60 p.u., 42 ms above 1.2, 29 ms above 1.3; 345 kV bus: peak 1.43, 30 ms above 1.2; highest value the protection reads 1.13; true average over one cycle: highest 1.40, 25 ms above 1.2 | reported | reported |

## Computing time (reported)

| Case | Measured | Mark | Result |
|---|---|---|---|
| 3 runs of 20 s together, one process, step 2 ms | 43.2 s | reported | reported |
| 20 s run alone, step 2 ms | 36.7 s | reported | reported |
| batches of 64, four processes, step 2 ms, whole 20 s | 4.68 s per run in one process; 3079 runs per hour | reported | reported |
| 3 runs of 20 s together, one process, step 5 ms | 19.6 s | reported | reported |
| 20 s run alone, step 5 ms | 16.8 s | reported | reported |
| batches of 24, four processes, step 5 ms, whole 20 s | 2.72 s per run in one process; 5292 runs per hour | reported | reported |
| batches of 64, four processes, step 5 ms, whole 20 s | 2.00 s per run in one process; 7189 runs per hour | reported | reported |
| batches of 256, four processes, step 5 ms, whole 20 s | 1.61 s per run in one process; 8960 runs per hour | reported | reported |

## Files of the full run

Started 2026-12-29 23:17:44, finished 2026-12-30 00:53:02. Files unchanged during the run: True.

| File | SHA-256 |
|---|---|
| grid_v1/andes_check.py | 69406aa84f162510d0d18e2c18ece947f1618c5769beddf0aff50f68bfa95d43 |
| grid_v1/andes_data.py | 11186a1ad4237ea7aa7dbf52cd4334b6874df508d2de97c40ecd69ea20a65ef3 |
| grid_v1/check_simulink.py | c757e5fe6dfd80a304b277655e86f34847cbec5cc1cc03d1db6c2c7b7e881ff5 |
| grid_v1/export_data.py | f2a37bc901079468924cfa7fb749bfb939415498395b970c797535ae6dc6079d |
| grid_v1/gridv1.py | 64abda3436cdb1c733e9415c4dd1a2cd9723f32a8a0b3276743d9b03734cbbba |
| grid_v1/plots.py | 1107ab2b5d1de9d4c8cf4105888f1384b8f67886b1537406a975966efa4f17c5 |
| grid_v1/report.py | 87df7fee274dad11380e795c84e17149b8e09ac47fa04b050343ac374557b441 |
| grid_v1/run_checks.py | 6672ffbd75b4ba03df1825e699af9201f4d3a8f2e2e9ae6e9b80a25a37c2f914 |
| step4_grid/measure.py | a6610d254d0f3b4f1687611a39a78c06d5ce02c71143011e2c4cef207208f822 |
| step2_points/grid.py | b3d1251e630c83f52c1a4e3493bb06b8b538490e05dc2a8204287c09c6c10ecb |
| step1_rebuild/model39.py | 5d8afd368e08992a9d9b09ebff808243e07a276441f1e14a6f45c01bf2060206 |
| model/wc_build.m | a7e2911f13fdf3e657eda7ccb2dddaaaf5207b2e76fd5440643099f862cbac96 |
| model/wc_case.m | 89f65322f39c3a013cd736ec6fef19e5fb1176960be0257668759a0f99939cc6 |
| model/wc_checks.m | abec5aed159bdc3bf934c9929e6c47c23a054fdc15d92b23a95cab3f4b3049ce |
| model/wc_run.m | 196b93c1391b8ffb41f204cedc246754bbbb14e1b23cd0eb2f5f588f41e92534 |
| model/wc_data.json | e8c3a05acc24fdd3e3c4eddb3710a83e048cdff95b9a8bd036ed1eba0d74698c |
| model/thesis_wc.slx | 674e83ca2ab17f6404b5def7963faf2fe3dc2255fd7a258ada50e86724ba83fb |
