# Complete comparisons

100 distinct cases plus 4 worker-count repeats. Direct checks the target without the intermediate checkpoints under study. Joined keeps those checkpoints in one process. Original uses the archived proofs at the [measured boundaries](method.md#what-the-paired-proofs-check). The two half-speed endpoints have no completed direct timing. See [the decision record](result.md) for their cutoffs.

Each timing cell gives **wall s / CPU s / peak process GiB**. Each row uses only completed arms from the same attempt. Within a row the times add across the indicated cases and peak RSS is the largest process. The count of faster direct checks compares wall times. Rows overlap. For example, the Full correction contains several ranges also measured in isolation. The X227 rows measure only the main Trim conclusions. Both C43 arms used `-s524288`. Use [timings](timings.md) for individual arms, import controls, interrupted runs and whole-job costs.

| Job | Family | j | Cases | Direct | Joined | Original | Direct faster |
|---|---|---:|---:|---:|---:|---:|---:|
| 33144404 | C52 transfer | 1 | 1 | 27.56 / 20.06 / 5.291 | 33.37 / 27.36 / 2.902 | 45.59 / 27.85 / 2.890 | 1 |
| 33144404 | C52 transfer | 8 | 1 | 25.46 / 20.05 / 5.309 | 32.66 / 25.82 / 2.923 | 42.28 / 27.28 / 2.909 | 1 |
| 33144405 | Bound ranges | 1 | 11 | 336.30 / 261.32 / 7.249 | 363.98 / 291.91 / 3.881 | 592.51 / 321.61 / 3.372 | 11 |
| 33144405 | Bound ranges | 8 | 1 | 35.88 / 35.02 / 5.837 | 38.19 / 37.74 / 3.177 | 66.44 / 40.55 / 2.726 | 1 |
| 33144407 | Full ranges | 1 | 15 | 453.52 / 382.48 / 8.169 | 557.30 / 489.51 / 4.175 | 767.92 / 526.87 / 3.880 | 15 |
| 33144407 | Full ranges | 8 | 1 | 18.75 / 17.66 / 3.489 | 19.56 / 18.37 / 2.906 | 25.47 / 19.77 / 2.611 | 1 |
| 33144409 | Half ranges | 1 | 5 | 178.29 / 142.83 / 5.961 | 211.34 / 177.80 / 4.439 | 290.90 / 186.86 / 4.429 | 5 |
| 33144409 | Half ranges | 8 | 1 | 32.38 / 29.43 / 5.257 | 34.28 / 31.26 / 3.546 | 48.10 / 33.27 / 3.097 | 1 |
| 33144784 | Half correction | 8 | 1 | 77.37 / 72.36 / 6.717 | — | 174.61 / 128.40 / 4.447 | 1 |
| 33144784 | Full correction | 8 | 1 | 228.59 / 229.12 / 15.687 | — | 641.02 / 438.20 / 3.896 | 1 |
| 33273070 | Bound correction | 8 | 1 | 161.59 / 140.67 / 11.537 | — | 429.36 / 217.22 / 3.179 | 1 |
| 33143664 | Bound columns | 8 | 4 | 165.26 / 136.82 / 7.463 | — | 278.85 / 184.33 / 4.291 | 4 |
| 33143664 | Full columns | 8 | 10 | 430.42 / 359.68 / 8.858 | — | 721.71 / 435.14 / 4.836 | 10 |
| 33143668 | X190 eqR42 | 8 | 1 | 88.07 / 84.50 / 3.716 | — | 119.86 / 108.52 / 3.190 | 1 |
| 33143668 | X201 slow | 8 | 1 | 11.73 / 2.08 / 1.626 | — | 8.32 / 2.14 / 1.643 | 0 |
| 33143668 | X201 regular | 8 | 1 | 14.34 / 8.33 / 1.774 | — | 10.63 / 8.35 / 1.770 | 0 |
| 33143668 | X226 readN | 8 | 1 | 135.07 / 179.28 / 3.135 | — | 64.25 / 203.24 / 3.295 | 0 |
| 33143668 | X204 raw | 8 | 5 | 1774.71 / 1762.89 / 19.302 | — | 1752.51 / 1554.34 / 4.260 | 3 |
| 33145228 | X201 weights | 8 | 3 | 46.80 / 23.09 / 1.751 | — | 27.26 / 13.63 / 1.700 | 0 |
| 33145228 | X204 weightN | 8 | 1 | 92.97 / 99.73 / 2.722 | — | 121.05 / 96.37 / 2.088 | 1 |
| 33145228 | X204 signedN | 8 | 1 | 306.54 / 339.95 / 4.236 | — | 331.91 / 332.10 / 2.763 | 1 |
| 33145228 | X204 scaleN | 8 | 1 | 301.88 / 298.44 / 6.494 | — | 315.40 / 293.06 / 4.059 | 1 |
| 33145228 | X204 correctN | 8 | 1 | 121.32 / 118.04 / 5.074 | — | 70.03 / 111.52 / 3.864 | 0 |
| 33143670 | X227 Slice | 8 | 31 | 1230.33 / 1013.61 / 4.728 | — | 1097.97 / 1003.30 / 4.398 | 1 |
| 33146956 | Leading det | 1 | 1 | 78.16 / 68.02 / 13.576 | — | 10.73 / 2.91 / 1.397 | 0 |
| 33146956 | Full det | 1 | 1 | 149.70 / 144.21 / 30.763 | — | 15.44 / 7.69 / 2.195 | 0 |
| 33146956 | C32 and Q3 | 1 | 1 | 92.97 / 83.88 / 16.705 | — | 205.35 / 130.57 / 5.018 | 1 |
| 33273073 | C43 | 1 | 1 | 5905.76 / 5846.36 / 374.991 | — | 760.74 / 494.11 / 4.519 | 0 |

## Worker count

Only these cases were repeated with a different Lean worker count. The order reverses at eight workers, so cache warming and thread effects cannot be separated. These repeat measurements also appear above.

| Job | Case | Arm | j=1 | j=8 |
|---|---|---|---:|---:|
| 33144404 | transfer | one | 27.56 / 20.06 / 5.291 | 25.46 / 20.05 / 5.309 |
| 33144404 | transfer | joined | 33.37 / 27.36 / 2.902 | 32.66 / 25.82 / 2.923 |
| 33144404 | transfer | files | 45.59 / 27.85 / 2.890 | 42.28 / 27.28 / 2.909 |
| 33144405 | BoundBWL | one | 41.60 / 34.20 / 5.818 | 35.88 / 35.02 / 5.837 |
| 33144405 | BoundBWL | joined | 43.09 / 36.62 / 3.150 | 38.19 / 37.74 / 3.177 |
| 33144405 | BoundBWL | files | 73.46 / 40.04 / 2.701 | 66.44 / 40.55 / 2.726 |
| 33144407 | FullArcN | one | 22.06 / 17.43 / 3.472 | 18.75 / 17.66 / 3.489 |
| 33144407 | FullArcN | joined | 22.66 / 18.23 / 2.879 | 19.56 / 18.37 / 2.906 |
| 33144407 | FullArcN | files | 28.68 / 19.24 / 2.607 | 25.47 / 19.77 / 2.611 |
| 33144409 | HalfArcN | one | 35.98 / 29.05 / 5.240 | 32.38 / 29.43 / 5.257 |
| 33144409 | HalfArcN | joined | 38.19 / 31.07 / 3.524 | 34.28 / 31.26 / 3.546 |
| 33144409 | HalfArcN | files | 53.71 / 32.63 / 3.090 | 48.10 / 33.27 / 3.097 |
