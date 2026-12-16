# X240 measured attempts

Times are seconds, sizes are GiB. See [method](method.md) for definitions and exclusions. Rows without a completed status are resource observations only. Job totals include setup, private prerequisite builds and all arms. The [records](measured.json) include the source log path and SHA-256 for each attempt.

Slurm elapsed and batch TotalCPU ([initial](batch16.txt), [final](batch16b.txt)) are hh:mm:ss or mm:ss.sss. Prebuild and experiment are separate GNU time records. MaxRSS is the Slurm batch step. Each restart row covers the last attempt only. Job 33144395 shows the cancelled restart in accounting. Its log is from the prior preemption. A failed job can include completed comparisons and an incomplete arm. The private cubic audit is [checked explicitly](analyze.py) against both printed names and their full lists of axioms.

| Job | Mode | Node | Restarts | Cores | GiB requested | Status | Elapsed | TotalCPU | Batch MaxRSS | Prebuild wall / CPU | Experiment wall / CPU |
|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 33142747 | half | node1927 | 0 | 8 | 256 | file quota during prebuild | 00:07:03 | 04:39.969 | 10.575 | — | — |
| 33142749 | Bound | node3302 | 0 | 8 | 96 | file quota during prebuild | 00:06:58 | 04:01.487 | 11.600 | — | — |
| 33142751 | Full | node4504 | 0 | 8 | 96 | file quota during prebuild | 00:06:57 | 04:07.705 | 11.170 | — | — |
| 33142753 | Half | node2118 | 0 | 8 | 96 | file quota during prebuild | 00:03:19 | 01:57.950 | 11.228 | — | — |
| 33143664 | columns | node2307 | 1 | 8 | 128 | COMPLETED | 01:00:01 | 54:15.529 | 15.559 | 1945.64 / 2124.36 | 1601.95 / 1118.85 |
| 33143668 | algebra | node2640 | 0 | 8 | 128 | COMPLETED | 01:50:08 | 01:55:01 | 32.184 | 2566.38 / 2973.72 | 3983.40 / 3919.59 |
| 33143670 | slices | node3200 | 0 | 8 | 160 | COMPLETED | 01:35:19 | 01:35:28 | 17.832 | 3330.53 / 3700.49 | 2332.69 / 2020.04 |
| 33144395 | pilot | None assigned | 1 | 0 | 256 | preempted, pending restart cancelled | 00:00:00 | — | — | 49.24 / 7.17 | — |
| 33144404 | half | node3505 | 0 | 8 | 256 | FAILED | 01:44:35 | 01:31:23 | 124.522 | 897.03 / 670.55 | 5322.68 / 4803.33 |
| 33144405 | Bound | node3201 | 0 | 8 | 96 | COMPLETED | 00:38:57 | 25:47.195 | 16.433 | 824.77 / 546.46 | 1455.12 / 992.87 |
| 33144407 | Full | node3505 | 0 | 8 | 96 | COMPLETED | 00:58:00 | 44:11.724 | 14.644 | 1566.18 / 1181.49 | 1857.75 / 1461.48 |
| 33144409 | Half | node3507 | 0 | 8 | 96 | COMPLETED | 00:28:04 | 20:24.085 | 15.091 | 805.94 / 610.23 | 819.49 / 605.49 |
| 33144784 | before | node2414 | 0 | 8 | 256 | FAILED | 00:34:00 | 27:41.237 | 18.772 | 411.72 / 476.14 | 1585.33 / 1178.59 |
| 33145228 | profiles | node2501 | 0 | 8 | 192 | COMPLETED | 01:21:33 | 01:32:08 | 17.750 | 3105.98 / 3792.27 | 1739.38 / 1728.42 |
| 33146956 | repilot | node3512 | 0 | 4 | 256 | FAILED | 00:51:12 | 44:21.458 | 182.028 | 20.60 / 4.53 | 3001.56 / 2648.06 |
| 33272142 | longU | node1621 | 1 | 8 | 320 | FAILED | 03:17:14 | 03:12:36 | 137.487 | 978.04 / 805.76 | 10808.03 / 10737.51 |
| 33272146 | longV | node2314 | 2 | 8 | 320 | FAILED | 03:18:26 | 03:12:12 | 139.497 | 1043.62 / 786.17 | 10809.88 / 10732.10 |
| 33273070 | clip | node1909 | 0 | 8 | 128 | COMPLETED | 00:14:11 | 08:11.098 | 19.272 | 204.74 / 120.58 | 596.06 / 359.62 |
| 33273073 | stack | node2809 | 1 | 4 | 384 | COMPLETED | 01:52:20 | 01:46:06 | 376.438 | 22.04 / 5.81 | 6671.59 / 6350.16 |

## columns · 33143664

AMD EPYC 7543 32-Core Processor on node2307, 8 logical CPUs allowed. Lake prebuild with 8 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| BoundBU22-one-8-0 | 8 | 1/1 | ok | 47.17 | 36.96 | 6.908 |
| BoundBU22-files-8-0 | 8 | 4/4 | ok | 71.44 | 48.30 | 4.111 |
| BoundBU31-one-8-0 | 8 | 1/1 | ok | 45.36 | 39.84 | 7.463 |
| BoundBU31-files-8-0 | 8 | 4/4 | ok | 75.96 | 52.16 | 4.291 |
| BoundBV31-one-8-0 | 8 | 1/1 | ok | 37.28 | 30.88 | 6.013 |
| BoundBV31-files-8-0 | 8 | 4/4 | ok | 66.47 | 43.33 | 3.530 |
| BoundBV40-one-8-0 | 8 | 1/1 | ok | 35.45 | 29.14 | 5.606 |
| BoundBV40-files-8-0 | 8 | 4/4 | ok | 64.98 | 40.54 | 3.599 |
| FullPU05-one-8-0 | 8 | 1/1 | ok | 29.48 | 20.52 | 4.526 |
| FullPU05-files-8-0 | 8 | 4/4 | ok | 51.44 | 23.91 | 2.470 |
| FullPU14-one-8-0 | 8 | 1/1 | ok | 36.35 | 29.55 | 5.856 |
| FullPU14-files-8-0 | 8 | 4/4 | ok | 63.86 | 34.20 | 3.118 |
| FullPU23-one-8-0 | 8 | 1/1 | ok | 48.61 | 40.06 | 7.585 |
| FullPU23-files-8-0 | 8 | 4/4 | ok | 75.70 | 48.09 | 4.020 |
| FullPU32-one-8-0 | 8 | 1/1 | ok | 57.89 | 51.41 | 8.858 |
| FullPU32-files-8-0 | 8 | 4/4 | ok | 86.82 | 58.40 | 4.836 |
| FullPU41-one-8-0 | 8 | 1/1 | ok | 58.49 | 51.15 | 8.850 |
| FullPU41-files-8-0 | 8 | 4/4 | ok | 94.93 | 68.34 | 4.578 |
| FullPV14-one-8-0 | 8 | 1/1 | ok | 31.25 | 24.37 | 5.101 |
| FullPV14-files-8-0 | 8 | 4/4 | ok | 56.08 | 28.18 | 2.733 |
| FullPV23-one-8-0 | 8 | 1/1 | ok | 38.08 | 31.17 | 6.207 |
| FullPV23-files-8-0 | 8 | 4/4 | ok | 64.85 | 36.94 | 3.429 |
| FullPV32-one-8-0 | 8 | 1/1 | ok | 44.06 | 37.80 | 7.209 |
| FullPV32-files-8-0 | 8 | 4/4 | ok | 72.87 | 45.66 | 4.028 |
| FullPV41-one-8-0 | 8 | 1/1 | ok | 44.41 | 38.49 | 7.120 |
| FullPV41-files-8-0 | 8 | 4/4 | ok | 74.76 | 48.31 | 3.903 |
| FullPV50-one-8-0 | 8 | 1/1 | ok | 41.80 | 35.16 | 6.716 |
| FullPV50-files-8-0 | 8 | 4/4 | ok | 80.40 | 43.11 | 3.714 |

## algebra · 33143668

Intel(R) Xeon(R) Platinum 8462Y+ on node2640, 16 logical CPUs allowed. Lake prebuild with 8 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| high42-one-8-0 | 8 | 1/1 | ok | 88.07 | 84.50 | 3.716 |
| high42-files-8-0 | 8 | 2/2 | ok | 119.86 | 108.52 | 3.190 |
| slow-one-8-0 | 8 | 1/1 | ok | 11.73 | 2.08 | 1.626 |
| slow-split-8-0 | 8 | 1/1 | ok | 8.32 | 2.14 | 1.643 |
| regular-one-8-0 | 8 | 1/1 | ok | 14.34 | 8.33 | 1.774 |
| regular-split-8-0 | 8 | 1/1 | ok | 10.63 | 8.35 | 1.770 |
| early-one-8-0 | 8 | 1/1 | ok | 135.07 | 179.28 | 3.135 |
| early-split-8-0 | 8 | 1/1 | ok | 64.25 | 203.24 | 3.295 |
| N13-one-8-0 | 8 | 1/1 | ok | 160.35 | 156.38 | 5.977 |
| N13-files-8-0 | 8 | 5/5 | ok | 168.89 | 143.47 | 3.130 |
| L22-one-8-0 | 8 | 1/1 | ok | 188.30 | 185.60 | 5.673 |
| L22-files-8-0 | 8 | 5/5 | ok | 176.91 | 148.38 | 2.672 |
| N31-one-8-0 | 8 | 1/1 | ok | 571.28 | 569.63 | 16.584 |
| N31-files-8-0 | 8 | 9/9 | ok | 473.25 | 431.98 | 4.260 |
| N22-one-8-0 | 8 | 1/1 | ok | 272.61 | 269.31 | 9.822 |
| N22-files-8-0 | 8 | 9/9 | ok | 320.34 | 281.57 | 3.496 |
| R43-one-8-0 | 8 | 1/1 | ok | 582.17 | 581.98 | 19.302 |
| R43-files-8-0 | 8 | 15/15 | ok | 613.12 | 548.93 | 3.688 |

## slices · 33143670

INTEL(R) XEON(R) PLATINUM 8580 on node3200, 16 logical CPUs allowed. Lake prebuild with 8 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| N22-one-8-0 | 8 | 1/1 | ok | 56.79 | 47.83 | 3.504 |
| N22-split-8-0 | 8 | 1/1 | ok | 36.26 | 44.55 | 2.954 |
| N31-one-8-0 | 8 | 1/1 | ok | 83.83 | 77.86 | 3.644 |
| N31-split-8-0 | 8 | 1/1 | ok | 64.81 | 71.62 | 3.128 |
| f4-one-8-0 | 8 | 1/1 | ok | 128.61 | 121.32 | 4.728 |
| f4-split-8-0 | 8 | 1/1 | ok | 106.28 | 114.81 | 4.392 |
| R42-one-8-0 | 8 | 1/1 | ok | 188.21 | 180.51 | 4.421 |
| R42-split-8-0 | 8 | 1/1 | ok | 170.37 | 177.05 | 4.125 |
| f3-one-8-0 | 8 | 1/1 | ok | 28.25 | 21.54 | 2.676 |
| f3-split-8-0 | 8 | 1/1 | ok | 17.63 | 21.85 | 2.433 |
| R40-one-8-0 | 8 | 1/1 | ok | 391.26 | 383.73 | 4.557 |
| R40-split-8-0 | 8 | 1/1 | ok | 388.57 | 386.95 | 4.398 |
| N40-one-8-0 | 8 | 1/1 | ok | 45.30 | 38.25 | 2.672 |
| N40-split-8-0 | 8 | 1/1 | ok | 35.87 | 36.56 | 2.521 |
| N21-one-8-0 | 8 | 1/1 | ok | 16.75 | 10.00 | 2.072 |
| N21-split-8-0 | 8 | 1/1 | ok | 12.43 | 10.51 | 2.025 |
| L22-one-8-0 | 8 | 1/1 | ok | 37.19 | 30.39 | 2.433 |
| L22-split-8-0 | 8 | 1/1 | ok | 31.35 | 30.04 | 2.366 |
| L13-one-8-0 | 8 | 1/1 | ok | 21.54 | 14.32 | 2.206 |
| L13-split-8-0 | 8 | 1/1 | ok | 17.14 | 13.79 | 2.144 |
| N04-one-8-0 | 8 | 1/1 | ok | 15.24 | 8.15 | 1.966 |
| N04-split-8-0 | 8 | 1/1 | ok | 13.13 | 7.76 | 1.923 |
| N30-one-8-0 | 8 | 1/1 | ok | 12.73 | 6.06 | 1.888 |
| N30-split-8-0 | 8 | 1/1 | ok | 10.73 | 6.68 | 1.846 |
| W22-one-8-0 | 8 | 1/1 | ok | 13.43 | 6.58 | 1.925 |
| W22-split-8-0 | 8 | 1/1 | ok | 11.94 | 6.94 | 1.903 |
| W13-one-8-0 | 8 | 1/1 | ok | 13.94 | 7.17 | 1.904 |
| W13-split-8-0 | 8 | 1/1 | ok | 12.43 | 7.41 | 1.884 |
| L12-one-8-0 | 8 | 1/1 | ok | 11.03 | 4.32 | 1.796 |
| L12-split-8-0 | 8 | 1/1 | ok | 9.32 | 5.26 | 1.825 |
| L31-one-8-0 | 8 | 1/1 | ok | 24.66 | 17.94 | 2.049 |
| L31-split-8-0 | 8 | 1/1 | ok | 24.26 | 18.16 | 2.032 |
| N12-one-8-0 | 8 | 1/1 | ok | 11.83 | 4.22 | 1.815 |
| N12-split-8-0 | 8 | 1/1 | ok | 11.53 | 4.64 | 1.812 |
| f2-one-8-0 | 8 | 1/1 | ok | 10.13 | 2.83 | 1.733 |
| f2-split-8-0 | 8 | 1/1 | ok | 9.42 | 3.52 | 1.750 |
| N03-one-8-0 | 8 | 1/1 | ok | 11.13 | 3.84 | 1.795 |
| N03-split-8-0 | 8 | 1/1 | ok | 9.93 | 4.40 | 1.790 |
| L21-one-8-0 | 8 | 1/1 | ok | 10.33 | 3.53 | 1.750 |
| L21-split-8-0 | 8 | 1/1 | ok | 9.43 | 4.03 | 1.757 |
| W21-one-8-0 | 8 | 1/1 | ok | 9.93 | 3.22 | 1.760 |
| W21-split-8-0 | 8 | 1/1 | ok | 9.32 | 3.70 | 1.760 |
| W12-one-8-0 | 8 | 1/1 | ok | 10.03 | 2.74 | 1.740 |
| W12-split-8-0 | 8 | 1/1 | ok | 9.53 | 3.22 | 1.734 |
| N02-one-8-0 | 8 | 1/1 | ok | 9.02 | 2.01 | 1.699 |
| N02-split-8-0 | 8 | 1/1 | ok | 8.92 | 2.45 | 1.706 |
| W30-one-8-0 | 8 | 1/1 | ok | 9.43 | 2.46 | 1.716 |
| W30-split-8-0 | 8 | 1/1 | ok | 8.72 | 2.95 | 1.736 |
| N20-one-8-0 | 8 | 1/1 | ok | 9.02 | 2.07 | 1.690 |
| N20-split-8-0 | 8 | 1/1 | ok | 8.72 | 2.61 | 1.706 |
| L03-one-8-0 | 8 | 1/1 | ok | 8.93 | 2.29 | 1.718 |
| L03-split-8-0 | 8 | 1/1 | ok | 8.42 | 2.52 | 1.723 |
| L11-one-8-0 | 8 | 1/1 | ok | 8.32 | 1.72 | 1.668 |
| L11-split-8-0 | 8 | 1/1 | ok | 8.13 | 1.95 | 1.678 |
| W03-one-8-0 | 8 | 1/1 | ok | 8.52 | 2.00 | 1.694 |
| W03-split-8-0 | 8 | 1/1 | ok | 8.72 | 2.39 | 1.708 |
| N11-one-8-0 | 8 | 1/1 | ok | 8.42 | 1.66 | 1.677 |
| N11-split-8-0 | 8 | 1/1 | ok | 8.42 | 1.80 | 1.680 |
| L02-one-8-0 | 8 | 1/1 | ok | 8.32 | 1.55 | 1.666 |
| L02-split-8-0 | 8 | 1/1 | ok | 8.22 | 1.62 | 1.672 |
| W11-one-8-0 | 8 | 1/1 | ok | 8.22 | 1.51 | 1.665 |
| W11-split-8-0 | 8 | 1/1 | ok | 8.02 | 1.55 | 1.671 |

## pilot · 33144395

AMD EPYC 7513 32-Core Processor on node2633, 4 logical CPUs allowed. Lake prebuild with 4 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| lead-one-1-0 | 1 | 1/1 | error | 108.29 | 78.56 | 13.576 |
| lead-files-1-0 | 1 | 2/2 | ok | 17.17 | 4.06 | 1.398 |
| det-one-1-0 | 1 | 1/1 | error | 178.81 | 172.01 | 30.764 |
| det-files-1-0 | 1 | 3/3 | error | 29.35 | 5.27 | 1.080 |

## half · 33144404

INTEL(R) XEON(R) PLATINUM 8562Y+ on node3505, 16 logical CPUs allowed. Lake prebuild with 8 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| inputs | 8 | 1/1 | ok | 23.36 | 20.44 | 2.710 |
| transfer-files-1-0 | 1 | 3/3 | ok | 45.59 | 27.85 | 2.890 |
| transfer-joined-1-0 | 1 | 1/1 | ok | 33.37 | 27.36 | 2.902 |
| transfer-one-1-0 | 1 | 1/1 | ok | 27.56 | 20.06 | 5.291 |
| transfer-one-8-1 | 8 | 1/1 | ok | 25.46 | 20.05 | 5.309 |
| transfer-joined-8-1 | 8 | 1/1 | ok | 32.66 | 25.82 | 2.923 |
| transfer-files-8-1 | 8 | 3/3 | ok | 42.28 | 27.28 | 2.909 |
| raw-imports-8-0 | 8 | 1/1 | ok | 6.21 | 1.07 | 1.549 |
| raw-U-8-0 | 8 | 1/1 | wall-limit | 1000.39 | 995.43 | 116.918 |
| raw-V-8-0 | 8 | 1/1 | wall-limit | 1000.54 | 994.76 | 115.003 |
| end-split-8-0 | 8 | 75/75 | ok | 3079.89 | 2634.60 | 7.450 |

## Bound · 33144405

INTEL(R) XEON(R) PLATINUM 8580 on node3201, 16 logical CPUs allowed. Lake prebuild with 8 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| BoundBWL-imports-1-0 | 1 | 1/1 | ok | 9.52 | 1.14 | 1.306 |
| BoundBWL-imports-8-1 | 8 | 1/1 | ok | 7.62 | 1.03 | 1.350 |
| BoundBWL-files-1-0 | 1 | 5/5 | ok | 73.46 | 40.04 | 2.701 |
| BoundBWL-joined-1-0 | 1 | 1/1 | ok | 43.09 | 36.62 | 3.150 |
| BoundBWL-one-1-0 | 1 | 1/1 | ok | 41.60 | 34.20 | 5.818 |
| BoundBWL-one-8-1 | 8 | 1/1 | ok | 35.88 | 35.02 | 5.837 |
| BoundBWL-joined-8-1 | 8 | 1/1 | ok | 38.19 | 37.74 | 3.177 |
| BoundBWL-files-8-1 | 8 | 5/5 | ok | 66.44 | 40.55 | 2.726 |
| BoundBWN-joined-1-0 | 1 | 1/1 | ok | 50.28 | 43.94 | 3.527 |
| BoundBWN-one-1-0 | 1 | 1/1 | ok | 46.27 | 39.43 | 6.685 |
| BoundBWN-files-1-0 | 1 | 5/5 | ok | 78.66 | 47.30 | 3.060 |
| BoundBWT-one-1-0 | 1 | 1/1 | ok | 24.65 | 18.38 | 3.976 |
| BoundBWT-files-1-0 | 1 | 2/2 | ok | 32.87 | 19.92 | 3.356 |
| BoundBWT-joined-1-0 | 1 | 1/1 | ok | 25.25 | 19.03 | 3.555 |
| BoundBWXL-files-1-0 | 1 | 5/5 | ok | 81.06 | 48.13 | 3.197 |
| BoundBWXL-joined-1-0 | 1 | 1/1 | ok | 51.28 | 44.44 | 3.682 |
| BoundBWXL-one-1-0 | 1 | 1/1 | ok | 49.40 | 41.23 | 6.892 |
| BoundBWXN-joined-1-0 | 1 | 1/1 | ok | 56.51 | 49.02 | 3.881 |
| BoundBWXN-one-1-0 | 1 | 1/1 | ok | 50.31 | 43.52 | 7.249 |
| BoundBWXN-files-1-0 | 1 | 5/5 | ok | 86.67 | 52.59 | 3.372 |
| BoundJacRes-one-1-0 | 1 | 1/1 | ok | 16.04 | 9.50 | 2.508 |
| BoundJacRes-files-1-0 | 1 | 4/4 | ok | 41.78 | 16.98 | 1.920 |
| BoundJacRes-joined-1-0 | 1 | 1/1 | ok | 20.24 | 13.97 | 2.086 |
| BoundLong-files-1-0 | 1 | 3/3 | ok | 28.97 | 10.94 | 1.727 |
| BoundLong-joined-1-0 | 1 | 1/1 | ok | 15.23 | 8.71 | 1.845 |
| BoundLong-one-1-0 | 1 | 1/1 | ok | 14.94 | 8.23 | 2.226 |
| BoundLongRes-joined-1-0 | 1 | 1/1 | ok | 42.48 | 36.24 | 3.087 |
| BoundLongRes-one-1-0 | 1 | 1/1 | ok | 34.87 | 28.11 | 5.549 |
| BoundLongRes-files-1-0 | 1 | 5/5 | ok | 71.64 | 40.09 | 2.864 |
| BoundMinorL-one-1-0 | 1 | 1/1 | ok | 13.73 | 7.33 | 2.441 |
| BoundMinorL-files-1-0 | 1 | 2/2 | ok | 21.54 | 9.48 | 2.103 |
| BoundMinorL-joined-1-0 | 1 | 1/1 | ok | 15.13 | 8.44 | 2.172 |
| BoundMinorN-files-1-0 | 1 | 2/2 | ok | 24.75 | 10.34 | 2.191 |
| BoundMinorN-joined-1-0 | 1 | 1/1 | ok | 15.53 | 9.10 | 2.281 |
| BoundMinorN-one-1-0 | 1 | 1/1 | ok | 14.93 | 8.49 | 2.618 |
| BoundMinorT-joined-1-0 | 1 | 1/1 | ok | 28.95 | 22.41 | 2.747 |
| BoundMinorT-one-1-0 | 1 | 1/1 | ok | 29.56 | 22.89 | 4.730 |
| BoundMinorT-files-1-0 | 1 | 4/4 | ok | 51.11 | 25.80 | 2.588 |

## Full · 33144407

INTEL(R) XEON(R) PLATINUM 8562Y+ on node3505, 16 logical CPUs allowed. Lake prebuild with 8 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| FullArcN-imports-1-0 | 1 | 1/1 | ok | 5.62 | 1.18 | 1.512 |
| FullArcN-imports-8-1 | 8 | 1/1 | ok | 5.92 | 1.15 | 1.521 |
| FullArcN-files-1-0 | 1 | 2/2 | ok | 28.68 | 19.24 | 2.607 |
| FullArcN-joined-1-0 | 1 | 1/1 | ok | 22.66 | 18.23 | 2.879 |
| FullArcN-one-1-0 | 1 | 1/1 | ok | 22.06 | 17.43 | 3.472 |
| FullArcN-one-8-1 | 8 | 1/1 | ok | 18.75 | 17.66 | 3.489 |
| FullArcN-joined-8-1 | 8 | 1/1 | ok | 19.56 | 18.37 | 2.906 |
| FullArcN-files-8-1 | 8 | 2/2 | ok | 25.47 | 19.77 | 2.611 |
| FullArcT-joined-1-0 | 1 | 1/1 | ok | 22.36 | 17.84 | 2.968 |
| FullArcT-one-1-0 | 1 | 1/1 | ok | 22.47 | 17.45 | 3.487 |
| FullArcT-files-1-0 | 1 | 2/2 | ok | 28.38 | 18.78 | 2.697 |
| FullBeforeWL-one-1-0 | 1 | 1/1 | ok | 38.70 | 34.29 | 6.765 |
| FullBeforeWL-files-1-0 | 1 | 6/6 | ok | 78.41 | 51.10 | 3.147 |
| FullBeforeWL-joined-1-0 | 1 | 1/1 | ok | 50.22 | 45.78 | 3.389 |
| FullBeforeWN-files-1-0 | 1 | 6/6 | ok | 88.06 | 61.45 | 3.472 |
| FullBeforeWN-joined-1-0 | 1 | 1/1 | ok | 62.95 | 58.80 | 3.769 |
| FullBeforeWN-one-1-0 | 1 | 1/1 | ok | 50.83 | 43.91 | 8.116 |
| FullBeforeWT-joined-1-0 | 1 | 1/1 | ok | 33.69 | 28.89 | 3.416 |
| FullBeforeWT-one-1-0 | 1 | 1/1 | ok | 30.59 | 25.98 | 4.924 |
| FullBeforeWT-files-1-0 | 1 | 3/3 | ok | 43.62 | 30.58 | 3.116 |
| FullBinormal-one-1-0 | 1 | 1/1 | ok | 17.85 | 13.21 | 2.901 |
| FullBinormal-files-1-0 | 1 | 2/2 | ok | 24.27 | 14.90 | 2.340 |
| FullBinormal-joined-1-0 | 1 | 1/1 | ok | 17.85 | 13.59 | 2.426 |
| FullFreeWind-files-1-0 | 1 | 6/6 | ok | 82.12 | 56.90 | 3.292 |
| FullFreeWind-joined-1-0 | 1 | 1/1 | ok | 55.83 | 51.62 | 3.565 |
| FullFreeWind-one-1-0 | 1 | 1/1 | ok | 43.11 | 38.67 | 7.569 |
| FullJac5-joined-1-0 | 1 | 1/1 | ok | 40.80 | 36.44 | 2.929 |
| FullJac5-one-1-0 | 1 | 1/1 | ok | 23.47 | 19.14 | 3.976 |
| FullJac5-files-1-0 | 1 | 5/5 | ok | 61.56 | 39.92 | 2.657 |
| FullLong5-one-1-0 | 1 | 1/1 | ok | 48.52 | 44.34 | 8.169 |
| FullLong5-files-1-0 | 1 | 6/6 | ok | 104.86 | 78.65 | 3.880 |
| FullLong5-joined-1-0 | 1 | 1/1 | ok | 77.68 | 73.18 | 4.175 |
| FullMinorL-files-1-0 | 1 | 3/3 | ok | 35.40 | 20.43 | 2.705 |
| FullMinorL-joined-1-0 | 1 | 1/1 | ok | 23.46 | 19.05 | 2.840 |
| FullMinorL-one-1-0 | 1 | 1/1 | ok | 18.95 | 14.43 | 3.495 |
| FullMinorN-joined-1-0 | 1 | 1/1 | ok | 28.07 | 23.51 | 3.281 |
| FullMinorN-one-1-0 | 1 | 1/1 | ok | 24.36 | 19.96 | 4.356 |
| FullMinorN-files-1-0 | 1 | 3/3 | ok | 38.92 | 25.63 | 3.088 |
| FullMinorT-one-1-0 | 1 | 1/1 | ok | 44.81 | 40.52 | 7.680 |
| FullMinorT-files-1-0 | 1 | 4/4 | ok | 67.09 | 49.57 | 3.564 |
| FullMinorT-joined-1-0 | 1 | 1/1 | ok | 50.83 | 46.59 | 3.775 |
| FullNormal-files-1-0 | 1 | 2/2 | ok | 24.38 | 15.02 | 2.209 |
| FullNormal-joined-1-0 | 1 | 1/1 | ok | 18.06 | 13.80 | 2.479 |
| FullNormal-one-1-0 | 1 | 1/1 | ok | 17.76 | 13.43 | 2.837 |
| FullWindN-joined-1-0 | 1 | 1/1 | ok | 26.77 | 20.40 | 3.086 |
| FullWindN-one-1-0 | 1 | 1/1 | ok | 25.38 | 19.27 | 3.791 |
| FullWindN-files-1-0 | 1 | 2/2 | ok | 30.09 | 21.43 | 2.787 |
| FullWindT-one-1-0 | 1 | 1/1 | ok | 24.67 | 20.43 | 4.055 |
| FullWindT-files-1-0 | 1 | 2/2 | ok | 32.09 | 23.27 | 3.109 |
| FullWindT-joined-1-0 | 1 | 1/1 | ok | 26.07 | 21.78 | 3.387 |

## Half · 33144409

INTEL(R) XEON(R) PLATINUM 8562Y+ on node3507, 16 logical CPUs allowed. Lake prebuild with 8 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| HalfArcN-imports-1-0 | 1 | 1/1 | ok | 12.02 | 1.08 | 1.477 |
| HalfArcN-imports-8-1 | 8 | 1/1 | ok | 7.92 | 1.01 | 1.527 |
| HalfArcN-files-1-0 | 1 | 3/3 | ok | 53.71 | 32.63 | 3.090 |
| HalfArcN-joined-1-0 | 1 | 1/1 | ok | 38.19 | 31.07 | 3.524 |
| HalfArcN-one-1-0 | 1 | 1/1 | ok | 35.98 | 29.05 | 5.240 |
| HalfArcN-one-8-1 | 8 | 1/1 | ok | 32.38 | 29.43 | 5.257 |
| HalfArcN-joined-8-1 | 8 | 1/1 | ok | 34.28 | 31.26 | 3.546 |
| HalfArcN-files-8-1 | 8 | 3/3 | ok | 48.10 | 33.27 | 3.097 |
| HalfArcT-joined-1-0 | 1 | 1/1 | ok | 35.08 | 27.98 | 3.310 |
| HalfArcT-one-1-0 | 1 | 1/1 | ok | 33.98 | 27.08 | 4.974 |
| HalfArcT-files-1-0 | 1 | 3/3 | ok | 50.91 | 29.87 | 2.869 |
| HalfJacRes-one-1-0 | 1 | 1/1 | ok | 27.25 | 21.26 | 5.068 |
| HalfJacRes-files-1-0 | 1 | 3/3 | ok | 67.33 | 49.84 | 4.429 |
| HalfJacRes-joined-1-0 | 1 | 1/1 | ok | 54.10 | 48.14 | 4.439 |
| HalfWindN-files-1-0 | 1 | 3/3 | ok | 57.73 | 37.02 | 3.401 |
| HalfWindN-joined-1-0 | 1 | 1/1 | ok | 41.49 | 34.95 | 3.863 |
| HalfWindN-one-1-0 | 1 | 1/1 | ok | 39.89 | 32.59 | 5.873 |
| HalfWindT-joined-1-0 | 1 | 1/1 | ok | 42.49 | 35.66 | 3.773 |
| HalfWindT-one-1-0 | 1 | 1/1 | ok | 41.19 | 32.84 | 5.961 |
| HalfWindT-files-1-0 | 1 | 3/3 | ok | 61.23 | 37.50 | 3.329 |

## before · 33144784

Intel(R) Xeon(R) Silver 4316 CPU @ 2.30GHz on node2414, 8 logical CPUs allowed. Lake prebuild with 8 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| Half-one-8-0 | 8 | 1/1 | ok | 77.37 | 72.36 | 6.717 |
| Half-files-8-0 | 8 | 9/9 | ok | 174.61 | 128.40 | 4.447 |
| Bound-one-8-0 | 8 | 1/1 | unsupported derivative | 78.58 | 77.51 | 11.578 |
| Bound-files-8-0 | 8 | 31/31 | ok | 381.07 | 229.39 | 3.180 |
| Full-one-8-0 | 8 | 1/1 | ok | 228.59 | 229.12 | 15.687 |
| Full-files-8-0 | 8 | 39/39 | ok | 641.02 | 438.20 | 3.896 |

## profiles · 33145228

INTEL(R) XEON(R) PLATINUM 8580 on node2501, 16 logical CPUs allowed. Lake prebuild with 8 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| r31-one-8-0 | 8 | 1/1 | ok | 11.73 | 2.16 | 1.575 |
| r31-split-8-0 | 8 | 1/1 | ok | 9.32 | 2.24 | 1.646 |
| r42-one-8-0 | 8 | 1/1 | ok | 19.45 | 12.17 | 1.751 |
| r42-split-8-0 | 8 | 1/1 | ok | 8.92 | 6.15 | 1.700 |
| r43-one-8-0 | 8 | 1/1 | ok | 15.63 | 8.77 | 1.723 |
| r43-split-8-0 | 8 | 1/1 | ok | 9.02 | 5.25 | 1.696 |
| weightN-one-8-0 | 8 | 1/1 | ok | 92.97 | 99.73 | 2.722 |
| weightN-files-8-0 | 8 | 5/5 | ok | 121.05 | 96.37 | 2.088 |
| signedN-one-8-0 | 8 | 1/1 | ok | 306.54 | 339.95 | 4.236 |
| signedN-files-8-0 | 8 | 5/5 | ok | 331.91 | 332.10 | 2.763 |
| scaleN-one-8-0 | 8 | 1/1 | ok | 301.88 | 298.44 | 6.494 |
| scaleN-files-8-0 | 8 | 5/5 | ok | 315.40 | 293.06 | 4.059 |
| correctN-one-8-0 | 8 | 1/1 | ok | 121.32 | 118.04 | 5.074 |
| correctN-split-8-0 | 8 | 1/1 | ok | 70.03 | 111.52 | 3.864 |

## repilot · 33146956

INTEL(R) XEON(R) PLATINUM 8562Y+ on node3512, 8 logical CPUs allowed. Lake prebuild with 4 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| lead-one-1-0 | 1 | 1/1 | ok | 78.16 | 68.02 | 13.576 |
| lead-files-1-0 | 1 | 2/2 | ok | 10.73 | 2.91 | 1.397 |
| det-one-1-0 | 1 | 1/1 | ok | 149.70 | 144.21 | 30.763 |
| det-files-1-0 | 1 | 2/2 | ok | 15.44 | 7.69 | 2.195 |
| row3-one-1-0 | 1 | 1/1 | ok (private) | 92.97 | 83.88 | 16.705 |
| row3-files-1-0 | 1 | 13/13 | ok | 205.35 | 130.57 | 5.018 |
| row4-one-1-0 | 1 | 1/1 | stack overflow | 1798.17 | 1786.19 | 173.809 |
| row4-files-1-0 | 1 | 42/42 | ok | 646.73 | 420.63 | 4.545 |

## longU · 33272142

AMD EPYC 9654 96-Core Processor on node1621, 16 logical CPUs allowed. Lake prebuild with 8 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| retry-U-8-0 | 8 | 1/1 | wall-limit | 10802.86 | 10725.24 | 128.922 |

## longV · 33272146

AMD EPYC 7543 32-Core Processor on node2314, 8 logical CPUs allowed. Lake prebuild with 8 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| retry-V-8-0 | 8 | 1/1 | wall-limit | 10803.87 | 10724.67 | 130.242 |

## clip · 33273070

AMD EPYC 9654 96-Core Processor on node1909, 8 logical CPUs allowed. Lake prebuild with 8 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| Bound-one-8-0 | 8 | 1/1 | ok | 161.59 | 140.67 | 11.537 |
| Bound-files-8-0 | 8 | 31/31 | ok | 429.36 | 217.22 | 3.179 |

## stack · 33273073

Both arms used `-s524288` (512 MiB Lean thread stack) instead of `-s65536`.

AMD EPYC 9474F 48-Core Processor on node2809, 8 logical CPUs allowed. Lake prebuild with 4 threads. Cgroup charge unavailable.

| Arm | j | Processes | Status | Wall | CPU | Largest RSS |
|---|---:|---:|---|---:|---:|---:|
| row4-one-1-0 | 1 | 1/1 | ok | 5905.76 | 5846.36 | 374.991 |
| row4-files-1-0 | 1 | 42/42 | ok | 760.74 | 494.11 | 4.519 |
