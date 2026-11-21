Last updated 2026-11-21 14:55 by M61 (Claude Opus 5.5)

# M61 notes

Status (14:55): PAUSED by the orchestrator while IIA10W runs (rules/ORCH.md). No process or wait loop of M61 is
running (the waiter was killed 14:55).

## RESUME HERE
- IIA10W: jobs 29972585 (65521; preempted once, restarted from scratch at 14:40) and 29972586 (65519; running since
  13:16 without restart); 16 cores, 380 GB, 25 h, gen_solve -j 16 -t 84000, out/M61/IIA10W_P. Calibration target l1
  (orchestrator, 14:55): UNIT at both primes on the cluster, 65521 168.7 s / 1.98 GB, 65519 237.0 s / 1.97 GB, 16
  threads, input hashes da6145620c9cff99 / 66ed1eb585ada143 (as recorded here; locally 279-285 s on 4 threads).
- What remains:
  1. Read the IIA10W outcome (`swarm/sw jobs M61`, `rounds/R9/cluster_out/M61_IIA10W/`): check the plane input hashes
     against `cluster/README.md` (65521 8b94098febad3175..., 65519 276258d69dae8776...), the generator's core sha256
     f45b0a4a... and CHART lines (E0 c4), the answer heads, F4 tails, peak RSS.
  2. If the plane is `[1]` at both primes (stop criterion (a)): cross-checks are already in place (restrictions agree
     with the decided lines h0 = 1, g0 = 6, l1, l2; pcross at six point-runs, `runs/pts61_*.txt`); write it into
     `result.md` Sec. 1-2 and 6, post CLAIM, sync, hand back. If `[1]` at one prime only and NO ANSWER at the other
     (e.g. after a preemption): ask for the second prime again only if its log shows progress (brief: one job per
     prime; no second vector unless the log shows why).
  3. If NO ANSWER (stop criterion (b)): write the measured negative with scope into `result.md` (stage 10, M52's chart
     AN in ratio form, msolve 0.11, weights (4,8,2,2,4), cluster time / memory / F4 degree and pairs from the tails),
     post DEAD with scope, update Sec. 6 (structural candidates only as notes), sync, hand back.
  4. A non-unit answer: not sound with -l 44: ask for a `-l 2` rerun of that target before reading it.
- result.md is complete except the IIA10W outcome (Sec. 1 row for the plane, Sec. 2, Sec. 6 item 1).

## Setup
- Generator `chart61.py` (copy of `prior/chart61.py`, ROOT fixed, default scratch dir `$M61_SCR` or
  `/tmp/claude-1000/-home-d92-Code-mhd/67fe763b-ccb5-459c-80d4-fcdf4052e1b3/scratchpad/m61L`; full sha256 printed).
- Runner `run61.py` (qslib run_msolve; RSS/F4-row sampler every 15 s into `<log>.rss`; `--keep swarm/M61/runs` copies
  log and RSS trace as .txt: `runs/log_<tag>.txt`, `runs/rss_<tag>.txt`; first line of each log = sha256 + RUN json).
- Split check `lcheck.py` (K59): line chart's E0 and L' vs the plane chart's L' restricted (fault-injected: both faults
  caught).
- `gen_x37.py`: copy of `swarm/X37/generate.py` (cache dir = scratch; `--kummer` option). Reads
  `swarm/M31/runs/iia_L10.json` (sha256 589e1d85...).
- Core: `swarm/M52/work/core_iia_L10_nr2_top_allow.json` sha256 f45b0a4a... (checked 09:30).

## Done (step 1)
- 09:28 Hash identity, no weights, 65521: plane AN fbc9658e2de35788..., plane B 2de6f2d2c236abf8..., line h0=1 AN
  4bf14a952ed566f2... = IIA10 inputs (M52 REVIEW verdict 3). exact (hash identity).
- 09:30 Weighted inputs identical to the prior art's (h0=1 (2,4,1,1,2) at 65521 893d02e9..., 65519 bb67d967...;
  g0=6 (2,5,1,1,2) at 65521 042cb63e...); g0=6 at 65519: 2557eb61...
- 09:30 vdim control at (3,5), plane chart AN stage-9 rows with --at, -l 2: 338; (2,4,1,1,2): 5408 = 16 x 338;
  (2,5,1,1,2): 6760 = 20 x 338. `runs/log_ctrl35_s9AN_*.txt`.
- 09:33 Weighted chart AN on h0 = 1, (2,4,1,1,2), -t 2 -l 44 -m 300: `[1]` at 65521 (109.7 s, 920 MB) and 65519
  (110.8 s, 920 MB); weighted F4 degree 17. `runs/log_lANr_h1_k24112_p*.txt`. CLAIM (reproduces prior art).
- 09:40 Split check (`runs/charts_split.txt`, lcheck): E0 = c4 and L'(line chart) = plane L' restricted for charts AN
  and B on h0=1, g0=6, l1=(1234+567t, 891+2345t), l2=(31415+9265t, 35897+9323t), at 65521 and 65519. exact (mod p
  polynomial identity).
- 09:38 Weighted chart AN on g0 = 6, (2,5,1,1,2), -t 2 -l 44 -m 300, 65521: `[1]` in 322.1 s, 2492 MB, weighted
  degree 21 (= prior art). `runs/log_lANr_g6_k25112_p65521.txt`. 65519: `[1]` in 330.0 s, 2492 MB, identical F4
  profile (40148 pairs reduced, largest matrix 115004 x 118983 at degree 21). `runs/log_lANr_g6_k25112_p65519.txt`.
  CLAIM (two primes). With chart B on g0 = 6 (M52: `[1]` at both primes; rerun in step1b) and the same E0 and L'
  (lcheck): the first target on g0 = 6, h0 (8h0 + 6) != 0, mod 65521 and 65519 (deliverable 1).
- 09:46 Planted line control (brief step 1; K64-type plant of M52 Sec. 4): chart B of the stage-9 rows on g0 = 6
  at 65521 (input = M52's `lBr9_g6.ms`, sha256 bb946849...), exact linear algebra -l 2, -t 4 -m 300: vdim 1124 (33 s);
  a2v=2: 2248 = 2 x 1124 (18.6 s); a2v=2, nr3=2: 4496 = 4 x 1124 (12.9 s); a2v=2, a3v=2, nr3=2: 8992 = 8 x 1124 (7.0 s, 119 MB). The weighted writer/solver/parser path
  returns the planted finite set exactly, x prod w. `runs/log_ctrlB9_g6_*.txt`. exact identity (mod p count).
  Observation: the larger the weights, the FASTER (33 -> 18.6 -> 12.9 -> 7.0 s) although the point count grows 8x.
- 09:47 Chart B on g0 = 6 rerun with this generator: inputs identical to M52's (65521 1d757b93..., 65519
  7757d34b...), `[1]` in 17.0 s and 17.3 s (-t 4 -l 44 -m 300). `runs/log_lBr_g6_p*.txt`.
- DELIVERABLE 1 (CLAIM, two primes, one engine: qexp + M52's core + msolve): the first target of (ii-a) at stage 10
  on the line g0 = 6 with h0 (8h0 + 6) != 0 holds mod 65521 and 65519: chart B `[1]`, chart AN (weighted
  (2,5,1,1,2)) `[1]`, both charts split on E0 = c4 with the same L'. (h0 = 0 and h0 = -3/4 belong to the guard-line
  pieces.) Cross-checks pending: X37's first chart (second formulation, same exporter) and pcross (step 2).
- 10:00 **Generic line l1 = (1234 + 567t, 891 + 2345t), chart AN, weights (2,4,1,1,2), variable order
  a2v, a3v, s1v, nr2, nr3, t (parameter LAST before zt): `[1]` at 65521 in 813.6 s, peak RSS 4106 MB** (-t 4 -l 44
  -m 300, 6 GB cap; input sha256 71d9fc4a...). CLAIM (one prime). End-game: all pairs reduce to zero from ~540 s;
  a degree-20 round with 1 pair (84k x 88k) at 683 s, a degree-23 round with 2 pairs (182520 x 186514, the 4.1 GB
  peak) at 774 s gives one new element, then everything collapses to 1 (rounds at degree 12 and 7). The decisive
  step is ONE or TWO S-pairs at the top weighted degree with a huge reducer set. `runs/log_lANr_l123_plast_p65521.txt`.
- 10:13 l1, chart AN, weights (3,5,1,2,2), default order (h0 = t first): `[1]` at 65521 in 776.0 s, peak 3014 MB,
  weighted degree 23, largest matrix 78404 x 82342, 47712 pairs reduced (sha256 17f2f35d...).
  `runs/log_lANr_l123_k35122_p65521.txt`. CLAIM (one prime).
- 10:18 **l1, chart AN, weights (4,8,2,2,4) (unknowns doubled against the line parameter, weight 1): `[1]` at
  65521 in 285.0 s, peak 1934 MB**, weighted degree 31, largest matrix 67572 x 71566, 37219 pairs reduced
  (sha256 da614562...). `runs/log_lANr_l123_k48224_p65521.txt`. CLAIM (one prime). 3x faster and half the memory of
  (2,4,1,1,2) (params-last 814 s / 4.1 GB) and (3,5,1,2,2) (776 s / 3.0 GB). Same trend as the planted control:
  heavier unknowns (a lighter parameter) are faster. Order of the parameter relative to the unknowns is the knob.
- 10:37 **Gate, line l1 at both primes, (4,8,2,2,4): `[1]` at 65519 in 279.4 s, 1934 MB**, F4 profile identical to
  65521 (largest matrix 67572 x 71566 at weighted degree 31). Input sha256 66ed1eb5... (65521: da614562...).
  `runs/log_lANr_l1234_k48224_p65519.txt`. With chart B (the plane chart B restricted, fact ae723db4) and the same
  split (lcheck): the first target on l1 (off its guard points) mod 65521 and 65519. CLAIM (two primes).
- 11:52 Step 2, I13: X37's first chart on g0 = 6, stage 10, DRL (input dcfdc3a9... = X37's g6_chart.ms), -t 2 -l 44
  -m 300, 6 GB: NO ANSWER, SIGSEGV at the cap after 624 s (peak 5.7 GB); F4 degree 13, 1106 pairs left, largest
  matrix 295352 x 490219 at degree 13 (X37's own run: 180 s cap at degree 10). `runs/log_x37_g6_L10_p65521.txt`.
- 12:05 I13 weighted: X37's chart with every unknown weight 2 (a2v 6, s1v 4, nr3 8), h0 weight 1 (sha256
  2f694327...): pair list exploded (7k at 60 s, 26.8k at 360 s, 37k at 750 s; weighted degree 21-26, 2.7 GB):
  stopped by hand at 755 s. `runs/log_x37_g6_L10_kx2_p65521_stopped_by_hand.txt`. In X37's chart (14 unknowns, max
  degree 26 attained by pure h0 terms) no weight vector puts more than 4 unknowns into top forms (wsearch).
- 13:41 pcross (independent exporter and elimination, `pcross_line.py`) on g0 = 6, stage 10, target nr2 (no split),
  pcross guards h0, 16h0 + 6 (sha256 unweighted 42bb2fc9...; 13 polys, 8 unknowns, degree <= 29; no weight vector
  covers more than 4 unknowns: a2, nr2, nr3, ni2). Weights x2 of the best partial cover (a2 6, a3..a6 2, nr2 2,
  nr3 6, ni2 4; sha256 b5348c62...): NO ANSWER at 1200 s (pairs 35.7k and growing, weighted degree <= 36, 3.6 GB).
  `runs/log_pcross_g6_L10_kw2_p65521.txt`. (a2 3, nr3 3, ni2 2) (b63687b5...): NO ANSWER at 1200 s, 4.9 GB, weighted
  degree <= 23, pairs 9.7k (max 12.1k), last rounds mostly zero reductions, largest matrix 79980 x 186809.
  `runs/log_pcross_g6_L10_kw1_p65521.txt`.
- 14:03 vdim control with s1v and nr2 substituted (weights s1v=2, nr2=2) at (3,5), stage-9 rows, -l 2: 1352 = 4 x 338
  (the target L' nr2 ... is substituted consistently). `runs/log_ctrl35_s9AN_s2n2.txt`. exact.
- 14:04 h0 = 1 with (4,8,2,2,4): `[1]` at 65521 in 116.3 s, 886 MB, degree 26 (vs (2,4,1,1,2) 110 s, 920 MB): on this
  coordinate line the x2 scale changes nothing. `runs/log_lANr_h01_k48224_p65521.txt`.
- 14:07 g0 = 6 with (4,8,2,2,4): `[1]` at 65521 in 232.2 s, 1491 MB, degree 28 (vs (2,5,1,1,2) 322 s, 2.49 GB).
  `runs/log_lANr_g06_k48224_p65521.txt`. CLAIM (third weighting on g0 = 6 agreeing).
- 14:18 l1, (2,4,1,1,2), default order (the prior art's input 2f975d23..., which died at the 3 GB cap at 592 s), 6 GB:
  `[1]` at 65521 in 615.9 s, peak 4217 MB, weighted degree 23, largest matrix 176107 x 180101 (the end-game round).
  So the prior art's crash was the end-game's memory, and x2 weights (285 s, 1.9 GB) are 2.2x better in time and
  memory. `runs/log_lANr_l1234_k24112_p65521.txt`. CLAIM.
- 14:21 Point cross-checks (`pts61.py`, mod 65521) at (5203, 17306) (l1, t = 7), (2288, 7408) (l2, t = 11),
  (777, 4321), (54321, 12345): pcross stage 9 nr2 NON-UNIT vdim 338 (-l 2) and stage 10 nr2 unit at all four; this
  lane's plane charts AN and B specialised with --at, unweighted and (4,8,2,2,4): unit at all four, E0 = c4.
  `runs/pts61_65521.txt`. At 65519, (5203, 17306) and (777, 4321): the same (`runs/pts61_65519.txt`). CLAIM at points
  (two engines, two primes).
- 14:35 STEP 5 (template measurement for X38 / I11): V9 (chart N, the 9 stage-9 rows, nr2 and the guards inverted) plus
  the informative row c15 on l1, weights (a2v, a3v, nr3) = 2 (prod 8), -l 2 exact, 65521 (input 4c66bbba...):
  NON-UNIT, vdim 31968 = 8 x 3996, in 802 s, 2.3 GB. So 3996 points of V9 over l1 meet c15 = 0: the special curve
  {(h0, g0): c15 vanishes at a point of V9} has degree about 4000 (intersection count with a generic line, with
  multiplicity; chart N includes the chart-B points). `runs/log_t5_l123_c15_N_k222.txt`. 65519 (51e7026b...): the
  same vdim 31968 in 812 s (`runs/log_t5_l123_c15_N_k222_p65519.txt`). measured (two primes).
- STEP 2 RESULT (DEAD within its budget, 1.5 h): no second formulation or engine decides g0 = 6 locally at 6 GB: X37's
  first chart (DRL dies at 6 GB at 624 s, degree 13, 1106 pairs left; x2 weights explode) and pcross (two weightings,
  no answer in 20 min each). Deliverable 1 stays one engine (qexp + M52's core). The plane's cross-check will be pcross
  at points (`pts61.py`) and agreement with the decided lines.
- 11:41 Pipeline test (K37): gen_solve.sh + `cluster/gen.sh` locally, line target only: generator rc 0 (core
  f45b0a4a..., line da614562..., plane 8b94098f...), line UNIT in 279 s, 1.98 GB (`runs/pipeline_test_65521.txt`).
  Request IIA10W registered (ASK line cut at 300 chars; the README is complete).
- 11:36 Calibration, DRL plane chart AN (the IIA10 input fbc9658e...), same options: SIGSEGV at the 6 GB cap after
  1149 s (peak RSS 5.37 GB); 222 rounds, degree 16-18; pair list 4.8k (150 s) -> 22.4k (1124 s), growing; largest
  matrix 41101 x 342879; 14452 new elements, 10257 zero reductions; RSS ~0.27 GB per minute. Against the weighted
  plane at the same time (~1120 s): pairs 22k vs 10.4k, RSS 5.0 vs 3.6-3.9 GB, new elements 14.5k vs ~6.3k. The
  weighted order halves the plane's growth rates (pairs, memory); on lines it gave 3-10x. M52's DRL plane on the
  cluster at 20-23 h: degree 15-17, pairs 71k -> 63k (shrinking), matrices up to 170k x 589k, 75 GB.
  `runs/log_cal_iia_65521_AN.txt`, `runs/rss_cal_iia_65521_AN.txt`.
- 11:16 Calibration, plane chart AN, weights (4,8,2,2,4), 65521, -t 4 -l 44 -m 300, 6 GB cap (input sha256
  8b94098f...): NO ANSWER at the 1800 s limit (by design), peak RSS 4.5 GB; 611 rounds, weighted degree 28-31 (max 31),
  pair list 4.2k (160 s) -> 11.8k (1800 s), still growing; largest matrix 106985 x 309254 at degree 31; 7076 new
  elements, 10204 zero reductions; CPU 2825 s / 1797 s of rounds (1.6 busy threads); RSS ~0.15 GB per minute
  (0.8 GB at 160 s, 3.2 GB at 770 s, 4.4 GB at 1800 s). Generic line in the same order for comparison: end-game at
  226 s (385 pairs at degree 26), max pair list 11962, largest matrix 67572 x 71566. `runs/log_cal_iia_65521_AN_k48224.txt`,
  `runs/rss_cal_iia_65521_AN_k48224.txt`.
- 10:46 **Gate, line l2 = (31415 + 9265t, 35897 + 9323t), (4,8,2,2,4): `[1]` at 65521 (283.0 s) and 65519
  (281.4 s), 1934 MB**; inputs cf3d95c9... / fccab1e9... All four generic-line runs have the identical F4 profile
  (37219 pairs reduced, max pair list 11962, largest matrix 67572 x 71566 at weighted degree 31, CPU ~410 s on 4
  threads): the generic structure, not the line, sets the cost. `runs/log_lANr_l3141_k48224_p*.txt`. CLAIM.
- 10:32 Scale of the unknown weights against the parameter (l1, 65521, default order, -t 4 -l 44 -m 300, 6 GB):
  x1 = (2,4,1,1,2): ~800 s (params-last 814 s / 4.1 GB; (3,5,1,2,2) 776 s / 3.0 GB; the prior art's default-order
  run died at the 3 GB cap at 592 s); x2 = (4,8,2,2,4): 285 s / 1.93 GB (degree 31); x3 = (6,12,3,3,6): 318 s /
  2.24 GB (degree 40); x4 = (8,16,4,4,8): 507 s / 2.98 GB (degree 49). Optimum near x2: chosen for the gate and the
  plane. `runs/log_lANr_l1234_k*_p65521.txt`. CLAIM (each a `[1]` at 65521).
- 09:40 `core61.py` (copy of M52's core.py, output dir configurable) rebuilds the core byte-identically (f45b0a4a...,
  24 s): the cluster generator can build the core into its own output directory.
- Weighted plane input (2,4,1,1,2), 65521: sha256 d2b7b5545995ed8e..., 2.26 MB.
- Weighted generic-line inputs (2,4,1,1,2): l1 65521 2f975d23... (= prior art), 65519 521a720d...; l2 65521
  604baa65..., 65519 35f75a48...
- Plane AN structure: every row's DRL top form contains pure (h0, g0) monomials (total degree = parameter degree in
  all 23 rows; Newton face pd + ud = D in (parameter degree, weighted unknown degree)); so in DRL with h0, g0 first
  the leading monomials are pure parameter monomials. Parameter weight 2 would make the top forms pure parameter forms
  (degenerate); unknowns doubled (or parameters last in the order) put unknowns into the leading terms. Candidates
  to test on a generic line.
- X37 first chart on g0=6, stage 10 (gen_x37): sha256 dcfdc3a9... at 65521 (= X37's g6_chart.ms), 25e418a6... at
  65519; 39 polys, 14 unknowns + tt, degree <= 26, 1.07 MB. Not yet run.

## Structure notes (for result.md "What this says about the structure")
- Newton profile of every chart-AN row in (parameter degree pd, weighted unknown degree ud): the upper boundary is
  pd + ud = D for small ud (pure-parameter monomials sit in the DRL top form) and steeper beyond. Unknown weights
  x lambda (parameter weight 1) with lambda > 1 move the top form to the max-ud vertex (unknowns in every leading
  form). Measured optimum lambda ~ 2 on generic lines (x1 ~800 s, x2 285 s, x3 318 s, x4 507 s); planted chart B
  set: heavier = faster too. Reading (heuristic): the order should see the unknowns first but not eliminate them
  (lambda -> infinity is a block order whose elimination ideal has degree >= 675, the I11 measurement).
- Every generic line has the identical F4 profile (two lines, two primes): a generic-fibre computation.
- End-game shape on every line: long zero-reduction phase, then 1-2 S-pairs at the top weighted degree with a reducer
  matrix of 67k-183k columns produce the element that collapses the basis to 1.

## Dead ends

## Plan change (09:41)
Order of work: step 1, then steps 3-4 (gate, calibration, cluster request: the critical path), then step 2 (X37 /
pcross on g0 = 6, <= 1.5 h) and step 5 while the cluster runs.

## Next
1. g0=6 weighted results; then planted control (chart B stage-9 rows, g0=6, -l 2: 1124 x prod w) and chart B g0=6
   at both primes (`step1b.sh` in scratch).
2. Step 2: X37 g6 chart 30 min, SW_MEM_GB=6; pcross weighted on g0=6.
3. Step 3: generic lines l1, l2, (2,4,1,1,2), SW_MEM_GB=6, both primes.
