Last updated 2026-11-21 11:50 by M61 (Claude Opus 5.5)

# M61 result (DRAFT, lane running): (ii-a) first target, chart AN by weighted F4

Status: in progress (see `NOTES.md`). This draft records what is established so far.

## 1. Established

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | `chart61.py` without weights writes the IIA10 inputs byte for byte (plane AN fbc9658e..., plane B 2de6f2d2..., line h0 = 1 AN 4bf14a95...; core f45b0a4a...) | exact (hash identity) | `runs/charts_split.txt`, NOTES 09:28 |
| 2 | vdim identity at (3, 5) (plane chart AN, stage-9 rows, `--at`, -l 2): 338; x16 = 5408 for (2,4,1,1,2); x20 = 6760 for (2,5,1,1,2) | exact (mod p count) | `runs/log_ctrl35_s9AN_*.txt` |
| 3 | Planted line control: chart B of the stage-9 rows on g0 = 6 at 65521 (M52's plant), -l 2: vdim 1124; 2248, 4496, 8992 with weights a2v=2; a2v=2, nr3=2; a2v=2, a3v=2, nr3=2 (= 1124 x prod w) | exact (mod p count) | `runs/log_ctrlB9_g6_*.txt` |
| 4 | Split check: E0 = c4 and the same L' (= plane L' restricted) for charts AN and B on h0 = 1, g0 = 6 and two generic lines, at 65521 and 65519 (`lcheck.py`, fault-injected) | exact (mod p identity) | `runs/charts_split.txt` |
| 5 | Chart AN on h0 = 1, weights (a2v, a3v, s1v, nr2, nr3) = (2,4,1,1,2): `[1]` at 65521 (110 s, 0.92 GB) and 65519 (111 s) | CLAIM (two primes) | `runs/log_lANr_h1_k24112_p*.txt` |
| 6 | **Deliverable 1.** First target on g0 = 6, h0 (8h0 + 6) != 0, mod 65521 and 65519: chart AN weighted (2,5,1,1,2) `[1]` (322 s, 330 s; 2.5 GB), chart B `[1]` (17 s; inputs = M52's), same split | CLAIM (two primes, one engine) | `runs/log_lANr_g6_k25112_p*.txt`, `runs/log_lBr_g6_p*.txt` |
| 7 | **Generic lines (gate).** Chart AN, weights (4,8,2,2,4), on l1 = (1234 + 567t, 891 + 2345t) and l2 = (31415 + 9265t, 35897 + 9323t): `[1]` at 65521 and 65519, 279-285 s, 1.93 GB each, identical F4 profiles (37219 pairs, largest matrix 67572 x 71566, weighted degree 31). With chart B (the plane's, fact ae723db4) and the same split: the first target on l1 and l2 off their guard points | CLAIM (two primes, one engine) | `runs/log_lANr_l1234_k48224_p*.txt`, `runs/log_lANr_l3141_k48224_p*.txt` |
| 8 | Weight scale on l1 at 65521: (2,4,1,1,2)-type ~800 s (params-last order 814 s / 4.1 GB; (3,5,1,2,2) 776 s / 3.0 GB), x2 (4,8,2,2,4) 285 s / 1.9 GB, x3 318 s / 2.2 GB, x4 507 s / 3.0 GB | measured | `runs/log_lANr_l123_*`, `runs/log_lANr_l1234_k*` |
| 9 | Local plane calibration (65521, 6 GB, 4 threads): weighted (4,8,2,2,4) no answer in 30 min (degree <= 31, pairs 4.2k -> 11.8k growing, matrix up to 107k x 309k, 4.5 GB, ~0.15 GB/min); DRL (IIA10 input) SIGSEGV at the 6 GB cap at 19 min (degree <= 18, pairs 4.8k -> 22.4k, ~0.27 GB/min) | measured | `runs/log_cal_iia_65521_AN*.txt`, `runs/rss_cal_*` |
| 10 | Cluster request IIA10W registered 11:41 (weighted plane at 65521 and 65519 + l1 calibration target; pipeline tested locally on the line target) | - | `cluster/README.md`, `cluster/gen.sh`, `runs/pipeline_test_65521.txt` |
