Last updated 2026-11-23 17:30 by M81 (Claude Opus 5.5)

# M81 notes

Status (17:30): all three items done for the lane's budget; `result.md` final. No local run going. Last additions:
110 new certified real points over h = 1 (newpts_summary.txt) and a full-convergence rerun of 60 arcs
(compare_arcs.txt: the relaxed run's per-half-arc minima reproduce to 0.00 above 1e-12). Pending: cluster request ARCS (job 30244094, all 1127 starts, no D_ell
stop, 20000 steps; output to scratch/cl/arcs_all_sd0.jsonl; summarize with summarize_arcs.py).

## Results (details and evidence levels: result.md)
- Item 1: stage 10 excludes all 1127 certified real E_T points over h = 1 (434 D_ell); all five rows certified at
  every point (points_summary.txt, points_table.txt); second implementation (mpmath iv) agrees at 45 points.
- Item 2: arcs from all 434 D_ell starts (750 half-arcs, numerical): minima of N near g = 0 (the g^2 law), sign changes
  of every row (843 resolved away from the guard band, other rows median 1e-8.7), 110 new real points over h = 1.
- By-product (exact): the arcs' 110 crossings of h = 1 at real points not in M79's union certified with refine.py
  (M81_H1=1): 110 new real E_T points over h = 1, all in D_ell, stage 10 excludes all with five rows certified
  (newpts_summary.txt). Total 1237 certified real points over h = 1, 544 in D_ell.
- Item 3: 13 arc points refined (refine.txt): all excluded, all five rows certified; smallest certified N 1e-17.7
  (|g| = 0.002, 1000 bits), 1e-15.2 at |g| = 0.037.

## Pitfalls met (for a continuation)
- 400-bit E_T boxes are too wide near g = s = 0: use 1000 bits / box 2^-300 (points.py ... 1000 300 - <indices>).
- Elimination start: rank candidates by residual, but accept only one whose high-precision Newton limit keeps nr2, ni2.
- arcs.py: the CORE10 continuation with residual threshold 1e-11 makes rows below 1e-11 unreliable; M81_FULLCONV=1
  (now the default) converges to the float64 floor. The tangent's h-component flips sign on flat stretches: read
  turning points from the kept h-sequence.
- The harness moves foreground commands to the background after about 3 minutes: wait in loops of < 170 s.
- refine.py re-tracks with rows off when M81_ROWEVERY=1000000 (10x faster).

## Pipeline (unchanged from the start; see result.md Sec. 1, 3, 4)
- points.py (item 1), c10.py (arb), c10f.py (float64), arcs.py (item 2), refine.py (item 3), xcheck_iv.py, gscan.py,
  polish_check.py; summaries summarize_points.py, table_points.py, summarize_arcs.py, table_refine.py; RUNS.txt.
