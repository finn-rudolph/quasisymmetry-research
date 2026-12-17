# Cluster assessment, 17 Dec

**Decision for ORCH.** Keep the verified direct columns with the four
shared recurrence corrections at `36ff150`. The user accepts the measured
673 GiB process peak. Final code `a31068e` restores this method with the
two adjacent heartbeat reasons requested in `227ae60:swarm/X270/REVIEW.md`.
No further optimization or cluster request from X257.

The original comparison reduced the entire fifth-order shape inside the
terminal calculation and exhausted its 1 TiB allocation. Both columns
need the same pre-solve shape. The successful version checks the free
quartic displacement and the Euler, longitudinal and Jacobian changes
once, then compares each complete row using two scalar products.
[The proof and data](result.md#why-these-five-generated-files-remain)
explain exactly what is shared. The largest observed process was in
FiveCompare. There is no separate attribution to a product or column.

| Job and target | Wall s | User s | System s | Largest process RSS in KiB |
|---|---:|---:|---:|---:|
| 33285112 C₄₂ | 1091.14 | 763.17 | 39.30 | 37494340 |
| 33287153 Q₄ and support | 2254.90 | 1784.81 | 120.14 | 204296072 |
| 33313184 weights | 173.55 | 154.02 | 7.65 | 8631872 |
| 33352105 `c684289` joint comparison, out of memory | 12111.49 | 6634.03 | 5266.14 | 1071138364 |
| 33394723 BaseFive | 3313.22 | 2858.47 | 297.82 | 23455384 |
| 33394723 FiveShape | 21591.34 | 14957.72 | 6478.43 | 381672768 |
| 33394723 FiveCompare | 7807.81 | 7099.42 | 611.13 | 706120692 |

Job 33394723 used one Lean thread and ran the targets sequentially.
The Shape and Compare peaks were 364 and 673 GiB respectively, rounded.
The earlier Shape observation of 352753092 KiB was partial. Slurm
reported `719056744K` for the whole batch step, 09:21:14 elapsed and
an 800 GiB reservation. See `00b9992:rounds/R24/JOBS.md` and its
`cluster_out/X257_fiveSteps` logs, with all twelve
[axiom results](verification.txt).

The 256 GB guideline triggered a quick assessment. The experiment at
`a7571e1` checks each homogeneous coefficient separately and postpones
normalization until the signed curl is formed. It repeats some products
and support checks. It is archived in Git, including `36d025c` with
regrouped X262 inputs. ORCH manages 33424527 independently. Its 240 GiB
reservation gives no evidence of a saving. Refresh the selected proof's
compiled dependencies after X262 irrespective of that experiment.
