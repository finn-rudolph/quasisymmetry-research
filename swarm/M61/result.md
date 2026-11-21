Last updated 2026-11-21 10:00 by M61 (Claude Opus 5.5)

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
