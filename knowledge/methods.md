Last updated 2026-11-27 16:22 by the referee of X56 (Claude Opus 5.5): K67 (X56)

# Knowledge base: methods and tools

Gröbner bases and msolve, formulations and charts, certificates over Q, numerics, censuses, the cluster. Full
entries; the one-line index (with the tool pitfalls in full) is `knowledge/INDEX.md`. Format and rules: `INDEX.md`
header. msolve usage: `rules/COMMON.md` (msolve); cluster operations: `rules/CLUSTER.md`; library and msolve's answer
formats: `qslib/README.md`.

## Strategy and formulation

### K18. Structure first, then computation
- Lesson: Every finite statement decided for all parameters was first made small by structure (Lemma F, adapted
  variables, the stage law K7, monomial pivots K42/K59) and then needed seconds to hours. Multi-parameter Gröbner runs
  submitted without such a reduction stayed undecided at 128-380 GB for 11-48 h, and more memory rescued none; what
  finished were reformulations (X35's toric form: 75 s / 1.7 GB instead of 34 min / 24 GB; M25's line variables).
  When a statement needs a run of (AX)(i) size with >= 2 symbolic parameters, brief a structural or formulation lane
  rather than adding cluster time; do not plan a proof whose last step is such a run.
- Scope: decided and undecided runs with sizes and times in `rounds/R1-R7/JOBS.md` and `rounds/R8/JOBS.md`. Fewer
  variables is not automatically smaller: degree and term count dominate (M21, M31). After a structural reduction the
  cluster did decide: CORE10 (3 min, 1.8 GB), M48's C10SYM chart B (3 parameters, 46 min, 15 GB), M52's split core,
  chart B (L = 0) on the (h0, g0)-plane (5-8 h, 84 GB, two primes; CLAIM, `swarm/M52/REVIEW.md` verdict 6; X37's first
  chart at stage 11, AX11R, gave no answer on the same plane in 23 h at 130 GB). The generic chart of both split cores
  did not decide in DRL: M48's chart AN (three parameters) and M52's chart AN (two) gave no answer at msolve's 84000 s
  cap (46 and 75 GB, F4 degree 21 and 17; M52's used about 1.3 of its 32 cores at the end). Splitting on a pivot's
  non-unit factor made the special chart cheap but left the generic fibre in the generic chart. Do not resubmit a
  generic chart of a split core as it is; reformulate it (M52 `result.md` Sec. 6-8). In a weighted order (K70) both
  closed:
  - M52's chart AN plane gave `[1]` with msolve 0.11.0 at 65521 in 23 h and at 65519 in 37 h (111 GB; M61/IIA10W),
    and with msolve master at both primes in 6-7 h (M84); cluster-result checked (`swarm/M84/REVIEW.md`, addenda
    24-25 Nov);
  - M48's chart AN, the same input as C10SYM's, gave `[1]` at both primes on the workstation in 3.5 min and 4.1 GB
    per prime (covering weights (3, 2, 4), guard weight 16, master, 4 cores; M106, checked by its referee).
  The same recipe (monomial-pivot core, covering weighted order, master, `-m 300`, DMTCP) decided (AX)(i) at stage 11
  with all three parameters symbolic in one run per prime (14 h 08 / 27 h 33, 161 GiB; M88/W11ALL, checked; K63).
- Evidence: job logs. Source: JOBS files; referee cluster addenda; X35 `toric_equivalence.md`; M26, M27 `result.md`;
  `swarm/M48/REVIEW.md`, `swarm/M52/REVIEW.md`; `rounds/R10/JOBS.md`, `rounds/R11/JOBS.md` (M61/IIA10W, M84/MPLANE,
  M88/W11ALL); `swarm/M88/REVIEW.md` verdict 1; added 2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-25 by
  the cluster-result checker of M61/IIA10W 65519d; M88's run added 2026-11-26 by the referee of M88; M48's chart AN
  (weighted, `swarm/M106/PRIOR_ART.md`, `swarm/M106/REVIEW.md` verdict 3) added 2026-11-26 by the referee of M106
- Reopen if: an F4 log shows convergence (degree stops growing, matrices shrink).

### K19. Formulation rules for exact parametric runs
- Lesson: (1) Generate the conditions without elimination, then eliminate linearly and fraction-free with constant
  pivots; pivots polynomial in one parameter only if recorded as guards and saturated. (2) Do not eliminate further
  into a dense core: few unknowns of high degree are worse than many of low degree. (3) Once a target is in the
  radical, append it as an equation before the next target (AXP2b: < 1 s instead of 6-10 h). (4) Before a
  multi-parameter job, run one-parameter lines locally to find the stage and any exceptional values
  (`swarm/M35/ax1.py --pelim 1`, eliminant via `--plast 1` and `msolve -e`; cross-check one root as a numeric slice).
  (5) Do not cut a parametric system to a row subset chosen at points. A subset that is minimal-`[1]` at points is,
  by a dimension count, generically non-empty over a hypersurface of the parameters (finitely many points of a line,
  a curve of a plane), so its parametric run cannot give `[1]`. A subset still `[1]` at points after removing any k
  rows (k = 1 for a line, 2 for a plane) avoids this by the same count, but in the one test (M52, (ii-a) chart AN on
  h0 = 1) such a subset made F4's basis explode (36000 pairs, all new, at 11 min) while the full 23-row chart stayed
  small (most pairs reduce to zero) and closed on the cluster in 629 s. Send the full chart. A point test is blind for
  a chart whose lower-stage rows alone are already `[1]` at points (M52's chart B).
- Evidence: measured; (5) a dimension count (heuristic) and one measurement. Source: M27 `result.md` Sec. 4
  (`ax9_post.py`); M31, M36 `result.md`; M35 `ax1.py --pelim 1`; (5) M52 `result.md` Sec. 2-3, `NOTES.md` 09:00-10:03,
  `swarm/M52/REVIEW.md` (Knowledge changes); added 2026-11-18 (extraction from rounds 1-7); (5) added 2026-11-20 by
  the referee of M52

### K42. The (AX)(i) core eliminates with parameter-monomial pivots: lines and the symbolic core are cheap and exact
- Lesson: In M31's (AX)(i) system every pivot of the top-down elimination to (s1, s2, nr2, nr3, ni2) is a constant
  times a monomial in h0, g0, s0, through stage 10 (18 pivots, CORE10). So the full symbolic stage-10 core is cheap
  (K58), and so is any line through a slice. Use lines with exact elimination before planning symbolic jobs, and
  specialise the symbolic core (not slice polynomials) when a statement must hold for a family (K59).
- Scope: (AX)(i), M31 exporter: stage-9 core in 8-16 s; the stage-10 core on a line in 60 s; the full stage-10 core
  113 s / 0.13 GB in Singular over Q(h0, g0, s0) (K58), 3 min / 1.8 GB with flint on the cluster (CORE10). An
  independent exporter and elimination (M50's) with qexp's c-jet pivot labels give CORE10 exactly, the same 18 pivots
  (M62); with its own labels two pivots differ by powers of g0. 8h0 - g0 is no guard: raw D[0,3,0] = (8h0 - g0)
  D[0,0,1] ([[383be15b|D[1,1,0] and D[0,3,0] are multiples of D[0,0,1] (M62)]]), a consequence of the syzygy between
  T and D that makes about half of the raw rows of every stage redundant ([[d3987f71|T and D as residuals of the
  slaved field u = N/W, and their syzygy (M64)]]). Similar structure: (AX0)(i) after promoting g_1 (K59); (ii-a) with
  pivot factors h0, g0, 8h0 + g0 (M52); M40's jet engine in both sectors (M70: the even conditions by 23 pivots to a
  core in five unknowns, the odd matrix by 22 pivots in (h, s) to a 6 x 6 core; exact over Q from M56's Q-model in
  about 3 min with fmpz_mpoly, contents logged; [[e5f61417|Odd core N of M40's model (M70)]]).
- Why monomials (M64, exact for CORE10): the unknowns entering at stage w (a, ni, nr, s) are a parameter-free change
  of basis of M63's fibre directions, and the stage's linear block is triangular with leading entries s0, g0, h0,
  h0 s0 (times powers of g0) ([[892a2711|Dictionary between M31's line rows and the jet-side fibre columns, stages 5-11
  (M64)]]); every CORE10 pivot is such an entry times earlier pivots over stripped guards ([[cf78fbd6|Source of
  CORE10's monomial pivots (M64)]]). The same blocks hold g0 + 8m(h0+s0) (ni) and g0 + 8m(2h0+s0) (s) on a row of
  transverse level 2m-1: a pivot order or row choice other than CORE10's meets these linear forms (at s0 = 0 they
  are the guards 8h0 + g0, 16h0 + g0; only stages 5-6, with a single row, force them). Choose pivot rows by the block
  structure to avoid guards.
- Evidence: exact (stage 9 symbolic, M42; stage 10: CORE10, refereed with M43, M49, M50, M62; the explanation: M64
  REVIEW verdicts 2, 4). Source: M42 `core_sym.py`, `REVIEW.md` (`core_line`); `rounds/R8/cluster_out/M43_CORE10/`;
  `swarm/M50/REVIEW.md`; `swarm/M62/REVIEW.md`; `swarm/M64/REVIEW.md`; `swarm/M70/REVIEW.md` (verdicts 2-3); added
  2026-11-18 by the referee of M42; rewritten 2026-11-22 by the referee of M70

### K43. Charts on the non-zero normal coordinate: the second target of (AX)(ii-a) in minutes
- Lesson: split a target pair by which coordinate is non-zero. On each chart, scale the non-symmetric jets by that
  coordinate and eliminate only with pivots that are monomials in the guarded variables. This removes the symmetric
  component without saturation.
  - For (ii-a) on r2 = 0, the coordinate is b1 = s1 + y2 ((16h + g) b1 = -g y2 at stage 5). The second target with
    (h0, g0) symbolic becomes 21 equations in 7 unknowns: [1] in 155 s / 1.15 GB.
  - The native system with nr2 appended timed out on one line (d23, 2.2 GB). Raw Singular on g0 = 6 gave nothing in
    10 min. On the h0 = 0 line the chart system lifts over Q in 44 s (9 multipliers).
- Scope: the second chart only for planes. The first chart (r2 != 0, pivots g^k r2) did not decide g0 = 6 locally at
  stage 10 or 11 (matrices < 5x smaller than native). It decided the guard line 8h0 + g0 = 0 at stage 11 in 125 s and
  at stage 10 in 662-771 s / 3.2 GB on two threads (65521, 65519; X37's "no answer in 180 s" at stage 10 was its time
  cap), where M27's native stage-10 run took 7.7 h / 172 GB on 32 cores: for such lines use the chart, not the native
  system. On the plane at stage 11 (AX11R) no answer in 23 h at 130 GB.
- Evidence: CLAIM mod p (two primes, cross-checked); exact on h0 = 0. Source: X37 `second_chart_proof.md`,
  `generate.py`, `REVIEW.md`; `swarm/M52/REVIEW.md` verdict 13 (the stage-10 diagonal); added 2026-11-19 by the
  referee of X37; rewritten 2026-11-20 by the referee of M52
- Reopen if: the first chart is needed in another form (h0 = 0 with g0 symbolic, Open ends).

### K59. Promote a guarded coordinate to a parameter, eliminate top-down, specialise the symbolic core
- Lesson: if a guarded jet coordinate (here g_1, with hypothesis g_1 != 0) is affine in one unknown with a constant
  coefficient, add it as a parameter. The top-down linear elimination (M43's order) then needs only pivots of the form
  constant x parameter monomial.
  - (AX0)(i) at stage 10 became 17 equations in 3 unknowns, built in 85 s and 130 MB. In M34's formulation (g_1 free,
    with a Rabinowitsch guard) the same question timed out on the cluster at 11 h and 38 GB, and smallest-pivot-first
    did not finish in 595 s.
  - Decide lines by specialising the symbolic core, not by rebuilding with a parameter fixed. Fixing h first loses the
    monomial pivots: 5 unknowns, and chart Q != 0 undecided in 1700 s. The specialised core decides h = 1 in 33 s.
  - The same holds for the split: specialise the finished symbolic charts. A chart rebuilt at a point or on a line can
    split on another factor, because the split row is chosen by size after the specialisation: M52's
    `chart.py --spec h0=a,g0=b` takes E0 = c0 instead of c4, and at (3747, 5) mod 65521 its "chart B" of the stage-9
    rows is `[1]` where the specialised plane chart (`--at`) has a point. Two charts cover only if they split on the
    same factor; check the printed factor of every chart that enters a coverage argument.
- Scope: (AX0)(i), model J, stage 10; the split pitfall: M52's (ii-a) charts. In DRL the cost sits in h (h-degree up
  to 32): an h-line takes 30 s, an s-line 12-21 min and 2 GB, the full chart Q = 0 took 46 min and 15 GB on 32 cores,
  and the full chart Q != 0 gave no answer at 84000 s (46 GB). In a weighted order (K70: unknowns (3, 2, 4), guard
  weight 16) the full charts took 13 s / 0.5 GB (Q = 0) and 3.5 min / 4.1 GB (Q != 0) on 4 cores, so that with the
  native h = 0 core (25 s) the whole of (AX0)(i) mod p is a few minutes per prime on the workstation (M106).
- Evidence: exact mod p (construction; the referee's rebuild is byte-identical, again on 26 Nov from the committed
  tree); the `[1]`s are CLAIM. The split pitfall was observed. Source: M48 `j48.py`, `theorem.md`, `REVIEW.md`;
  `swarm/M52/REVIEW.md` verdict 2; `swarm/M106/REVIEW.md` verdicts 1, 3, 7. Added 2026-11-19 by the referee of M48;
  rewritten 2026-11-20 by the referee of M52; the weighted charts added 2026-11-26 by the referee of M106

### K61. Parameter coordinates adapted to the indicial table: whole planes with numeric pivots
- Lesson: For (AX_p), take h^ = h0 + (p0 + l0)/2 and c0 = p0 + l0 (with g0, p0) as the parameters. At fixed
  (h^, g0), (ii-b) and chart B of (ii-a) then eliminate with numeric pivots over the whole (c0, p0)-plane: stage 10,
  `[1]` in about 30 s and 0.2 GB, no guard. In the original coordinates a single line (M35's p0-line) gave degree 27
  and no answer at 2 GB, because h^ and c0 move with p0.
- Scope: (AX_p) stage 10, elimination orders that take structural pivots first.
  - Not every candidate pivot is free of (c0, p0): the mr_0 coefficient of the table contains 4 h^ c0.
  - A plane at one (h^, g0) says nothing about other (h^, g0).
  - The h^ direction stays expensive. Chart B on an h^-line: `[1]` in 179 s, 11.6 GB (cluster). On the
    (h^, g0)-plane: no answer at 71 GB, 10000 s, F4 degree 16.
- Evidence: CLAIM mod p (two primes at one plane; second solver with its own elimination). Source: M47 `theorem.md`
  Sec. 1, 3, `NOTES.md`; `rounds/R8/cluster_out/M47_PB/`; `swarm/M47/REVIEW.md`; added 2026-11-19 by the referee of M47
- Reopen if: a formulation with h^ symbolic decides chart B on a plane (block elimination of the top deviations).

### K62. Symbolic exports by evaluation and interpolation: measure the degree, check off the grid
- Lesson: When the symbolic generator is the wall, rebuild the export from numeric engine runs at the nodes of the
  lower set {|alpha| <= D} of a tensor grid, and solve the Vandermonde system mod p (M47 `interp.py`).
  - Measure D as the t-degree of the conditions on one random line that moves all parameters (one one-symbol run).
    Do not extrapolate D from weights at a lower stage.
  - Use the export only after direct runs at random points off the grid agree. A wrong D or a bad node survives one
    point with probability at most about D/p.
  - A job chained with `afterany` on the export also runs when the check failed, so it must test for "CHECK OK".
- Scope: (AX_p), four parameters.
  - Stage 10: D = 11, attained in E6[X^3] and E8[X^1]. 1365 nodes of 3-4 min each, about 60 core-hours per prime.
  - The per-row weight grows by 2 per X-order (E6[X^r] up to 7 + 2r).
  - Validated by exact identity with the direct export at stage 8: four parameters (referee) and planes (lane). A
    fault was caught by the check.
- Evidence: exact at stage 8. At stage 10 CLAIM: the G4 job printed CHECK OK at both primes (two off-grid points
  each, all 28 rows equal), and the export reaches the degree 11 measured on a random line (`swarm/M47/REVIEW.md`,
  Addendum 2026-11-21, G1). Source: M47 `interp.py`, `cluster/README.md` G4; `rounds/R8/cluster_out/M47_G4/`;
  `swarm/M47/REVIEW.md`; added 2026-11-19 by the referee of M47; rewritten 2026-11-20 by the round-8 knowledge
  review and 2026-11-21 by the cluster-result checker of G4, G4G

### K92. Which stage to target: Jacobian counts by running the exporter over dual numbers
- Lesson: Before a multi-parameter campaign, count at a random point. Run the exporter unchanged over a coefficient
  base of dual numbers (value + gradient mod p, one epsilon per unknown and parameter). This gives the exact Jacobian
  of the stage-L conditions at the point in seconds: stage 12 in 18 s, stage 14 in 100 s for (AX_p).
  - Read the expected dimension of the failure set as d - (R - r_c), where d is the parameter dimension, R the number
    of rows and r_c the rank in the unknowns. Check that the parameter columns raise the rank to min(R, r_c + d). The
    first stage with R - r_c > d is the stage to target, with margin R - r_c - d.
  - Before counting a part whose solution set contains a symmetric (Killing) family, impose its forced zeros: rows
    of the form c x in a low deviation (print the low rows with all parameters symbolic).
  - Trust a count's "solutions exist" no more than its "empty". It cannot see zeros at infinity or excluded by a
    target, nor components on which the rank drops.
  - Check the dual Jacobian once against the polynomial engine entry by entry, at the levels you count.
- Scope: (AX_p), even sector (M100, `swarm/M100/pcounts.py` over qslib's pcross), stages 4-14.
  - (i) and (ii-a) are expected empty from stage 11, with margins 6 and 8. Stage 10 fails for (i) over every
    parameter point. (ii-b) is expected empty from stage 10, margin 1 after the forced s1 = 0. Pressure adds one
    effective unknown per stage.
  - It reproduced the vacuum records, M35's (i) slices at stages 10-11, and K7's two pressure cases.
  - It was wrong twice, both times pessimistic, in parts (ii):
    - (ii-b) at stage 9, before s1 = 0 was imposed (in vacuum too);
    - chart B at stage 10: clean on seven (c0, p0)-planes and on h^ = 0, where it predicts finitely many failures.
      Unexplained.
  - The vacuum line system's excess equals M40's even cubic at stages 10-14
    ([[f04ab334|Sector counts of M40's model and the excess cubics (M100 check, U38)]]).
  - The odd sector has no pressure engine.
- Evidence: the method is exact mod p. Its Jacobian equals the polynomial engine's at stages 7-9 with parameters
  symbolic and at stage 11 on a slice. The counts are CLAIM (three primes on the generic stratum); their reading is
  heuristic ([[028c727c|(AX_p) expected-dimension count, even sector (M100)]]). Source: `swarm/M100/result.md`,
  `swarm/M100/REVIEW.md` (verdicts 3-10); added 2026-11-26 by the referee of M100
- Reopen if: a count says "solutions exist" at the stage a campaign would target. Then test it on one line first (R11
  I89).

### K70. Weighted F4 (Kummer substitution): weight the guards too (g = 4 by default), check the sign on a line
- Lesson: msolve has only DRL. Substituting x -> y^w for any variable (unknowns, Rabinowitsch guard variables,
  parameters) gives F4 in a weighted order, and `[1]` is unchanged: K[y] is free over K[x], so J ∩ K[x] = I (a zero
  pulls back over the closure by taking w-th roots, guards included). Three choices: a covering vector for the
  unknowns, its scale k against the parameters (weight 1), and the guard weight g.
  - Covering vector: every unknown in some weighted top form, least maximal weighted degree (`swarm/M60/wsearch60.py`;
    `swarm/M104/wsearch104.py` for any msolve input). On (AX)(i) it turned DRL failures at 3 GB into `[1]` in 5-70 s
    at about 0.2 GB on every line tried, at stages 10-11, with three cores (M60's, CORE10, M50's). None exists for
    E_T's forms (K63) or M77's Q2PLANE input (at best 32 of 48 unknowns uncovered).
  - **The guard weight g** (each Rabinowitsch variable -> its g-th power) is the knob that carried to planes. Plane
    runs at 65521 (M104; memory and F4 counts do not depend on the node, times across CPU models do):
    - (i)'s plane h0 = 3 at stage 11, five weightings in one job per prime (both primes): x2 g4 and x1 g4 took
      1.8-2.0x less CPU and 1.4-1.6x less memory than the production weighting x1 g1 (1611 CPU s / 4.4 GB), and 7-8x
      less CPU than x2 g1. x2 g2 lost to x1 g1.
    - Z_0's plane at x2 g2: 47 GiB against x2 g1's 122.5 GiB, largest matrix 3.3x smaller, 2.4x less CPU on another
      CPU model.
    - (ii-a)'s chart-AN plane at x2 g4: 11.8 GiB and 21 min against x2 g1's 184 GB and 7 h 22 on another CPU model.
      The run's own preempted segment showed its node at least 1.6x faster, so the time gain on one model is
      probably 10-13x. At x2 g8 (same CPU model as g4) it took 3.2x the CPU and 1.8x the memory of g4.
    On generic lines, g > 1 cut CPU 1.3-4.6x and memory 2-6x on four of five systems (Z_0, (i), W11ALL's core, (ii-a)).
    On ET0 (E_T on h0 = 0) g = 1 was best on both lines tried (g = 2, 4, 8: 1.1-1.7x slower); ET0's plane is
    untested. The cost is not convex in g, too heavy loses, and dropping the guard rows is worse than any weight
    tried. No row statistic predicts g.
  - **The scale** k (the unknowns' weights times k, parameters weight 1): a U-shape with a sharp bad side (k < 1 or a
    parameter weight > 1: unfinished or 10x slower); beyond the optimum the closing degree grows about linearly in k.
    The row statistic lambda* (`swarm/M104/cal104.py`; the least scale at which every equation's top form contains
    its highest-unknown-degree terms, maximised over the equations without guards) picked the best line scale, or one
    within 10 % of it, on the lines of five systems (ET0's s = 2 included) and missed by 1.25x on ET0's generic line.
    A line's scale did not carry to a plane at g = 1: on (i)'s plane x2 g1 took 4x the CPU of x1 g1 (same node, both
    primes) where the line had them tied; at g = 4 the two scales tied. Choose k and g together.
  - **Lines give the sign, not the size or the best g.** Against g = 1 the lines' sign held on all three planes. The
    size did not transfer: (i) 1.9-4.6x CPU on lines, 1.8-2.0x on the plane; (ii-a) 1.3-1.6x CPU and 3-6x memory on
    lines, 10-20x and 15x on the plane. The best g did not transfer either: (ii-a)'s lines put g = 8 1.15-1.24x ahead
    of g = 4, and the plane ran 3.2x faster at g = 4. On all three planes the best g tried was the median unknown
    weight at the chosen scale ((i) at x2: g = 1, 2, 4 tried; (ii-a) at x2: 1, 4, 8; Z_0: 2 alone), on coarse grids;
    on lines it was not (below). A fourth plane kept its line's sign: M93's nr2 k 3 (line 2.3x, plane 1.6x at g = 4;
    M105). Heuristic.
  - **Calibration** (minutes; qslib since M105): `python -m qslib.calibrate IN --par P1,P2[,P3..] --mode g2 --linalg
    <the run's -l> --pairs <its -m>` runs g = 1 against g = 4 at the input's unknown weights on one generic line (any
    number of parameters; `--lines 2` for two) in the run's own msolve mode (K60), and prints the CPU, memory, rounds
    and largest matrix of each and a verdict (WEIGHTED / PLAIN / plain+twin / BOTH); `--grid` is cal104.py's grid of
    scales and g = 1, 2, 4, 8; `--write` writes the full input at the chosen weight; `--print-cluster` the same check
    as a cluster job. Inputs are reweighted with `python -m qslib.msolve reweight IN OUT --guards g` (SETS each guard's
    exponent; `--w v=k` multiplies, as `prof104.py --rekummer`, whose files it reproduces byte for byte). Calibrate on
    generic lines (a coordinate line can be far easier: Z_0's h = 3). **Which g to send:** g = 4 unless the line check
    says g = 1. The median unknown weight is not a rule: on 26 Nov's units it missed in both directions (M93's g0 edge:
    g = 1 best by 1.2x where the median is 3; X43's DRL units Bs, utT, vtT: g = 4 better by 1.9-2.2x where it is 1);
    g = 4 was within 1.7x of the best on all 19 objects where it ran, g = 1 out of memory or 1.9-20x slower on ten
    (`swarm/M105/PRIOR_ART.md` Sec. 5). A heavier weight can beat g = 4 where the lines cannot tell. On (AX0)(i)'s
    model-J chart AN (M106; three parameters, covering vector (3, 2, 4)) g = 16 ran a generic plane in 30 CPU s
    against g = 8's 79 and g = 4's 113 (3.8x), and it was the only weight whose volume fit 4.8 GB (g = 8 and 32 did
    not). There the median rule's g = 3 was 10x slower than g = 8 on the plane s = 1, and the lines (seconds) could
    not rank g = 4-16 (`swarm/M106/PRIOR_ART.md` Sec. 4, 8; `swarm/M106/REVIEW.md` verdict 9). A line where g = 1 wins
    still had g = 4's largest matrix 7.6x smaller (the g0 edge): for a memory-bound plane send both forms. The request rule is `rules/CLUSTER.md`, "Weights" (the
    user, 26 Nov: M105's draft with its referee's two changes, and `--guards 1,4,16` with a plane comparison for a run
    that decides a statement). When the plane decides something, also send the previous weighting. When the size of a gain
    matters, run the variants in one job (one node, as M104/P1): node models differ by 1.6x and more.
  - On the cluster, weighting decided planes that DRL had not:
    - (ii-a)'s chart AN (K18): 0.11.0 at x2 g1 23-37 h / 111 GB; master at x2 g1 6-7 h / 183-185 GB; x2 g4 21 min /
      12 GB.
    - The (AX0) stage-9 plane Z_0: M97 at x2 g1 about 2 h / 125 GiB, M104 at x2 g2 37 min / 47 GiB. The DRL forms
      were killed at 128 GB in degree 18.
    - W11ALL ((AX)(i) at stage 11, three parameters, W3 g1): 14 h 08 / 161 GiB at 65521 (M88).
    - On the workstation, (AX0)(i)'s three-parameter chart AN (M48/C10SYM's input; DRL: no answer at 84000 s on 32
      threads, 46 GB): (3, 2, 4) g16 in 3.5 min / 4.1 GB per prime on 4 cores (M106; checked by its referee).
    For a plane that must give `[1]`, submit the weighted form with or before the DRL one.
  - Solve mode (the points themselves) is not helped: the point count is multiplied by prod w_j over all substituted
    variables, so a zero-dimensional second route through a weighted form grows FGLM; M97's DRL solve-mode route died
    at 128 GB.
  - Controls: vdim is multiplied by exactly prod w_j. Use the vdim identity at a point (CORE10 on (1, -2, t):
    12048 = 2 x 6024; (ii-a)'s chart AN at (3, 5): 338 x 16, x 20; M97's single zero of F3 on h = 11 mod 101: 1 and
    32), and a planted finite set on a line where one exists: M52's chart B of the stage-9 rows on g0 = 6 gave
    1124 x prod w exactly for prod w = 1-8, in 7-64 s. A control that must come out non-unit over a curve of jets goes
    in DRL (or a weighted order without substitution), never in the Kummer form: the stage-9 control of (i)'s h0 = 0
    core on a line (prod w = 5443200 on its ten unknowns) stopped at 3 GB weighted (M88's referee); in DRL it still
    needed more than 6 GB (I95 checker, `swarm/M88/review/I95_CHECK.md` verdict 4).
- Scope: msolve 0.11 and master, 65521/65519. Planes with g > 1, all at 65521 and (i)'s also at 65519: (i)'s h0 = 3 at
  stage 11 (x1 g1, g4; x2 g1, g2, g4; M104/P1), Z_0 (x2 g2; M104/P2), (ii-a)'s chart AN (x2 g4, g8; M104/P3). Planes
  at g = 1: (ii-a)'s chart AN at x2 (M61/IIA10W, M84/MPLANE), Z_0 at x2 (M97/Z0W). Lines: Z_0 (h = 3 and a generic
  line), (i)'s h0 = 3 line, W11ALL's core line, (ii-a)'s chart AN (l1, l2), ET0 (s = 2 and a generic line), single runs
  on 4 threads (ET0's generic line on 16). Three parameters (M105): the lines of M93's chart units nr2 k 3 and ni3 k 8
  (g = 4 2.2-2.3x less CPU, largest matrix 3.8-9x smaller; the referee reproduced both, ni3 on a second line); nr2 k 3's
  plane at zg^4 took 340 CPU s / 2.6 GB against the plain plane's 536 s / 5.2 GB on another node model (M93/GATE
  30658145; a job-log reading). Three parameters (M106): (AX0)(i)'s chart AN, its volume at (3, 2, 4) g = 8, 16, 32
  (4.8 GB cap), its planes at g = 1-16 and its lines, both primes for the volume. Not tried: g > 1 on the wall runs of R11 I93 and on ET0's plane (R11 I94); M93's g0
  edge at zg^4 above 128G (R11 I100); a weighted parameter on a plane (on lines always worse). Singular is no
  substitute: on (i)'s h0 = 0 stage-11 lines, which msolve on the Kummer form decides in 2.4-6 s, `std` and `slimgb`
  in wp(level weights) without the substitution, and `std` in dp on msolve's own input, gave no answer in 25-58 min
  (under 0.7 GB; I95 checker).
- Evidence: soundness exact (algebra; ACCEPTED, re-derived by the referees of M60, M61, M97 and M104); runs CLAIM mod p;
  costs measured: single runs, P1 repeated at the second prime with the same ranking, P2 and P3 against baselines on
  other CPU models (`swarm/M104/REVIEW.md` verdicts 1-7). Source: `swarm/M60/result.md`, `REVIEW.md`;
  `swarm/M61/result.md`, `REVIEW.md` (verdicts 3, 4, 9); `swarm/M97/result.md`, `REVIEW.md`; `swarm/M104/result.md`,
  `PRIOR_ART.md`, `REVIEW.md`; `swarm/M105/PRIOR_ART.md`, `result.md`, `REVIEW.md`; `rounds/R10/JOBS.md`,
  `rounds/R11/JOBS.md` (M61/IIA10W, M84/MPLANE, M97/Z0W, M88/W11ALL, M104/P1, P2, P3, ETL, M93/GATE);
  `swarm/M88/review/I95_CHECK.md`. Added 2026-11-19 by the referee of M60; rewritten 2026-11-25 by the referee of M61,
  2026-11-26 by the referee of M97 and 2026-11-26 by the referee of M104; controls and Singular 2026-11-26 by the I95
  checker; calibration (qslib, g = 4 by default) and three parameters 2026-11-26 by the referee of M105; (AX0)(i)'s
  volume and g = 16 2026-11-26 by the referee of M106 (`swarm/M106/PRIOR_ART.md`, `REVIEW.md`).
- Reopen if: a plane whose line said WEIGHTED runs faster at g = 1, or one whose line said PLAIN runs faster at g = 4
  (M93's s0 and ni3 pairs are the next tests); a row or profile statistic that predicts g (ET0 and M93's g0 edge are
  the cases to explain, R11 U41); a formulation removes the second parameter's cost (K65/K67).

### K73. The degree of a curve without F4: Newton branches mod p and a relation finder
- Lesson: Where F4 cannot solve a curve's plane sections, its size can still be measured: at a smooth F_p-point of a
  square system with a parameter t, Newton's iteration in F_p[t]/(t^K) gives the branch in seconds (exact, the
  precision doubles), and the rank of the K x n matrix of the monomials of total degree <= D in two coordinates on the
  branch (n = (D + 1)(D + 2)/2 < K) says whether a plane relation of degree <= D exists; none means every component
  through the point has degree > D, so a general plane meets it in more than D points. Controls: a planted random
  curve of degree D found at D and not at D - 1, and the branch re-checked by another evaluator (no truncation).
- Scope: M70 on E_T of (AX)(i) (11 x 11 square system, 280 polynomials, 5.5e5 terms): K = 8192 in 16-60 s, the rank at
  D = 125 (8001 unknowns) in about 90 s at 2.1 GB, mod 43 and mod 53; the dense rank is the limit (n about 8000 in
  3 GB). It gives a lower bound only; a relation found would give the degree and the equation of the projection. Over
  C it needs good reduction at the prime. Not a probe of other functions at the point: a function's valuation along
  the branch is 0 iff it is non-zero at the start point, so composing it with the branch says nothing beyond its value
  there (M73: F1..F5 along both E_T branches). The bound can be far from the truth: E_T's component through M65's
  real jet meets h = 1 in at least 183889 points (M79, numerical; K79), so no dense finder reaches E_T's degree.
- Evidence: exact mod p (M70 REVIEW verdict 6: reruns, compose check to t^8192, control at D = 125; M73 REVIEW
  verdict 4 for the limit). Source: `swarm/M70/et_newton.py`, `swarm/M70/review/ref_branch.py`; `swarm/M73/REVIEW.md`;
  `swarm/M79/REVIEW.md`; added 2026-11-22 by the referee of M70; rewritten 2026-11-23 by the referee of M79
- Reopen if: a structured (Hermite-Pade) solver is needed past D of about 125 for a curve of moderate degree
  (`rounds/R10/IDEAS.md` I40); not for E_T.

### K28. Re-centring along the axis: stage L+1 is stage L prolonged along xi; M40's test is a filter
- Lesson: A stage-(L+1) jet re-centred along the axis gives a Zariski tangent vector of the stage-L variety (M32 Lemma
  5, M37 Prop. T). With the whole re-centring vector xi(y) this is the next stage itself, at every axis-type jet and
  every stage: the conditions of stage L+1 with z are D Phi_(L-4)(y)[xi(y)], those without z never obstruct
  ([[c437be02|General re-centring identity at axis-type jets (M66)]]; at invariant crossing jets the nine with z are
  M(y) xi(y), [[d23b8cb5|Invariant stage 10 is the re-centring condition (M63)]]); M37's tangency tower (T.2, T.4)
  with the whole xi is the stage tower. M40's test keeps only the second-jet part: at the invariant jets of (AX) the
  odd second-jet velocity (q + 4hs, -q + (g - 4h)s) must lie in Pi(y) = (dP, du11)(odd tangent space) (M40 Theorem
  2), one test for (i) and for the nr2-half of (ii-a) that decides a slice in seconds. It sees two of the five
  obstruction dimensions (in outline), so it fails at exceptional parameters where stage 10 holds (K7): use it as a
  pointwise filter or a support reduction, not as an all-parameter route.
- Scope: M40: (R) holds with every jet transversally rigid on 20 slices (two primes). (R_B) fails at stage 9 on a curve
  E_q (degree 336 on g0 = 6; two primes, two engines); (R_A) fails at (1, 3, 39) mod 53 and, over R, on a real curve
  E_T through a certified jet in D_ell (M65; [[45dd7b17|(R_A) over R]] refuted). Stage 10 holds at every failure
  tested. Real transversal rigidity is false (M56; K66). The identity with xi(y) is proved at every axis-type jet
  (any second jet, every stage; M66).
- Evidence: proved (implications: M32, M37, M40 refereed; the identity: M63 REVIEW verdicts 1-3, M66 REVIEW verdicts
  1-2); exact (E_T(R): M65 REVIEW verdict 4); CLAIM mod p (rest). Source: M32, M37, M40 `theorem.md`,
  `swarm/M40/REVIEW.md`, `swarm/M63/REVIEW.md`, `swarm/M65/REVIEW.md`, `swarm/M66/REVIEW.md`; added 2026-11-18
  (rounds 1-7); rewritten 2026-11-22 by the round-9 knowledge review

### K27. Stage conditions as Taylor coefficients of one function
- Lesson: On Z_{L-1} the genuine level-L conditions are the degree-(L-4) Taylor coefficients of one explicit function
  (vacuum: Delta(u.grad|grad chi|^2), M18 Lemma 1; MHS: M19 Lemma 1), linear in the strain (M21, X24). Build exports,
  objectives and searches on these instead of assembling and projecting the full system.
- Evidence: proved (accepted). Source: M18, M19, M21 `theorem.md`; X24 `strain_check.py`;
  added 2026-11-18 (extraction from rounds 1-7)

### K55. (AX) systems are odd-even symmetric in the parameters
- Lesson: M31's (AX) conditions are invariant up to sign under (h0, g0, s0) -> -(h0, g0, s0) with a_n, s_j, ni_n
  odd and nr_n even. Every exceptional set is symmetric (hits come in +- pairs), a census needs half the points, and
  an eliminant on a line through the origin is even (chart u = t^2 halves its degree). The symmetry is geometric: the
  reflection z -> -z through the osculating plane of the axis at the crossing commutes with the half-turn, keeps the
  normal form and maps jets over (h, g, s) to jets over -(h, g, s); being an isometry it holds for every stage, every
  part and every engine, and needs no check per export.
- Scope: M31's exports (ii-a), (i), (ii-b) at stages 9-10 (the computed instance); the u-chart did not make the
  h0 = 0 eliminant fit in 3 GB. Parity makes face roots degenerate in closure arguments (K67).
- Evidence: exact (supports; referee's evaluation check). Source: M41 `sign_symmetry.py`, `even_line.py`,
  `swarm/M41/REVIEW.md` verdict 6; the mirror: [[2126543d|Jet dictionary at an axis-type crossing: torsion, Frenet
  shear, flux Hessian, sigma' (S1, M32)]] (f), `swarm/S1/REVIEW.md` verdict 10; added 2026-11-19 by the referee of
  M41; rewritten 2026-11-23 by the referee of S1

### K45. In a reduced jet model a solution "point" can be a family, and on guard loci the family changes
- Lesson: After constant-pivot elimination of the invariant stage-9 system, five even kernel coordinates of levels 7-8
  occur in no condition. Each solution "point" is therefore a 5-dimensional affine family of jets, and two of these
  coordinates enter the linearised odd matrix M. A pointwise test that sets them to 0 speaks for the family only after
  a check that the tested quantity does not depend on them: prove it on the parameters' chart, or keep the free
  coordinates as unknowns or repeat the test at random values of them. Re-check on every guard locus: there the family
  can grow, a coordinate can enter the test, or the free set itself changes, and then a model that holds the generic
  free coordinates at 0 is singular on the locus (no error message: Newton stalls or a tracker dies near it).
- Scope: M40 `m40_point.full_point` (default 0), and likewise M32's det M. e7_4 and e8_6 enter the columns Pp, q11,
  o3_3 of M. What the five are (M63, exact, every jet with h g != 0): the four even level-8 directions of ker T_9 and
  one level-7 direction ([[584ee5f0|Fibre directions are triangular in the z-exponent, stages 9-11 (M63)]]); the
  stage-10 conditions are affine in them, and the obstruction does not depend on them ([[f306189d|Stage-10
  obstruction at invariant crossing jets: five functionals (M63)]]). For Pi, (R_A) and E_T the gap is closed exactly
  on h g s != 0: M40's odd core composed with the even core EC9 contains none of them ([[176699ef|Even core EC9 and
  K45 for Pi (M70)]]). The reason (M96, exact, two engines): a move in the family changes every column of M by a
  vector of Z = span(e_500, e_320, e_140, e_311 - e_131), which the column space of C contains when s != 0, so the left
  kernel of C and kappa^T M are constant on the family ([[75e0c575|Odd system at invariant stage-9 jets: level-8
  block, free family through Z (M96)]]). At s = 0, where o7_0 no longer reaches e_311 - e_131, Z still lies in col C
  wherever h != 0 (the stream s(Im zeta^7) carries 13440 h (e_311 - e_131)), and the family's level-7 part is e7_0, so
  the same holds where h g != 0 ([[634ee970|Odd system and Cramer rule on the face s = 0 (M101)]]). At g = 0 the family
  has six members (k0 = e7_1 - (6 e3_3 + 3 h^2) e8_3 joins; level-7 parts span(d7, e7_1) where h s != 0), k0 moves M
  on row 500 only, so Pi is again constant where h s != 0; but k0 takes the stage-10 row [x^5 z] (coefficient
  proportional to kappa_6), which changes the left kernel of A ([[53994033|Cramer rule on the wall g = 0; Z_0 lies in
  V cup P (M103)]]). Method for a new wall: re-check the family's level-7 parts, M's derivative along each new
  direction and the left kernel of A on the rows the identity reads, coordinate-free, with the M63 and M96 referees'
  definition engines (`swarm/M63/review/ref_engine.py`, `swarm/M96/review/ref_lemma1.py`) with the 2-jet set on the
  wall: seconds, over Q (`swarm/M103/review/ref_g0_cge2.py`, `ref_g0_dM.py`; s = 0: `swarm/M101/review/`).
  At h = 0 the family has six members (e7_5 joins) and e7_5 enters the odd core N0
  ([[841e645a|M40's model on the guard plane h = 0 (M70)]]); whether Pi depends on it is not known (rank N0 was
  constant in e7_5 at the 26 F_31-rational jets of h = 0), so E_T at h = 0 keeps e7_5 as an unknown (M70's ET0).
  Nor is it free for the stage-10 functions: its compensated direction q (e7_5 = s; A q in h O^28) leaves F1..F3
  unchanged at h = g = 0 but moves F4 by 7680 s (4 e3_3 s - 3 e3_0) and F5 by
  4300800 s^2 (32 e3_3 - 1)(4 e3_3 s - 3 e3_0) (X45 `corner.py`, exact over Q): at the h-corner it is a pivot for F4.
  On s = 0 the free set is {e7_0, e8_0, e8_2, e8_5, e8_6} (M40's reduction at s = 0), not {e7_4, ...}: the 28 x 28
  even Jacobian in M56's non-free coordinates has rank 27 on s = 0 and 28 off it, and rank 28 in the s = 0 coordinates
  (exact mod 2^31 - 1 at random points and float SVD, M92). So M56's Q-model with e7_4 = 0 (M65's 'ET', M79's
  evaluators, M56's tracker) is singular on s = 0 and ill-conditioned near it (M70's kernel form: condition ~ s^-4
  where q != 0), and M70's cores hold on h g s != 0 only; at s = 0 hold e7_0 instead (`swarm/M92/prior/ea_newton0.py`,
  `swarm/M92/review/ea_cert.py`: regular, Krawczyk-certified at a real E_A jet). Pi does not depend on the free
  coordinates at s = 0 where h g != 0 (634ee970 above); h g = 0 on s = 0 is not covered. M40's own engine reduces at
  s = 0 and is not affected.
- Evidence: exact (M70 on M56's Q-model: REVIEW verdicts 3, 5; M63 REVIEW verdicts 6-7; s = 0: M101 REVIEW verdicts
  1-2, two engines; g = 0: M103 REVIEW verdicts 1-2, 5, two engines); mod p at sample orbits before (M40's
  referee); the singularity of the e7_4 models on s = 0: CLAIM (mod p at random points and slices) and numerical.
  Source: `swarm/M40/REVIEW.md`, `swarm/M63/REVIEW.md`, `swarm/M70/REVIEW.md` (verdict 5, Errors 4),
  `swarm/M92/PRIOR_ART.md` (T5), `swarm/M92/REVIEW.md` (verdict 4), `swarm/M96/REVIEW.md` (verdicts 1-2),
  `swarm/M101/REVIEW.md` (verdicts 1-2), `swarm/M103/REVIEW.md` (verdicts 1-2, 5); added 2026-11-19 by the referee of
  M40; rewritten 2026-11-26 by the referee of M96 and by the short referees of M101 and M103

## Gröbner bases, msolve, Singular

### K39. Whitelist-lint every msolve input
- Lesson: msolve 0.11 silently misreads at least 15 input forms (table in `qslib/README.md`). A scan for known bad
  patterns (M31's `scan_ms.py`) missed three classes present in tracked files: fractions in characteristic p and
  parenthesised guards (X13), `+-` in characteristic 0 (X36: one extra constant 1 per `+-`). Write inputs with
  `qslib.msolve.write_input`, run them with `run_msolve` / `gen_solve.sh`, lint every other input before trusting it,
  hand-written ones included (K40).
- Scope: msolve 0.11.0; master 0ae16f24 (K81) refuses 20 of the 30 silent cases of the table (exit status 1) and
  still misreads 10 silently (like terms, a zero coefficient not first, first-written coefficients >= 2^31, any >= 2^63)
  plus one new: `y-1+0*x` in characteristic 0 (0.11.0 spun there), and, as 0.11.0 does, exponents >= 65536 and a
  non-prime characteristic (M91); the lint stays mandatory for both builds (column "master" of the table in
  `qslib/README.md`). The linter is conservative; it cannot see a generator bug that is valid syntax (a truncated
  file, a missing comma before a negative term: warnings only).
- Evidence: exact (probes pinned by tests; referee reran 30 probes and the full lint); master: M84's run of the 38
  cases (`swarm/M84/runs/pitfalls_master.txt`), pinned since M91 for every master build by the master suite (41 rows,
  both builds; PASS on four builds). Source: M39 `result.md` Sec. 2, `qslib/README.md`, `swarm/M39/REVIEW.md`,
  `swarm/M84/REVIEW.md` verdict 4, `swarm/M91/REVIEW.md`; added 2026-11-18 by the referee of M39; rewritten 2026-11-25
  by the referee of M91

### K40. A shared library is a common-mode failure
- Lesson: when two engines both write, run and read msolve through `qslib`, a bug in the writer, runner or parser
  confirms itself. For a decisive claim keep one leg off the library: solve at least one slice with Singular
  (`std` / `vdim`) from text written by other code. That leg still needs the lint (K39): the referee of M51 wrote
  `zg*(guard)-1` by hand, msolve 0.11 read `zg*(x+y)-1` (x = 2, y = 3) as zg = 1, and that gave one wrong `[1]` and one
  wrong non-unit before the lint caught it. The same holds for Singular since `qslib.singular` (M90): its converters
  (`poly`, `ideal`, `from_msolve_input`) and `check_basis`, used by a lane and its referee, are one engine. Referees
  may run Singular through `qslib.singular.run` (running and parsing; the user, 24 Nov) but write the polynomial text
  and the check in their own code.
- Evidence: heuristic (process) + one incident (exact). Source: `swarm/M39/REVIEW.md`; `swarm/M51/REVIEW.md`;
  `swarm/M90/REVIEW.md` (verdict 1); added 2026-11-18 by the referee of M39; rewritten 2026-11-24 by the referee of
  M90

### K85. msolve's `-P 1` parametrisations: a minus sign, reordered and added variables, the radical
- Lesson: msolve's solve-mode parametrisation means x_i = -v_i(theta) / (c_i den(theta)) for the printed variables
  but the last, which is theta (characteristic p: den = 1, c_i = 1; characteristic 0: den = w'). msolve may reorder
  the variables (x^2, y - 1 prints ['y', 'x']) and, when no variable separates the points, adds a last variable `A`
  whose printed linear form lf is the added equation lf . (x, A) = 0, so theta = -(lf_1 x_1 + ...)/lf_n; an input
  variable named A then prints twice. In characteristic p w is squarefree (the radical): deg w counts distinct
  points, the printed degree counts with multiplicity (x^2, y - 1: 1 and 2). Read it with
  `Answer.parametrization()` and check it with `msolve.galois_orbits(par, check=polys)`, which substitutes every
  orbit; M40's and M68's readers tried both signs.
- Scope: msolve 0.11.0, characteristic 65521 and 0, systems of 2-3 variables (`qslib/tests/test_msolve_live.py`
  section 5; the referee's substitution of five systems, every rational root mod 65521 and every complex root at 50
  digits). Not tested: master's `-P` output; per-orbit multiplicities (not printed in characteristic p).
- Evidence: exact (substitution, pinned by tests). Source: `swarm/M90/result.md` Sec. 6, `swarm/M90/REVIEW.md`
  verdict 4, `swarm/M90/review/ref_param.py`; added 2026-11-24 by the referee of M90

### K44. msolve's `-S` (F4SAT) does not reliably saturate (0.11 and master); `-q 1` (signatures) refuses or crashes
- Lesson: with `-S` and `-g 1` or `-g 2`, msolve 0.11.0 and master 0ae16f24 return, with exit 0, sometimes the reduced
  basis of the first k-1 polynomials, unsaturated: (xy; x) -> (xy), (x^2 - x, y; x) -> (y, x^2 - x); sometimes the
  saturation: (xy - x, xz - 2x; x) -> (y - 1, z - 2). With `-g 0` the output is empty. A non-unit `-S` answer says
  nothing about the saturation. Use an explicit inverse (Rabinowitsch).
  - `-q 1` (signature-based F4) refuses inhomogeneous input ("Input system must be homogeneous"), segfaults at start
    on our homogenised h0 = 1 line, and segfaults on three homogeneous quadrics in three variables at 32003, 65521,
    2^30 + 3 and 2^31 - 1, where `-q 0` gives the 6-element basis. Not usable from our builds; and homogenising our
    inputs costs more than a signature criterion could save (plain F4 on the homogenised line reached degree 25
    without an answer where the inhomogeneous line closes at degree 17 in 146 s).
- Scope: `-S`: msolve 0.11.0 at 1073741827 and 2147483629, 4 toy ideals at both primes (X37) and 3 at 1073741827
  (referee of X37); master (workstation build) and 0.11.0 on the three examples above at both primes, identical (M91,
  reproduced by its referee). `-S` refuses 65521 and 32003 (both builds). It segfaulted on both large (AX) inputs
  within 6 s (0.11.0). `-q 1`: msolve 0.11.0 (algorithms assessment, 23 Nov; the toy at 65521 reproduced by the
  referee of M84); master's `-q` not tested.
- Evidence: exact (reproducible). Source: X37 `check_sat.py`, `runs/toy_saturation.txt`, `REVIEW.md`; also in the msolve
  section of `rules/COMMON.md`; `rounds/R10/algorithms/README.md` Sec. 3.1 and Sec. 7, `logs/toy_q.ms`,
  `logs/E_q1_m0_t4.txt`, `logs/H_hom_q1_t4.txt`; master: `swarm/M91/result.md` Sec. 3, `swarm/M91/REVIEW.md`; added
  2026-11-19 by the referee of X37; rewritten 2026-11-25 by the referee of M91

### K60. msolve's pair cap and log: cap the pairs on dense cores, measure the cap at plane size; judge by CPU time
- Lesson: on cores with dense rows, F4 rounds that select 1000+ pairs stall for minutes and gigabytes; `-m 300` removes
  the stall (chart Q != 0 of the line s = 1: `[1]` in 721 s, 2 GB). At plane size the same cap cost time: on the
  IIA10W plane ((ii-a)'s chart AN, 16 threads) 0.11.0 took 23 h / 111 GB with `-m 300` and 6 h 26 / 129 GB with no
  cap (one run each, different nodes): there the cap is a memory knob, not a speed-up. The same capped run took
  37 h 16 at 65519 on a third node with the same pair count: single timings vary at least 1.6x between nodes.
  - msolve's log stays block-buffered even under `stdbuf -oL`. A healthy run that looked frozen for 9 min was killed.
    Judge progress by CPU time and read the log after the run.
  - For a second prime with `-l 44`, take one in (2^15, 2^16), such as 65519. Below 2^15 msolve silently uses `-l 2`,
    which was 3-4x slower here. With `-l 44` (probabilistic linear algebra) a `[1]` is sound, a non-unit answer is
    not (`qslib/README.md`, Reading the answer). Since 25 Nov a rule (`rules/CLUSTER.md`): `-l 44` for every run whose
    expected answer is `[1]`, exact `-l 2` only where a non-unit answer is read.
- Scope: msolve 0.11.0; M48's cores (stage 10, 5-7 variables); the IIA10W plane at 65521 (M61/IIA10W against
  M84/PCAPCK). Not measured: master without a cap; the OOM risk of an uncapped exact run (`rules/CLUSTER.md`: exact
  runs use `-m 2000`).
- Evidence: measured (M48 `NOTES.md` 04:35 and 05:14-05:22); the plane: job logs, cluster-result checked
  (`swarm/M84/REVIEW.md` addenda 24-25 Nov; verdict 5 had only the trend). Source: M48; `swarm/M48/REVIEW.md`;
  `rounds/R10/JOBS.md`, `rounds/R11/JOBS.md` (M61/IIA10W, M84/PCAPCK); added 2026-11-19 by the referee of M48;
  rewritten 2026-11-25 by the cluster-result checker of M61/IIA10W 65519d

### K81. msolve master: the same F4 run, 3-6x faster; the build beat the solver options ranked above it
- Lesson: msolve master (commit 0ae16f24; builds per CPU type, `rules/CLUSTER.md`) runs the same F4 computation as
  0.11.0 (same answers, pair counts equal or within 0.1 %, other reducers): 4.2-6.1x faster on two known-`[1]` lines,
  3.1x and 6.1x on the IIA10W plane at 65521 and 65519 (7 h 22 and 6 h 09 / 183-185 GB against 0.11.0's 23 h and
  37 h / 111 GB, all `-m 300`, four nodes). The gain is the symbolic
  preprocessing (serial in 0.11.0: 51-62 % of its wall time on the lines, 72.6 % on the plane; 19-25x faster in
  master); linear algebra 1.0-1.2x; memory +30-38 % on the lines, +65 % on the plane. It gave more than the algorithms
  assessment's higher-ranked trace (K83: no gain) and took the cheap half of a fork (parallel preprocessing is
  upstream; a prime-field trace is about 2 person-days, not worth it now; `rounds/R10/algorithms/README.md` Sec. 5,
  `INFRA.md` Sec. 5). It is the build for every run (`rules/CLUSTER.md`), with checkpoints (K82) for long ones. A constant factor moves no wall:
  formulation stays first (K18).
  - Master's `msolve -V` prints 0.11.0: record the build and the binary. `qslib.msolve.msolve_version` reports a
    build whose help lists `--elim-drl` as '0.11.0+dev' (so the pitfall tests pinned to 0.11.0 skip it); since M90
    every Run carries it (`Run.version`, `Run.executable_path`, `Run.summary()`), `python -m qslib.msolve run` prints
    `msolve: <build> <binary>` per target and `python -m qslib.msolve version` both (so does gen_solve's header).
  - `-e` runs differ by default (`--elim-drl` on with at least as many equations as variables and more than one
    eliminated variable); `--elim-drl 0` is 0.11.0's computation (`run_msolve(elim_drl=0)`, refused for 0.11.0;
    gen_solve: `-x "--elim-drl 0"`).
  - Unreleased code, trusted like 0.11.0 for builds that passed the master suite (M91; `rules/CLUSTER.md`): no 0.11.0
    cross-check. The suite (`python -m qslib.msolve suite`, about a minute) runs 46 inputs with known answers (36 not
    the unit ideal: single planted points, near-units with one zero left, our pipeline's vdim controls) under 15
    option profiles on both builds and compares whole reduced bases, leading ideals, vdim, known zeros and solve-mode
    summaries, plus 41 parser pins; a referee's injected faults (a false `[1]` on a near-unit, one coefficient off,
    a nondeterministic `-t 4` rerun, a dropped element) were all caught. PASS on the workstation build and on v3, spr,
    znver4 (779 checks each). The tooling enforces the policy: qslib, `gen_solve.sh` and the drivers run the machine's
    master build by default, and only if the fingerprint of the binary with its libneogb, flint, gmp and mpfr has a
    PASS line in `qslib/msolve_passes.jsonl` (`python -m qslib.msolve which`); 0.11.0 only when named. A rebuild or
    a changed library (a dnf or conda update) means rerunning the suite. The parser still misreads 13 of the forms
    tested silently (K39).
- Scope: two lines at 65521 (the h0 = 1 chart AN line 893d02e9; the IIA10W line l1 da614562), `-g 2 -l 44 -m 300 -t 16`,
  14 runs on two node types (EPYC 7513 with the v3 build; Xeon Platinum 8580 with the spr build); `make check` 97/97 for
  the three builds. Same answers and pairs reduced; zero reductions equal on one line, 18914 against 18913 on the other;
  largest matrix 0.4 % larger (h0 = 1) or 2.5 % smaller (l1) in each dimension at 14-18 % lower density: not a
  bit-identical run. The plane: one run per prime and engine (M84/MPLANE, M61/IIA10W; 3.1x against 6.1x, most likely
  node variance, K60); pairs reduced equal at 65521, 391889 (master) against 392186 at 65519; 0.11.0 without a pair
  cap was about as fast (6 h 26, K60), master without one not run. Not measured at scale: znver4 nodes,
  linear-algebra-bound (E_T-type) runs, `-e`, solve mode; `-q` nowhere. The suite covers `-e`, solve mode, `-P 1` and
  a znver4 node (EPYC 9474F) on small inputs only (largest run 15 s, 183 MB; at most 4 threads), and a pass is per
  binary, tested on one CPU model (the v3 build on an EPYC 7543, not on the Xeon Gold 6230 nodes it also runs on).
- Evidence: numerical (single runs on shared nodes); the answers CLAIM mod p. Source: M84
  `rounds/R10/algorithms/INFRA.md` Sec. 1, `swarm/M84/runs/cmp_seg0.txt`, `cmp_spr.txt`, `makecheck_login.txt`;
  `swarm/M84/REVIEW.md` verdict 1; the plane: `rounds/R10/JOBS.md`, `rounds/R11/JOBS.md` (M84/MPLANE, M61/IIA10W;
  job logs, cluster-result checked: `swarm/M84/REVIEW.md` addenda 24-25 Nov); recording the build:
  `swarm/M90/REVIEW.md` (verdict 3); the suite and the fail-closed default: `swarm/M91/result.md` Sec. 1-3,
  `swarm/M91/REVIEW.md`, `rounds/R11/cluster_out/M91_SUITE/`; added 2026-11-23 by the referee of M84; rewritten
  2026-11-25 by the referee of M91

### K82. Checkpointing msolve with DMTCP: it restores exactly, on the same CPU type, from the image of that command only
- Lesson: DMTCP 4.2.0 (built in `~/opt`; Engaging has no module, and CRIU lacks the capabilities) checkpoints a
  multi-threaded msolve run. A restore after `scontrol requeue` on another node of the same CPU model, and the
  continuation of a run killed at its time limit by a new job on the same image directory, both ended with the
  reference's answer and identical F4 statistics (52635 pairs, 32940 zero reductions, largest matrix 176107 x 180101
  at 2.577 %). Driver: `swarm/M84/cluster/msolve_ckpt.sbatch` (`rules/CLUSTER.md`).
  - Same CPU type only (model name and flag set; the driver starts from scratch on another type): the image holds code
    for the node (`-march` builds, glibc's CPU-specific routines). Not tested across types; a mismatch should fault
    (illegal instruction), not compute wrongly.
  - One `<outdir>/<tag>` per command: the driver records the command (input sha256, `MSOLVE_VER`, options) and
    refuses a restore or an "already done" for another command (exit 4), and restores only images newer than the CPU
    signature, so a fresh start on another CPU type never restores the old type's image (`swarm/M84/REVIEW.md`, Errors
    2-3; fixed and tested by ORCH/ckfix). Directories started before 11-23 21:31 have no command record: there a
    resubmission restores the old run whatever input, options or build it is given; since the default build became
    master (25 Nov) the driver refuses to continue such a directory unless `MSOLVE_VER` is given (exit 4): they ran
    0.11.0 unless `MSOLVE_VER=master` was set. The build that computed is in
    segment 0's `cmd:` line, not in later segments' head lines.
  - After a restore msolve's TIMINGS span the downtime (read `<tag>.time.<n>` and Slurm); the log repeats the rounds
    between the last image and the kill and has a cut line; DMTCP notes "Failed to restore area between saved_break
    and curr_break" at every restore (harmless in both tests).
  - Images are as large as msolve's memory (1.2-4.1 GB on the test line, written in 2-5 s; 132 GB on the IIA10W plane,
    where Slurm's batch-step peak, 343 GB against msolve's 129 GB, included the image writing; on M88's W11ALL
    (master, 32 threads) 380 GiB, the request, against msolve's 161 GiB at both primes: request 2.4-2.7x msolve's
    peak); DMTCP renames a complete temporary file over the old image, so a kill during a write keeps the previous one;
    preemption gives no grace time.
- Scope: msolve 0.11.0, one input (l1_k24112_p65521, 2f975d23), `-g 2 -l 2 -m 300 -t 4`, Xeon Gold 6230 nodes, two
  restores; the plane run (M84/PCAPCK, 16 threads) wrote images but needed no restore; master under DMTCP ran 14-28 h
  at 161 GiB with hourly images and no restore (M88/W11ALL, both primes, `[1]`). Not tested: a restore at plane size
  or with master, a restore that fails half-way (it would end the job with a non-zero status and no done marker; a
  resubmission tries the same image again).
- Evidence: numerical (job logs read by the referee on the cluster). Source: M84 `rounds/R10/algorithms/INFRA.md`
  Sec. 2, `swarm/M84/runs/ckpt_test_slurm.txt`, `ckcont_test_slurm.txt`; `swarm/M84/REVIEW.md` verdict 2;
  `swarm/M84/cluster/msolve_ckpt.sbatch` (header); `rounds/R10/JOBS.md` (ORCH/ckfix, M84/PCAPCK); added 2026-11-23 by
  the referee of M84; rewritten 2026-11-24 by the round-10 close review (the `MSOLVE_VER` sentence: the referee of
  M91, 2026-11-25; master at volume size: the referee of M88, 2026-11-26)

### K89. OpenMP spin-wait: msolve master at 16 threads ran 12-22x slower on AMD EPYC 7352 nodes; PASSIVE removes it
- Lesson: with OpenMP's default wait policy, msolve master (v3 build) at 16 threads on AMD EPYC 7352 nodes spent
  84-93 % of its wall time in the pair update at a CPU/elapsed ratio of 13: W11H3L's line at 65521 took 51 s, and
  92 s on another node, against 3.6-9.4 s at 1-8 threads and 4.3 s at 16 threads with `OMP_WAIT_POLICY=PASSIVE` on
  the same node (idle threads sleep instead of spinning); at 65519 it took 147 s (no PASSIVE run). On a spr node
  (Xeon Platinum 8562Y+) every setting took 2.2-3.8 s. Such a run looks healthy (all cores busy) and can silently
  run into its time limit.
  - Since M91, `run_msolve`, `gen_solve.sh` and the cluster drivers set `OMP_WAIT_POLICY=PASSIVE` unless the caller
    set a policy, and log it (`omp_wait_policy=` per target; the drivers' header lines). Jobs submitted with older
    drivers keep their environment (Slurm stores the script): export it at submission. A DMTCP restore keeps the
    policy the process was launched with.
- Scope: one input (the in-plane line of h0 = 3 at stage 11, 65521 and 65519, `-g 2 -l 44 -m 300`), master v3 build,
  three default-policy runs on two EPYC 7352 nodes (node1294, node1339; Slurm gave non-contiguous cores) and one
  PASSIVE run there; one spr node. Answers unchanged (UNIT in every run; M91's suite passes under PASSIVE). Not
  measured: 0.11.0 at 16 threads, 32 threads, EPYC 7513 / 7543 and 9474F nodes, plane-size runs (whether the loss
  scales with the run), the cost of PASSIVE on long runs.
- Evidence: numerical (job logs, single runs). Source: `rounds/R11/cluster_out/M88_W11H3T/`, `M88_W11H3L/`;
  `rounds/R11/JOBS.md` (M88/W11H3L, M88/W11H3T); the defaults: `swarm/M91/result.md` Sec. 3, `qslib/README.md` ("Which
  msolve runs"); added 2026-11-25 by the referee of M91

### K90. The 1 TB scratch quota bounds checkpointed runs: a checkpoint write needs a second image, and a failed write stops msolve
- Lesson: scratch (`~/orcd/scratch`) has a 1 TB per-user quota that `df` does not show (it reports the whole file
  system; only a write sees the limit: "Disk quota exceeded"). DMTCP writes each new image next to the old one
  (`.dmtcp.temp`, renamed over it when complete), so a run with an image of size S needs 2S free at every checkpoint.
  A failed write ("writeAll failed during ckpt") stops msolve, and the run is lost back to its last image. On 25 Nov
  scratch held 1024 GB, 993 GB of it images: Q2PLANE 65521 (366 GB), M88's nine (23-92 GB), and the 65519 run's write
  stopped at 280 GB (job 30458361, exit 99). Two Q2-size runs (about 360 GB each) cannot both checkpoint on scratch.
  - `dmtcp_command --interval <s>` does not change a running computation's interval in DMTCP 4.2: images kept coming
    every 5 s after setting 3600 (login-node test with `sleep`, 25 Nov), and `--status` keeps the old value. The
    interval is fixed at submission (the driver's `<interval_s>`).
  - Pool (`~/orcd/pool`, a separate 1 TB per-user quota) takes images and run directories that scratch cannot hold;
    a run's `<outdir>` can be there, or its `<tag>.ckpt` a symlink to a directory on pool (msolve's own paths, which
    a restored image keeps, then stay valid).
  - Files copied to pool by one node had their mtime reset to "now" whenever another node queried their attributes
    (image and `cpu.sig` of Q2PLANE 65521: 16:49:36 at a probe's `stat`/`cat` on node5500-c1, 17:17:18 at a `stat`
    from the login node; data unchanged, sizes equal), until a read from another node made the writer return its
    NFS delegation (likely mechanism; one client alone never showed it). The driver restores only an image newer than
    `cpu.sig`, so such bumps can turn a restore into a fresh start. After copying a run directory: open every file
    once for reading from another node (`head -c1`), reset the mtimes (`touch -d`), check `image -nt cpu.sig`.
  - `CKPT_ONE=1` (driver mode, `swarm/M84/cluster/ckpt_one.sh`, 25 Nov) needs room for one image: the old one is
    removed when a new write begins, so a kill during a write restarts the run from scratch. Tested on the login node
    (800 MB process, images every 6 s: the old image went when each write began, the written image was never touched,
    the last one restored and continued); not yet on a production run.
  - Before submitting a checkpointed run, add up the images of the running ones (`find ~/orcd/scratch -name
    '*.dmtcp*' -size +1G`) and twice the new one's expected size (about the run's memory peak); delete `<tag>.ckpt/`
    when a run ends (K82), including cancelled runs.
  - Size by peak memory, not by today's images: an image is the memory at the moment of the write, and M88's moved
    between 64 and 147 GB from hour to hour (one grew 87 -> 115 GiB, another shrank 147 -> 125 GB) while their peaks
    were 156-358 GiB. A plan holds when every quota holds with each run at its peak (two images for a normal run, one
    for `CKPT_ONE`). Writes are short: 80-137 GiB in 1.5-3.5 min on scratch (0.7-0.9 GiB/s, 25 Nov 19:21-19:41);
    copies by `rsync` to the group pool ran at about 90 MB/s with five in parallel (85-125 GB in 15-27 min).
  - A running job's checkpoint directory can be moved without stopping it: right after a write (the next one is an
    interval away), a job copies `<tag>.ckpt` with `rsync -a`; on the login node, check the copy (sizes, mtimes),
    recall the delegations and reset the mtimes as above (`touch -r` from the originals), check stability over 30 s
    and `image -nt cpu.sig`, then rename the original to `<tag>.ckpt.scratch` and put a symlink in its place; delete
    the original. DMTCP writes the next image through the symlink. Done for M88's five runs on 25 Nov (19:48-20:10,
    one script per run; R11 JOBS ORCH/STORAGE rows). A copy job on node1291 was moved off it (a stat on pool hung
    there earlier).
  - Third place: the user's directory in the group's shared pool (`~/orcd/scratch/orch/gpool`; rules/CLUSTER.md:
    ours only below the link, at most 4.5 TB). With M88's five runs there, each quota holds at the runs' peaks.
- Scope: Engaging, DMTCP 4.2.0, msolve 0.11.0 and master; quota seen by test writes on 25 Nov (the limit's exact
  value from the 1024 GB at which writes failed); pool's quota from `df` on its mount.
- Evidence: record. Source: `rounds/R11/JOBS.md` (M77/Q2PLANE OUT rows of 25 Nov 15:41, ORCH/STORAGE NOTE);
  `rounds/R11/cluster_out/M77_Q2PLANE/Q2PLANE_65519_r4_30458361.txt`; ORCH/STORAGE rows of 25 Nov 19:06-20:15
  (the moves to gpool); added 2026-11-25 by the orchestrator

### K83. Trace learn/apply (Groebner.jl) does not pay on our lines; traces learned at 16-bit primes do not transfer
- Lesson: on the h0 = 1 chart AN line, Groebner.jl 0.10.11's `groebner_learn` cost 6.6 plain runs (472-482 s);
  `groebner_apply!` at the learned prime took 123-127 s against 72 s for a plain run; a trace learned at 65521 or 65519
  failed at once at every other prime tried (65519, 65497, 65479, 65521, 2^31 - 1); learned at 2^31 - 1 it replayed at
  2147483629, in 181-187 s against 109 s plain. The trace drops the 79 % of S-pair rows that reduce to zero but
  rebuilds every reducer row (14x as many). A failed apply returns flag false (not silent). So a trace for second
  primes would need 31-bit primes for both runs and was slower even there. Groebner.jl's plain F4 is a usable
  independent engine for lines (`swarm/M84/gb_trace.jl plain`; 1.8-2.6x faster than msolve 0.11.0 with twice its
  memory; slower than master, K81).
- Scope: one line (7 variables, 24 polynomials), 4 threads, workstation; 9 learn/apply prime pairs (2 of the 8
  failures on a fresh trace, the others after Groebner.jl's recovery from a failed apply; the referee's rerun added a
  third fresh-trace failure, 65521 -> 65497: `swarm/M84/REVIEW.md` verdict 3). Plane size, other lines and msolve's
  own tracer: not tested.
- Evidence: numerical. Source: M84 `rounds/R10/algorithms/INFRA.md` Sec. 4, `swarm/M84/runs/gb_*.txt`;
  `swarm/M84/REVIEW.md` verdict 3; added 2026-11-23 by the referee of M84
- Reopen if: second primes or censuses become the bottleneck on master and 31-bit primes are acceptable (a minimal
  msolve F_p trace driver, 1.5-2.5 person-days, INFRA.md Sec. 5; upstream PR #411 builds a trace over Q).

### K58. Eliminations with parameter-monomial pivots: Singular over the parameter field
- Lesson: When every pivot is a constant times a parameter monomial, run the elimination in Singular with the
  parameters as the coefficient field, `ring (0,h0,g0,s0)`.
  - Substitute v = -rest/c exactly, then cleardenom after each step.
  - Log every non-monomial content that cleardenom removes; it removes such content silently, and each one is a guard
    unless the quotient is already one of the rows (M62: 8h0 - g0 and 2h0 - g0 in the (AX)(i) core; check by an exact
    identity before running the guard locus).
  - Do not divide by non-monomial guards with t as a ring variable: that was far too slow.
- Scope: the full symbolic stage-10 core of (AX)(i) (55 c-jet-free rows, 18 pivots) took 113 s and 0.13 GB this way.
  The same core took 186 s and 1.8 GB with flint over Q[h0,g0,s0] on the cluster (CORE10). Not tried with
  non-monomial pivots.
- Evidence: exact (referee rerun, byte-identical core). Source: `swarm/M50/elim_line.py`, `REVIEW.md` (fix `gexpn`,
  Error 6, before reusing `elim_line.py`); `swarm/M62/REVIEW.md` (verdicts 6-7); added 2026-11-19 by the referee of
  M50; rewritten 2026-11-21 by the referee of M62

### K31. Local tool pitfalls (beyond msolve)
- Lesson:
  - Singular hangs under `ulimit -v` <= 2 GB; Singular identity checkers on 0.4-0.6 GB scripts abort under 3 GB ("no
    more memory" at 0.3-0.4 GB RSS): run them with SW_MEM_GB=5. Run Singular through `qslib.singular.run` (M90: no
    `ulimit -v`, an RSS watchdog and a process-group kill; `ok` only with exit status 0, its end marker last, no `?`
    line and no fatal text such as "trying to restart"; `qslib/README.md`), not through a lane's own runner.
  - Singular reads `x^2/3` as `x^(2/3)`; `continue` inside `for` skips the increment (endless loop); output
    redirected to a file is block-buffered (log with `write(":a file", ...)`); `division` by a non-monomial
    polynomial is quadratic in the dividend. Silent (referee of M90): `ideal G = ...;` declares G before its
    right-hand side is read, so a ring variable named G there or in a later definition is read as the new, empty
    ideal (`ideal I = I - 1;` is the ideal (-1)); a non-prime characteristic (`ring r = 65520, ...`) is replaced by
    32003 with a warning only, which `--no-warn` (used by `qslib.singular.run`) hides. Name identifiers apart from
    the variables (`qslib.singular` refuses clashes) and write ring lines with `singular.ring` (it refuses
    non-primes).
  - An address-space limit (`ulimit -v`) is not a memory limit: python-flint processes reserve 4-9 times their
    resident memory as address space and failed at 0.8-1.3 GB resident under 3-6 GB `ulimit -v` (M82: M72's "stage-11
    core fails at 3 GB" was this; the core needs 2.23 GB). Since 23 Nov `swarm/sw run` caps RESIDENT memory with a
    cgroup (`SW_MEM_GB`, no swap; `SW_ULIMIT=1` restores `ulimit -v`); the cap is hard (M27's `_nolimit` failed
    silently against the old one). A "fails at N GB" measured under `ulimit -v` before 23 Nov is no memory measurement
    (unchecked: (i)'s "stage-12 plane export exceeds 3 GB"; the assessment's homogenised plain F4, SIGSEGV at 2.0 GB
    resident under a 3 GB address-space cap).
  - msolve 0.11 under `ulimit -v` 3 GB without `OMP_NUM_THREADS` dies with SIGSEGV within 0.2 s, even with `-t 1`
    (OpenMP apparently reserves per-core thread stacks first); with `OMP_NUM_THREADS=1` the same input ran in 24 s and
    0.15 GB. `swarm/sw run` and `qslib.msolve.run_msolve` set the variable; a direct call must set it too, and a
    start-up crash is not a memory result.
  - JAX needs more than 2 GB of virtual memory; JAX on 4 cores under 3 GiB aborts (4 of 4 runs in M39) unless malloc
    arenas are capped (`MALLOC_ARENA_MAX=2`; `qslib.acceptance` caps them itself); importing numpy before setting
    thread caps hangs multi-worker runs.
  - `pkill -f <pattern>` kills the calling shell when the pattern is in its own command line (kill by PID);
    `from <other lane's module> import *` rebinds module-level paths; judge progress by CPU time.
  - `patch` is not installed on the workstation: use `git apply`.
  - The workstation suspends (about 30 min twice on 21 Nov; `journalctl | grep -i 'time jump'`): date stamps and
    wall-clock times jump by the sleep, CPU and monotonic times do not. Report CPU or monotonic time; a gap between
    wall and CPU time is a suspend, not a solver anomaly (X38's "clock discrepancy").
- Evidence: observed. Source: referee M32, M34; M27 `result.md` Sec. 4; M28, M35, M38 `NOTES.md`; M26 `result.md`;
  `swarm/M50/REVIEW.md`; `swarm/M59/REVIEW.md`; `swarm/M52/REVIEW.md` (tool note); `swarm/X38/REVIEW.md` (Errors 1);
  `ulimit -v`: `swarm/M82/PRIOR_ART.md` ("What is new"), `swarm/sw` (`run`); the silent Singular traps and the
  runner: `swarm/M90/REVIEW.md` (verdict 1, Errors 1 and 3), `swarm/M90/review/ref_log.txt`; added 2026-11-18
  (extraction from rounds 1-7); rewritten 2026-11-24 by the referee of M90

### K29. Exporter cross-checks that discriminate
- Lesson: Comparing two exporters by the ideal at a point is weak when the expected ideal is linear. Compare the F_p
  span of each stage at random parameter values at two primes, and special exports (guard charts) with the symbolic
  export specialised. A claim about stage L needs an export of stage L alone (stage-(L+1) pivots relabel stage-L
  polynomials). Engines that divide by g0 cannot be used at g = 0.
- Evidence: referee findings. Source: referee_round3 M31; M34 `NOTES.md`; added 2026-11-18 (extraction from rounds 1-7)

### K38. Cheap second engine: Cartesian residuals of a normal-form engine; symbolic when parametrised by line functions
- Lesson: An engine that solves for normal Taylor coefficients in gauge-covariant variables can be checked at any level
  in seconds to minutes: rebuild polynomial fields from its coefficients, compute the PDE residuals in x, y, z and
  compare with the engine's conditions and line quantities (strain, witness). This is the second engine a one-engine
  `[1]` needs (`rules/COMMON.md`, Standards; K57). It becomes a symbolic identity, not a sample check, if the Cartesian
  engine is parametrised by the line functions themselves (c_1 = exp(int lambda), c_3 from the gamma_3 dictionary,
  higher c_m free) and then recomputes the geometric line data from its fields: that shows the parametrisation is a
  section, with a stage-triangular inverse, and the stored polynomials are read in the engine's own variables, with
  no composition. Pivot unknowns are eliminated fraction-free (multiply by the pivot power, substitute numerators).
  An exporter's raw rows can be checked the same way: build its recipe independently, substitute numbers for all its
  generators, compare every Taylor coefficient. Pitfall: a per-variable degree bound for the fraction-free multiplier
  (M25's `elim5`: aT^3 conj(aT) where aT^2 conj(aT) suffices) leaves a spurious factor (a + i), harmless for real
  parameters; divide it out before any complexified use.
- Scope: at sample points for M35's engine through level 10 and, as M50's e50, for the (AX)(i) exporter; symbolic for
  M25's level-1 and level-3 output (L13) and Lemma 3, all 30 jets of stage <= 7 at a general point, 0.2 s (M71); qexp's
  raw rows at stages 5-11 against an independent recipe, 2 s (M71's referee). M35's pressure line system: not yet
  (R10 IDEAS I35).
- Evidence: exact at sample points (M35, M50); exact symbolic identity (M71 REVIEW verdict 6, ACCEPTED). Source:
  `swarm/M35/v3_cartesian.py`, `swarm/M35/review_checks/cart8.py`; `swarm/M50/REVIEW.md`; `swarm/M71/symb_L13.py`,
  `swarm/M71/review/ref_qexp_rows.py`, `swarm/M71/REVIEW.md`; added 2026-11-18 by the referee of M35; rewritten
  2026-11-22 by the referee of M71

### K64. Positive controls for a unit test on a line: stage L-1, or stage L-1 plus one polynomial outside I_(L-1)
- Lesson: the finite control for a stage-L `[1]` on a line is the stage-(L-1) core in the same chart, or that core plus
  ONE stage-L polynomial whose normal form modulo I_(L-1) is non-zero. Check membership first: CORE10's core[14] is
  (2h0 - g0) core[2], so "stage 9 + core[14]" is a curve, and it blew 2 GB. Run the control with the decided run's
  options. A planted point (constants shifted) checks only the writer, the guard and the parser. Such a control need
  not exist: decide a factor shared by two orders' stage-(L-1) denominators by an elimination (seconds) before using
  it as a control, since it can be an order artefact. Two orders share an artefact locus when one syzygy of the
  support lies in both their column sets: then both square sections are singular there while the full support keeps
  its rank; a third order, or the rank of the full support at a point of the locus, tells it from an intrinsic one.
- Scope: on (1, -2, t) both controls are finite and non-unit (1837 and 6024 points, 17 s and 214 s), where stage 10
  is `[1]`; a planted point solves in 0.05 s. For (AX0_2)(i) the stage-9 line systems already have no solution with
  g_M s != 0 (CLAIM, three lines mod one prime), so no stage-9 control exists there. The syzygy mechanism: X38's
  stage-11 orders degasc and degasc_r7 share the quadric cone 48 g s = (g - 8h)(g + 14h) on every plane and line
  tested (eight lines at 2147483647, two at 2147483629), because there one of the eight degree-5 syzygies avoids the
  15 columns the two orders leave out; degasc_rev does not share it (CLAIM mod p, M69).
- Evidence: measured; the syzygy mechanism CLAIM (exact ranks mod p at points). Source: `swarm/M51/REVIEW.md` item 1;
  `swarm/M59/REVIEW.md`; `swarm/M69/PRIOR_ART.md`, `swarm/M69/REVIEW.md` (verdicts 1-2, 6); added 2026-11-19 by the
  referee of M51; rewritten 2026-11-22 by the batch referee of M68, M69, M73

## Certificates over Q

### K22. Exact ranks without Gröbner bases; what mod p cannot say
- Lesson: An exact rank at a rational point needs no Gröbner basis: a non-zero maximal minor mod one prime bounds the
  rank over Q from below, an explicit solution family from above; the gcd of two minors over Q locates exceptional
  parameters. Mod p, "small" rationals (1/1000) are arbitrary field elements (they say nothing about the limit), and
  positive quantities (|B|^2) can vanish at small primes.
- Evidence: exact. Source: X15 `certify_ranks.py`, X21, X23; referee M1, M12, X2;
  added 2026-11-18 (extraction from rounds 1-7)

### K23. Exact certificates over Q: what worked
- Lesson: Whole-system Singular `lift` / `liftstd` over Q almost always timed out, and CRT reconstruction did not
  converge. Reduce first, certify after. What worked:
  - (a) lift only a minimal generator subset that is already unit mod p (M34: 5 of 19, 97 s);
  - (b) fraction-free elimination as a straight-line program, chart by chart, two independent checkers (M31);
  - (c) exact resultants with degree bounds (X30);
  - (d) for one parameter t, lifts over Q(t) in several variable orders, gcd of the targets (M22/X34: c(4k-13)^4); run
    time depends strongly on the order (M31 LD: 1.8 h vs > 11.5 h); for lines today use K65;
  - (e) restricted-support lift: cofactor supports from a Singular `lift` mod p, then the restricted linear system
    solved exactly over Q (flint, Dixon) and verified (M43: 18 polynomials in 5 variables at p0, 2913 x 3071, 70-160 s,
    where Singular `std` over Q gave nothing in 600 s);
  - (f) certificates through minors when the system is affine in some unknowns: if E = M0(p) + M(p) o, a common zero
    puts (1, o) in ker M, so all maximal minors vanish; a Macaulay certificate sum c_S D_S^h = h^D in the few
    variables p (pivots mod a 62-bit prime, exact fmpz solve) took 6-60 s where Singular std / modStd over Q gave
    nothing in 20 min (M44);
  - one and two parameters: K65, K67; generic lower bounds of a local length: K56.
  Checker pitfalls: Singular reading stdin continues after an error and still prints VERIFIED (read the full output
  and test every checker by fault injection); two checkers that share the code producing the certified polynomials
  are one engine for that step (recompute the polynomials with another library; K57).
- Evidence: proved (certificates refereed). Source: M31 `theorem.md`, `result.md` Sec. 4; M34 `cert_subset.py`; X30
  `certificate.md`; X34 `result.md`; `swarm/M31/cluster/lineD_gcd.py`; M43 `REVIEW.md`; M44 `corner/cert_minors.py`,
  `check_cert_sing.py`, `REVIEW.md`;
  added 2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-20 by the round-8 knowledge review

### K65. One-parameter statements over Q: fixed-support certificates, column orders, chains
- Lesson: a statement on a line (parameter t) that is `[1]` mod p lifts to Q cheaply as D(t) = sum C_i F_i in
  Q[t, x] (`swarm/M53/cert_line.py`):
  - cofactor support from one Singular `lift` mod p at a random t0; pivot columns fixed by one RREF at a random t*;
  - the canonical solution as a power series mod 100-170 31-bit primes, then Pade and CRT;
  - exact checks (flint and Singular), then gcd(D_1, D_2) over two column orders. The identity is polynomial in t, so
    only the zeros of the gcd remain.
  - Column orders matter: degree-ascending orders gave a D 2-3x smaller than the natural order. Non-guard factors can
    be shared by several orders, even by a whole family (M53: 8t^2 - 7 by three orders, t^2 + 1 by five; M54: all five
    degree-ascending orders shared a factor of degree 88, degdesc and nat one of degree 224, degasc_rev with rev only
    t^7). Probe the gcds of D mod one prime across order FAMILIES first (`order_probe.py`).
  - Calibrate the gcd test at stage L-1 (K64): on M54's stage-9 line system the eliminant mod p (degree 248) divided
    both D.
  - What else a denominator contains (M69, M102; (i) at stage 11): on six lines at two 31-bit primes X38's three
    sections share only linear forms (h, s, g, g - 2h, g + 4h: 12-26 of about 1600 degrees) and one order artefact
    (Fq, K64); the rest is a few irreducible factors of degree up to about 1500, different in each section. No locus of
    the stage-9 cover is shared: the equation of pi(H) (M96's pitchfork surface) divides at most one of the three, and
    fresh sections are regular at H points. A denominator is intrinsic only at the eliminant or at V(J_S) (X38
    `theorem.md` Sec. 4): there is no structural factor to strip before a lift (M93).
  - Root tests of denominators at small primes (p <= 53, where special points such as M96's H points are known): the
    X38 pipeline's square sections are singular at 18-72 % of a line's F_p-points, the support depends on the line
    (912-1987 columns at one point), and `core60.py`'s greedy elimination depends on the prime (51-54 polynomials), so
    P1 labels do not transport and only "regular at the point" carries information. The small-prime sections even lack
    X38's shared factor g + 4h (regular at (11, 8, 8) mod 13, which lies on g + 4h = 0) (M102).
  - The support, not a rescaling, sets the size: a guarded diagonal (monomial) rescaling of unknowns and rows with a
    fixed support and pivots leaves every non-guard denominator valuation unchanged (X38 `theorem.md` Lemma 3,
    ACCEPTED), whereas a support from a point lift in a weighted order cut (AX)(i)'s line certificate from 6585
    columns, d >= 3805 (CORE10, dp) to 1206 columns, d = 1583 (stage 11, wp(2,1,3,2,5)).
  - Pade of one random projection gives a divisor of the common denominator: use two independent weight vectors
    (`random.Random(seed)` re-created per entry gives a constant vector, so X38's brief compared one projection with
    itself), and check the identity on all rows (`swarm/X38/probe.py` degree, verify).
  - For several vanishing coordinates, certify them one at a time and set the proven ones to 0 (supports fell from
    1295 to 120, 9, 3, 3, 3 unknowns).
  - A reduced system taken from another lane needs its own reduction certificate: M54 replayed the generator inside
    M31's SLP class in 1 s (guards = the pivots' parameters, claims = the other lane's strings), checked by M31's two
    checkers; a guard on the target (s1) is used only inside the Rabinowitsch contradiction.
  - Rational reconstruction with a common denominator L at 10^6 coefficients: never recompute x L mod M over all
    entries when L grows (4 h timeout, > 150 GB RSS); go entry by entry, find new denominator factors by a bounded
    ratrec of y = x L (denominator <= 2^512, early-stopped Euclid), let only candidates that match the check prime
    enter L, and retry the failed entries with the final L (a second pass). The true L can exceed half the modulus
    (5521 of 7409 bits): entries met before L is complete then fail, and balanced ratrec of x cannot recover them (all
    21091 such candidates were wrong). With it, M53's largest link needs 28 primes instead of 45 (same certificate
    hash). `swarm/M55/recon_fast.py` has it; M57's `recon_biv.py` has the old, chunked pattern.
  - Cross-checking a cluster-sized certificate needs no cluster-sized tool: stream the JSON, recompute its content
    sha256, rebuild the rows from the export through the labels, and evaluate D rhs - sum C_i F_i at random points
    modulo fresh 62-bit primes (pure Python, about 1.5 min per 10^6 coefficients of 10^4 bits;
    `swarm/M55/referee/ref_evalcert.py`). This is a probabilistic check (Schwartz-Zippel) that binds the file to a fresh
    export; the exact assertion stays the full identity over Q by two checkers, unless a degree bound and enough
    evaluations make the evaluation determining (X54 REVIEW verdict 6). The gcd needs no factorisation: for monic D_1,
    D_2, gcd_Q = t^v exactly when v = min ord_t D_i and deg gcd(D_1, D_2 mod p) = v at one prime dividing no
    denominator. Every checker prints the content hash of the file it read.
- Scope: pivot systems up to 981 x 981 locally (about 2 s per prime; certificates of about 90k rationals of about 1000
  bits; 12 min and 0.5 GB on one core for both orders); M54 581 x 581 (0.65 s per prime, deg D 310 / 323, 34k / 59k
  rationals of up to 3700 bits; the whole proof reruns in 7 min). A first link of about 7000 unknowns ((AX0)(ii),
  M55) needs the cluster: 1.4 M coefficients, recon 16 min and 12.6 GB from 239 primes. Series files of such a link
  take about 1 GB on disk: delete them after recon. Two parameters: K67.
- Evidence: exact (M53 Theorems 1, 2; M54; M55; refereed). Reconstruction item measured (M53's link locally; L1CERT on
  the cluster). The two denominator items: CLAIM (mod p, sample lines and points; M102 REVIEW verdicts 1-2). Source:
  `swarm/M53/result.md` "Method", `theorem.md`, `REVIEW.md`; `swarm/M54/REVIEW.md`; `swarm/M55/REVIEW.md`;
  `rounds/R8/JOBS.md` (M55 rows); `swarm/X38/REVIEW.md` (verdicts 1-3); `swarm/M69/PRIOR_ART.md`;
  `swarm/M102/PRIOR_ART.md`, `REVIEW.md`; added 2026-11-19 by the referee of M53 and the orchestrator; rewritten
  2026-11-20 by the round-8 knowledge review, 2026-11-21 by the referee of X38 and 2026-11-26 by the short referee of
  M102; the random-evaluation bullet rewritten 2026-11-27 15:42 by the referee of X54 (`swarm/X54/REVIEW.md` verdict 6)

### K67. Two-parameter statements: bivariate certificates over Q; mod p, plane decisions from line certificates
- Lesson: a plane statement that is `[1]` mod p lifts to Q as in K65, with series on vertical lines, Pade, one
  horizontal line for the scale and interpolation in h0 (`swarm/M57/biv_cert.py`, `recon_biv.py`): 0.3-0.9e6
  coefficients of <= 750 bits, 40-90 primes, about 1 core-h per column order, exact checks in seconds. Each
  certificate leaves a curve D'_k = 0; three orders with no common zero off the boundary mod p close the plane
  without exact resultants over Z:
  - bound the local intersection numbers of ONE pair from below exactly at the shared boundary points
    (multiplicities, weighted orders at infinity, Newton polygons, one toric chart at a common rational face root);
  - if the bounds equal ord_g and Bezout minus deg of Res_h mod p, they fix ord_g and deg over Q (reduction raises
    the order and lowers the degree; the exact bounds go the other way);
  - then gcd(Res_h(A, B), Res_h(A, C)) mod p = power of g excludes every other common zero (Gauss's lemma; the
    h-leading coefficients must be constants prime to p).
  - A curve shared by every degree-ascending order (M59's C7: two lines and a rational quintic) is stripped exactly
    and closed by one-parameter certificates on each component (for s = N(t)/Q(t) multiply each row by Q^(its
    s-degree), guard T2 (Q^B g_M) - 1, check that the parametrisation covers every affine point).
  - Further closure tools (M59): shared singular points with a common tangent (i >= m m' + 1); face roots on edges with
    normal (k, 1) in the exchanged chart c = 1/tau; a third curve with a non-constant leading coefficient enters only
    through the gcd.
  - Pitfall: tangent cones compared after dehomogenising miss a common tangent along an axis; use Newton polygons.
    Parity (K55) makes face roots degenerate (strict transforms even in h).
  - Mod p only, where the plane's F4 is out of reach (X38, (AX)(i) on h0 = 3, stage 11): complete line identities on
    L + a vertical lines, a = the largest g-degree of the rows, with every numerator coefficient validated, ARE a
    bivariate identity ([[72c2e645|Plane certificates from line certificates (X38)]]; no spare-line heuristic). Then
    two formal resultants (against a mixture C + 2B where a pair shares a curve), their gcd, the fibre bound
    [[91e6b7a5|Fibre bound for three certificate curves (X38)]] (one exhibited point is the whole fibre), and the
    residual on the shared curve closed by weighted F4 (K70) on its parametrisation at the same primes (31-bit primes
    work in msolve 0.11). Expect such a residual: two orders shared the conic 48 g s = (g - 24)(g + 42) and the third
    cut it in 2317 points; mixtures cannot remove those base points.
  - A plane can reduce to a line (X47, (AX0)(i) on h = 0, parameters s, g_1): the guard equation solves g_1, pivots in
    s and z = k3v3 (factors z, 8z - 1, 24z - 1, 32z - 1) eliminate eight unknowns, and the sign parity of s
    (t = s^2, u = s k3v0, v = s k3v1) leaves twelve equations over the z-line. Two K65 certificates (rank 270, 192
    primes, 6 min on three cores, 1.2 GB; target t) and an exact gcd of six linear factors, each closed over Q at its
    fibre, decided the plane ([[23824c47|(AX0)(i) on h = 0 over Q (X47)]]).
  - Cramer circuits without expansion (X47, (AX0)(i) on h s g_1 != 0): for the target g_1^2 the multiplication
    matrix A(h, s) (1846 x 2336, support from one point lift) has a 1769-square minor M. Exact sparse left relations of
    the 77 other rows (supports of at most 135 rows, verified in Q[h, s]) and the adjugate give D(h, s) g_1^2 in the
    ideal, D = det M (nonzero by one modular value), in 71 s, with neither D nor the cofactors expanded. Since g_1 enters
    only through the target, this decides a three-parameter statement off the curve D = 0
    ([[6957894c|(AX0)(i) off the curve D(h, s) = 0 over Q (X47)]]); the curve itself is untouched.
    What a circuit cannot do: its det lies in (I : g_1^oo) ∩ Q[h, s] (a parameter power in the target cancels in
    Cramer's rule, so it is no guard), so det vanishes on the projection of every zero family with g_1 != 0. At
    (AX0)(i)'s corner the exact s = 0 graph of model J's raw rows puts s into every det, whatever the support
    ([[c1729b41|The s = 0 graph forces s into every (AX0)(i) Cramer determinant (X56)]]); a corner-adapted circuit
    (R11 I112) must strip certified powers h^a s^b and show that the rest is a unit at the origin (on lines: order at
    the origin = a + b). Look for such zero families before pricing a circuit at a boundary point.
- Scope: (AX)(ii-a) chart B, stage 10 (210 x 210 pivot systems; shared points: the origin, four points on g0 = 0,
  [0:1:0]; two orders were not enough: 29,110 common points mod p); (AX0_2)(i) (45 equations, square 422: the whole
  (h, s)-plane in about 6 core-h locally, three orders, 1.6-2.1e6 coefficients of <= 1060 bits, 47-60 primes).
  X38 (mod p only): 844 x 844 pivot systems, curves of total degree about 1580 with 1e6 terms; about 86 core-h of
  line sampling (6 x 1420 lines, 35 s, 1.9 GB each), four resultants of degree 2.2e6 (2 h, 1.9 GB each), residual
  analysis 2 min, the conic by F4 13-15 min and 1.3 GB per prime; a 2000-degree fibre gate stopped the merge although
  the conic shortcut took seconds. Over Q at that size: not tried. Three parameters ((AX)(i), (AX0)(i)): no complete
  method over Q (`rounds/R8/RESULTS.md` Sec. 2.1; a Cramer circuit confines (AX0)(i) to a curve, X47); X38's route
  costs about 100 core-h per plane mod p, while weighted F4 decided (i) at stage 11 mod p on all three parameters in
  one run of 104-186 core-h (M88, K63), and the plane h0 = 3 in 3-6 min.
- Evidence: exact (M57 Theorems 1, 2, Lemma C; M59 Theorems 1, 2; refereed); X38: lemmas ACCEPTED, the plane CLAIM mod
  two primes. Source: `swarm/M57/theorem.md`, `REVIEW.md`; `swarm/M59/theorem.md`, `REVIEW.md`;
  `swarm/X38/REVIEW.md` (verdicts 4-11), `swarm/X38/cluster/README.md`;
  added 2026-11-19 by the referee of M57; rewritten 2026-11-20 by the round-8 knowledge review and 2026-11-21 by the
  referee of X38; the F4 comparison added 2026-11-26 by the referee of M88; X47's two bullets ACCEPTED (exact),
  `swarm/X47/REVIEW.md` (verdicts 1, 2), added 2026-11-27 09:29 by the referee of X47; the corner limit of circuits
  proved (X56's prior-art check, `swarm/X56/REVIEW.md` verdicts 2-4), added 2026-11-27 16:22 by the referee of X56

### K75. Two-parameter projections through a small finite fibre: norms, lengths, proper models, Galois transport
- Lesson: when guarded linear eliminations (pivots free of the fibre unknowns) and a weighted sign quotient reduce the
  fibre over the parameter plane to a finite free algebra of small rank, the projection is decided without a plane
  Gröbner basis: (1) the coefficients of det(M_1 + lambda M_2) for the multiplication matrices of the residual rows
  vanish iff some sheet (nonreduced fibres included) is a common zero; (2) a finite model over a local ring Z_(p) or
  Z[r, z]_(p, r - r0, z - z0) whose closed fibre is empty excludes generic points (the image of a proper map is
  closed), and closed length >= generic length turns "known points + boundary jets = closed length" into an exact
  count with reducedness; (3) a minor that is nonzero at one p-adic root of an irreducible parameter polynomial is
  nonzero on the whole Galois orbit; (4) nonzero offsets from the generic formulas go into a case split whose cases
  each give a finite implicit container (resultants, K65 degree-preserving pencils). Pitfall: an equation divided on a
  chart and then specialised at the chart's guard can carry a hidden factor modulo the other equations
  (X41: H_old = (h^2/960) H_new mod (F, G) made h0 = 0 look like a component); recompute guard loci from the original
  rows.
- Scope: X41, the normalized first-order resonances of (AX) along the symmetric jets (rank 9 over the (h0, g0)-plane):
  finiteness of the stage-11 projection Gamma11, the exact count 1612 of its constructed part with an irreducible RUR
  of degree 806, generic stage-10 completeness, all on 4 cores in about 7 h, where a direct elimination on one line had
  died at 3 GB. The nonzero-offset cases were bounded, not located (their point location died at 64 GB on the
  cluster). Not tried on (AX)(i) itself, whose fibre is the 536-sheeted stage-9 cover with S_536 monodromy (K63).
- Evidence: accepted in outline ([[a43ac028|Normalized Gamma11 is finite (X41)]], [[3806c377|Constructed Gamma11: 1612
  pairs in one Galois orbit (X41)]], [[90646929|Generic normalized stage-10 resonances: nine reduced points (X41)]]).
  Source: `swarm/X41/gamma11_finite.md`, `constructed_norm_completeness.md`, `stage10_generic_completeness.md`,
  `rational_rur.md`, `swarm/X41/REVIEW.md` (verdicts 3-9); added 2026-11-23 by the referee of X41

### K77. Injectivity at every background: linearise in (background monomial) x unknown, then a row-space criterion
- Lesson: a homogeneous system M(p, a) U = 0 whose coefficients are polynomials in free background unknowns
  a = (a3, ..) becomes LINEAR over the remaining parameters p when every product (monomial in a) x U_m is a new
  unknown: N(p) Y = 0. If the coordinate vectors of the U_m lie in the row space of N(p), no background carries a
  kernel at p. Fraction-free eliminations with U_m last, recording every removed content factor, under several pivot
  orders, end in e_Um times contents; when the content sets have no common factor in one parameter (polynomial gcds),
  Gauss and Bezout give injectivity at every background for p off a hypersurface of the others, with no Gröbner basis.
  At sample points a Singular module std over Q[t] (t the last parameter) checks the criterion exactly in a second
  engine; an empty fibre over one point of each common factor's cylinder shows the failure set has dimension <= 1.
  - Exact exceptional sets (M76): linearise the parameters too, all but one, by Macaulay rows (A2^k row_i, k <= K;
    take the smallest K at which every e_U is in the row space mod p at a random point). The contents are then
    univariate, two irreducible factors either coincide or have no common root, so the exceptional set of several
    orders is read off by comparing factor sets (no resultants), and each common factor is decided by an exact rank
    test over Q(t0) (regular representation, or Singular over the number field). With two parameters left, "no factor
    common to all orders" already gives a FINITE exceptional set (not located); common curves are decided by the
    one-parameter method along them, the finite set itself by K80. Per-row factor sets (only the contents in the final
    row's history) are sharper than the global list.
  - Pivot orders matter: with M75's rule "one of the few smallest rows" the bivariate candidate sets reached degree
    3322 (all artefacts); random or other orders leave different, few common factors, and at every one met so far
    Prop. 1 held. A pivot-independent measurement
    of the true exceptional polynomial: Singular quotient(Mac_K, gen(e_u)) over F_p[t] (0.3 s; a pure power of the line
    parameter on all five lines).
  - Sufficient only: a failure of the criterion at a point is not a kernel. It fails where the system is not linear
    enough: at stage 10 only two of the three U are in the row space, at stage 9 a3 is an eigenvalue of a 3 x 3 matrix
    (the half really fails there on a curve, [[a2ecf21b|The v_s0 = 0 half fails at stage 9 (M75)]]); on the
    normalized system (a constant column) the constant never enters the row space, so it gives no container for
    Gamma11 without higher Macaulay degrees (M75's Idea A, CLAIM mod p).
- Scope: M75, the v_s0 = 0 half of J11 on X41's chart (N: 51 x 29 over Q[r, z, A2], rank 24 = 21 + 3): 2 min on one
  core, exact; every line took 0.1-0.4 s. M76: the five lines outside the chart (Macaulay K = 2, 138-165 rows, 1-3 s
  per order, common factors of degree <= 2) and the chart with (r, z) left (153 rows, 2-3 min per order, fmpz_mpoly).
  Walls: the chart with r alone (Macaulay in z and A2, K_z = 6, K_A2 = 3: 1428 x 5220) did not finish phase 1 in Python
  in 15 min / 2.15 GB (cluster M76/CHARTELIM, cancelled once M80 had decided F); Singular quotients over Q[t] on a
  line ran out of time or memory in 10-25 min (mod p: 0.3 s); exact one-parameter checks at an irrational line
  r = r0 (Q(r0)-coordinates, 306 rows at degree 2) did not finish in 10 min. Mod p a plain chart run is cheap too:
  the whole chart with U1 = 1 and the stage <= 10 rows alone is [1] in 3-4 min (16 threads, 2.3 GB; M75/LEAVES),
  where the lane's runs had stopped at its own caps (100 s; a random normalisation at 2.4 GB): give the whole chart a
  real time limit before splitting it.
- Evidence: exact, ACCEPTED ([[eae5508f|The v_s0 = 0 half of J11 on the five lines outside X41's chart (M76)]];
  [[b10530d6|The v_s0 = 0 half of J11 is injective off finitely many points of X41's chart (M76)]]; [[2b24f666|The
  v_s0 = 0 half of J11 at the finite set F of X41's chart (M80)]]; M75's form: [[f835a25f|The v_s0 = 0 half of J11 is
  injective off a curve of X41's chart (M75)]], superseded). Source: `swarm/M75/theorem.md`, `macelim.py`,
  `generic_verify.py`, `swarm/M75/REVIEW.md` (verdicts 2-3); `swarm/M76/theorem.md`, `uelim.py`, `rootcheck.py`,
  `chart2_elim.py`, `swarm/M76/REVIEW.md`; added 2026-11-23 by the referee of M75; rewritten 2026-11-24 by the
  round-10 close review

### K80. A finite exceptional set certified without locating it: generic rank, one prime, l-adic Newton polygons
- Lesson: when a criterion holds wherever a polynomial matrix A(p) has its generic rank rho (K77: every e_U in the row
  space) and the exceptional set F is finite but known only as the common zeros of several multipliers (one factor set
  per elimination order), certify rank rho at every point of F at once:
  - rho exactly over Q(p) (fraction-free elimination; the UPPER bound is what makes rank rho at a point enough);
  - the rank at a point is at least the rank at its reduction modulo a prime above l (number-field points included),
    so it suffices that every point of F is integral above l and reduces to an orbit of rank rho;
  - integrality: if every coefficient of every factor is an l-unit, the l-adic tropical curve of a factor is the
    normal fan of its Newton polygon; a point with l in a denominator lies on a ray common to a factor of every order,
    with a common root of the edge polynomials MOD l (gcd in F_l[t], not over Q). The common branches that survive
    (structural ones toward the chart's boundary) get the same test locally, in a toric chart or after one blow-up;
  - enumerate all reductions (resultants of each base-order factor with each order's factors mod l, gcds, factors
    over F_l and F_(l^k)) and rank each orbit; low-rank orbits must be excluded by the local test.
  No resultant over Q and no point is located. One prime suffices (exact computations plus Lemmas P and V; an unlucky
  prime fails an assertion or a test, it cannot pass falsely); a second prime and second code are the cross-check.
- Scope: M80, the v_s0 = 0 half of J11 on X41's chart: M76's F (eight orders, about 250 undecided factors up to
  degree (93, 50)); A_2 153 x 137 over Q[r, z], rho = 96; mod 2^61 - 1 about 44 orbits per target, rank 96 except at
  five non-chart points; 4-8 min per prime for three targets on one core. Exact resultants of factor pairs (41 s to
  minutes per pair, about 10^3 pairs) and Sylvester-degree integrality (resultant degrees drop at the common
  branches) were the dead routes. Pitfalls: assert the unit coefficients at every prime and in every chart; a checker
  must also verify that every expected test ran (M80 REVIEW, Errors 1). Needs a rank criterion: not at stage 10, where
  only two of three U are in the generic row space (K77).
- Evidence: exact, ACCEPTED ([[2b24f666|The v_s0 = 0 half of J11 at the finite set F of X41's chart (M80)]]). Source:
  `swarm/M80/theorem.md`, `certify.sh`, `swarm/M80/REVIEW.md` (verdicts 1-6; third prime, the referee's own
  integrality and enumeration code, an exact point of F over Q(i)); added 2026-11-23 by the referee of M80

## Local analysis at infinity, escaping solutions

### K53. Escape to a boundary point, uniformly in parameters: compare one embedded length with its generic value
- Lesson: At a boundary point z on persistent boundary curves, let L = length(c/I). Here c is the ideal of the
  reduced boundary curve germ (with tau) and I the chart equations.
  - If L(p0) is finite and L(p) >= L(p0) for generic p, no solution comes near (p0, z). Upper semicontinuity counts
    all branches and regimes at once, so no weights are needed (weighted, toric and syzygy closures failed: K41,
    removed; `review_log.md`).
  - L(p0) = 0, or L(p0) = 1 together with a rank bound valid for all p, settles the point outright.
  - L(p0) is cheap: exact rank A, truncated Macaulay dual spaces mod p (rigorous upper bounds, seconds) and Macaulay's
    bound. Local standard bases (Singular `std`, ordering ds) took more than 10 min even mod 32003.
  - The real cost is a LOWER bound of L at generic p, i.e. polynomial identities in p (K56); sampling gives only
    evidence.
- Scope: (AX)(i) stage 10 over p0 = (1,-2,3/2): z5 (L = 0), z_axis, z6, C1 n C5 (L = 1) cleared; O* cleared by M49
  (L(O*(p0)) = 17 over Q, and the exact certificate dim D_7(I(p)) >= 38 over Q(h0, g0, s0) gives L >= 17 near p0). So
  all of infinity over p0 is cleared, relative to qexp and CORE10 (CORE10's pivot structure (c) is exact; that it
  equals M50's independently exported core is CLAIM mod p). Positive control: L(z5) jumps 0 -> 2 on h0 = s0, where the
  stage-9 core escapes (K47).
- Evidence: proved (M46 Lemma E, Theorem 1, ACCEPTED; M49 verdicts 1-4 "ACCEPTED, given (c)"; M50 verdicts 3, 5).
  Source: `swarm/M46/theorem.md` Sec. 2, 5, `REVIEW.md`; `swarm/M49/REVIEW.md`; `swarm/M50/REVIEW.md`;
  `rounds/R8/RESULTS_REVIEW.md` item 3;
  added 2026-11-19 by the referee of M46; rewritten 2026-11-20 by the round-8 knowledge review

### K56. A generic lower bound of a local length: a rational dual basis, verified as identities
- Lesson: To show dim O/(I(p) + m^{e+1}) >= N for generic parameters p:
  - Interpolate a kernel basis of the truncated Macaulay matrix as rational functions of p. Measure its degree first
    on two lines by Cauchy interpolation.
  - The degree depends strongly on the column order of the row reduction (here 16 for negative lex against 29-38 for
    degree orders).
  - Then verify (n) normalisation, (b) Lam(Phi_j) = 0 and (a) closedness under the variables as polynomial
    identities, in the UNREDUCED local variables. That keeps the pivot-series denominators out.
  - The check takes seconds; the interpolation is the cost (24 one-core tasks of 4 min).
  - For a second verifier, test Lam(x^beta Phi_j) = 0 directly; it needs no closedness.
  - Put faults at non-free monomials: a perturbation at x_i * (free monomial) is invisible to the closedness test.
- Scope: (AX)(i) stage 10 at O*(p), e = 7, N = 38, 3 parameters, 5 local variables; 2429 entries of degree <= 29,
  denominators g0^a (16h0+g0)^b.
- Evidence: exact (two verifiers, fault-injected). Source: `swarm/M49/verify_exact.py`, `cluster/README.md`,
  `REVIEW.md`; added 2026-11-19 by the referee of M49

### K47. A large root is not an escaping root
- Lesson: To find where solutions escape near a drop locus, follow one root across at least three eps and check that
  its B-norm grows like eps^-k. Taking "the largest root" at one eps can pick a static huge root. M42 did that: its
  "escape to O*" was a fixed root of B-norm 1.74e10; the real h0 = s0 escape goes to the orbit z5.
- Scope: stage-9 core of (AX)(i) on p = (1, -2, 1 + eps), eps = 1e-2 to 1e-4; other drop planes not tracked. The
  escape was then derived exactly (M46 Prop. 5, ACCEPTED: sigma = (9g0 - 4h0)/(24 g0 h0^4)(s0 - h0)^2 + O((s0 - h0)^3)
  to the cusp z5 of the boundary cubic C2, generic (h0, g0); stage 10 removes it at that order; referee: 80-digit
  Newton at four points).
- Evidence: numerical (msolve roots, 60-digit Newton by the referee). Source: M43 `esc_num.py`, `esc_match.py`,
  `REVIEW.md`; `swarm/M46/REVIEW.md`;
  added 2026-11-19 by the referee of M43; rewritten 2026-11-20 by the round-8 knowledge review

### K72. Degenerating jet families: bound the local generators, compare dimensions in the total family; bounded inputs, not saturated images
- Lesson: To decide whether a jet at a special parameter (a0 = 0, the crossing) is a limit of jets at a0 != 0, bound
  the number of local generators of the ideal uniformly near the special locus and compare with the dimension of the
  special locus. Where the crossing locus has its expected dimension (coordinates minus generators minus one), no
  component hides in a0 = 0 (Krull) and closure adds no condition; smoothness or reducedness of the special fibre is
  not needed (it adds only a0-analytic continuation). For invariant stage-9 jets the T-D syzygy gives 28 T rows and
  9 D rows, 37 generators in 47 coordinates wherever g0 != 0
  ([[e6dbe69f|Bounded stage-9 continuation at smooth crossing fibres (X40)]], [[36dd3176|Stage-9 closure is automatic
  where the crossing locus has its expected dimension (M95 Lemma K)]]). Ask it of the total family ((h0, g0, s0)
  moving): only its closure bounds an analytic solution (X40), and a frozen slice misleads. On h0 = 0 the C0 jets are
  isolated in their frozen slice but limits in the total family; at the folds of the branch locus the frozen rank is
  36 though the total family is smooth. Global saturation by a0 did not fit in 3 GB at stage 9 and answers only the
  projected question; an a0-adic division in projected coordinates is a chart artefact. For limits of obstruction
  images along a family, compute the image of the bounded input lattice (kernel saturated in the input; Smith form
  for an affine source), not the output-saturated limit: they differ by torsion (ranks 5 against 7, Smith orders 1,
  2, on X39's family and on an actual arc).
- Scope: stage 9 with g0 != 0 (W0 = 2 g0 a unit; not (AX0), where W0 = 0 at the crossing).
  - Closure is automatic at every crossing jet isolated in its frozen fibre up to the six free tops: generic fibres,
    the computed points of the branch locus B and the escape cone D, the (ii-a) jets on s0 = 0. Also at the C0 jets on
    h0 = 0 (total rank 37). At generic points of h0 = 0 there is no crossing jet.
  - Ranks measured mod p: five reduced fibres (X40); two points of B, E_T's point, (ii-a) jets, three C0 jets (M95).
  - Silent where the crossing locus is excess: the symmetric family L on s0 = 0, irrelevant to (AX). Silent at stage
    >= 10: the crossing locus has dimension >= 6, the components >= 5; there closure can cut, but it matters only at a
    non-symmetric jet that every computed stage admits.
  - Gives no exclusion anywhere it applies (K71). A dimension count without the generator bound does not suffice
    (a^2 = 0 has a smooth reduced special fibre).
- Evidence: proved (X40's lemma and M95's Lemma K, ACCEPTED; the lattice lemma, ACCEPTED); CLAIM mod p (ranks and
  fibres: two solvers or two Jacobian codes; the C0 hits in two engines; the arc, one engine). Source:
  `swarm/X40/closure_audit.md`, `moving_analysis.md`, `actual_arc.md`, `REVIEW.md` (verdicts 1-6);
  `swarm/M95/PRIOR_ART.md` Sec. 2-4, `swarm/M95/REVIEW.md` (verdicts 1-6); added 2026-11-22 by the referee of X40;
  rewritten 2026-11-26 by the referee of M95's prior-art check
- Reopen if: a non-symmetric crossing jet that every computed stage admits (a point of Z), or a stage-10 generator
  count that makes the crossing locus expected-dimensional.

### K78. Escape along the symmetric family: generator-level leading systems only exclude, quadratic terms or not
- Lesson: for non-symmetric stage-11 jets that approach the symmetric jets L as s0 -> 0 with the background
  unbounded, generator-level leading systems cannot show escape. The face system (s0 = 0: the normalized first-order
  resonances) has the finite projection Gamma11, so no escaping branch over a curve of (h0, g0), yet its initial
  systems on weight cones had solutions over every (h0, g0) (12 of 202 classes in X41's reduced coordinates; the
  K47/K53 pattern). Adding the quadratic and higher terms N of G = J(y)(1, xi) + s0 N changes nothing at generator
  level: in qexp's raw coordinates every monomial of normal degree >= 2 has an exact dominator (same condition, same
  background monomial, a shared normal, nonzero coefficient), so along every arc with s0 -> 0 and all normals -> 0 the
  terms of s0 N stay strictly below face terms, at every weight and whatever the backgrounds do
  ([[edcba67e|Exact-background domination along L at stage 11 (M78 Lemma D)]]), off an explicit failure set Z_D (2964
  curves of (h0, g0), among them g0 = 4h0, the corner of the elliptic face, h0 = 0, g0 = 2h0, 8h0, 6h0; and finitely
  many points). Hence: a raw face cone whose leading system has no torus zero is a genuine exclusion off Z_D (the
  face leading forms are necessary conditions there); a cone with torus zeros stays undecided with N as without (a
  leading-system solution is realised by some small perturbation of the generators). Escape is an ideal-level
  question: off Gamma11 every stage-11 solution with s0 != 0 satisfies c(h0, g0) + s0 lambda(a, xi) . N = 0. Reduce
  first with M64's product coordinate: if a_n is the lowest unbounded background, the jets translate at stage n + 3
  into bounded non-symmetric jets converging to a finite point of L; n = 8 is excluded where the v_s0 = 0 half holds
  (for every g0 != 0: [[5dcb6653|The v_s0 = 0 half of J11 along the symmetric jets is injective]], M80), n = 7 and
  n = 6 become finite-background questions at stages 10 and 9 (a non-symmetric germ at a resonance: I48,
  [[bb4140b9|The stage-10 second-order class has no zero on the normalized resonances (M77)]], and its stage-9
  analogue; or a failure of the v_s0 = 0 half there, which at stage 9 happens on a curve), and only n <= 5 is left,
  where no generator-level method can decide.
- Scope: stage 11 along L, the edge s0 = 0 only. Domination: raw qexp coordinates, (h0, g0) symbolic, stages <= 11
  (exact; at (3, 5) also stages 9 and 10). Not checked for X41's reduced rows (S, R2, R3, A, B), where M75's scan
  lives: its 156 `[1]` classes become exclusions only with that check (about 1 h, M78's follow-up), and its solution
  classes (the constructed family's cone (1,0,1,1,0), the conic U24) are classes of the reduced face system. At stage
  10 the face leading systems see X41's a3-pole on g0 = -6 h0 (calibration, CLAIM mod p).
- Evidence: Lemma D proved (ACCEPTED, the computation exact relative to qexp); first order and the product reduction:
  argument, accepted in outline; scan and calibration CLAIM mod p. Source: `swarm/M75/result.md` Sec. 2,
  `swarm/M75/REVIEW.md` (verdicts 8-11, Errors 1-3), `swarm/M78/PRIOR_ART.md` items 1-2, `rounds/R10/CHECKS_REVIEW.md`
  (verdicts 7-9, Errors 2-3); added 2026-11-23 by the referee of M75; rewritten 2026-11-23 by the referee of M80

### K86. A decided plane's own leading-order systems say nothing about its edges
- Lesson: when a plane h0 = c is decided (a unit ideal off its guards), its ideal is (1) in the torus, so every
  w-initial ideal contains 1. Every torus zero of the generators' initial systems on that plane is therefore a
  generator-level artefact, at every edge and in any coordinates (core or raw). Whether failing jets of the family
  meet the plane at its boundary (Route C) is a question about the family over the place h0 = c. Keep t = h0 - c as
  a ring variable with weight comparable to the coordinates', and work at the ideal level. Generator level gives only
  exclusions there, as in K78. The generators' supports at h0 = c are the family's (11 of 435081 monomials differ
  between h0 = 3 and 5 mod 65521), so the plane scan's exclusions do hold for the family.
- Equal characteristic (heuristic): with the uniformiser t, K84's (T1) holds on the plane automatically at some
  order, because theta^N lies in I_c near a boundary point. An edge's content is that order and (T2): t is a
  nonzerodivisor on I + theta^k there, which needs h0 symbolic near the boundary.
- Scope: M60's stage-11 plane core at h0 = 3 (97c10cc1), sampled weight rays, generator level, mod 65521. The
  argument holds for any decided plane or line. Not shown: anything about the edges themselves.
- Evidence: the argument (unit ideal, so the initial ideal is (1)) is elementary; scan and supports CLAIM mod p,
  reproduced. Source: `swarm/M87/PRIOR_ART.md`, `swarm/M87/REVIEW.md` (verdicts 1, 3; Errors 3-5),
  `swarm/M87/review/rerun.txt`; added 2026-11-25 by the short referee of M87's prior-art check
- Reopen if: a plane is decided only off extra guard curves (then those curves are edges too)

### K84. From a mod-p UNIT to characteristic 0 at one prime: thick boundaries, adapted charts, the family form
- Lesson: a `[1]` modulo p excludes only the jets integral at a place above p. A non-integral zero reduces to a
  boundary point q of a chart: by valuations, for one weight vector (Lemma V); where the order is high, through a
  weighted blow-up of that locus (Lemma V'); with the guard inverses as coordinates, a projective cover of the
  guarded system always works. The exact condition at q is one membership: no characteristic-0 point with
  theta != 0 reduces to q if and only if u (p theta)^N lies in I with u(q) != 0, i.e. q is off
  V(I : (p theta)^oo) ([[029cccaf|Valuative lift criterion: characteristic-0 centres above p are the points of
  V(I : (p theta)^oo) (X50)]]; textbook algebra). Every tool below is a sufficient test of it. Conversely, a closed
  point of V(I : (p theta)^oo) mod p on a chart with exact rows is the reduction of a number-field point: a
  counterexample, never an artefact of p. Passing all charts of a projective cover is equivalent to emptiness over
  Q, at every prime, so a one-prime lift of a true statement can only stall on the cost of a test. Charts with only
  necessary rows keep the exclusion direction only. The main test is the Nakayama step
  [[cec55bc5|From a mod-p UNIT to characteristic 0: thick-boundary Nakayama step (M83)]], with two halves:
  - (T1) theta^k lies in I + p at q. Mod p it reads theta^k in Ibar + theta^(k+1) in the residue ring at q
    (Nakayama there; in the mixed-characteristic ring the same display would already be theta^k in I_q): a
    statement on the k + 1 top pieces. A certificate
    D(t) theta^k in I + theta^(k+1) (+ localisation), from one degrevlex basis with t a variable, is far cheaper and
    sharper than comparing block-order families; D = 1 is common.
  - (T2) needs characteristic 0 (mod-p data never give it). Take it in **family form**, with the parameter t a ring
    variable: p is a nonzerodivisor on Z_(p)[t, 1/g][x]/(I + theta^k) at q
    ([[2e47fe33|Family form of the thick-boundary Nakayama step; etale and reduced-fibre criteria (M85)]]). One
    Groebner basis over Q with t a variable (reconstructed, verified in Singular, validated at p) gives it at every
    residue class at once; a jump of the boundary at a special value of characteristic 0 is (t - a)-torsion and does
    not matter. Taken one arc at a time (flatness over a DVR, Lemma G' over Q(t)), every root of a leading
    coefficient becomes an exceptional residue class: M83's form, whose (T2) classes were artefacts.
  - Where that basis is out of reach, decide (T2) at q at the associated primes of the special fibre
    ([[0ccb5a02|Lemma R with lengths: p-torsion is seen at the associated primes of the special fibre (M86)]], L1):
    the primes that dominate the parameter line are a statement over the DVR A_(p), given by the small basis over
    Q(t) whatever its leading coefficients do at t0; a vertical prime needs order 1 there plus (T2) with k = 1 from
    the same unit or a neighbouring chart (transfer). One ideal quotient mod p, (Jbar_k : (t - t0)) = Jbar_k, shows
    there are none ([[0a191581|Corner and thick units at one residue: Propositions K and V (M86)]]). Lemma E (etale
    boundary points) and Lemma R (reduced fibre) are special cases; reducedness is sufficient, not necessary.
  - At a corner point where theta = T fails (a root of D at which a sheet of the other divisor arrives), use
    theta = T U through Proposition K: three mod-p tests (the bad set reduced, a sheet through it, T U in
    I + (T^2) + T U pZ, seconds to a minute) plus (T2) of I + T and of the sheet. A certificate for T U itself
    (M85/CERTP) ran out of memory at 128-380 GB.
  - What remains exceptional: the roots of D, where the order of theta jumps in the family. They depend on theta: at
    a corner, theta = the product of the boundary variables removes them where a point of another divisor runs into
    the corner (D = 1 for the r-corner at two primes).
  - Where the escaping coordinates enter linearly (an affine chain), no (T2) and no basis over Q is needed: divided
    coordinates with a unit minor are integral at v, exact chain identities over Q give the valuations of the escaping
    terms, and what is left is a residue system mod p (X45 at M93's g0-edge, M40's model:
    [[00066630|Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45)]]; a raw-coordinate
    reduction onto a decided plane: [[20033f92|The integral part of W11ALL's h0-edge above 65521 reduces to the plane
    h0 = 0 (X45)]]). Where the residue system carries a positive-dimensional family (X45: at kappa_6 = W2 = 0 every
    residue equation vanishes on e3_3 = 0, e4_4 = h^3 s), go one order up, still without (T2) or a basis over Q (X48,
    [[00f9e6e1|The strata I105 and I104 of W11ALL's g0-edge above 65521 are empty (X48)]]): an exact residue graph
    over Z_(p) and an exact first-order identity J n* + R S1 = 0 on it (cancel the auxiliary factors of the selected
    determinant: they divide every numerator), then the order-two coefficient mod p must leave the image of [J | S1].
    Where the augmented rank drops, remove the exact common linear row lambda_i (R z - n*_ell g) before taking
    valuations; a binary quadratic pencil remains, read off base derivatives of the cached quadratic column (the
    tangent vanishes there). At its zeros, normalize twice (V = y / g; divide the rows that vanish on the solved graph
    by g again): an exact g = 0 boundary point and a unit Jacobian force g = 0 (16 directions over h^2 = -1). A
    selected-minor projection keeps artefacts where its pivots fail together: test necessity, then compute in the
    exact finite algebra (contract weighted bases by the guard weight and check that the contraction is a standard
    basis; source rows reducing to 0 modulo it give only source in contraction, so every point of the contraction is
    a source point; that it lists every source point needs the other inclusion, from msolve's contraction or a
    second engine: X54 REVIEW verdict 9; a parametrization whose degree equals the length, with distinct verified
    points, lists every point: X51's rank-divisor algebras). A single pole whose amplitude enters affinely gives a
    residue system (X48's Sigma for the e5_1 pole). When its unit is lost too (kappa_6 in m), integral pole
    coordinates make it cost nothing: t = 1/z, Z = g z (the amplitude), P = z P5 from a unit-pivot row, K = t T; the
    residues split by res(Z) into small residue systems and the bounded residue cover at z = 0, whose graph F x {Z = 0}
    is exact for every t; X48's tangent becomes (t n*, R) and its order-two, common-linear-row and pencil tests rerun
    unchanged (X51, [[420abca6|The stratum A and M93's finite g0-edge of W11ALL above 65521 are empty (X51)]]). Core
    poles still need leading-coordinate charts as M93's x-infinity does.
  - (T2) is sufficient, not necessary (X50): I = (p theta, theta^2) has theta^2 in I but p-torsion in every
    S/(I + theta^k), k >= 2. Under (T1), theta^k lies in I_q exactly when every class of S/(I + theta^k) killed by p
    lifts to a class of S/I killed by p (M[p], not p-power torsion: 029cccaf's note). Where (T2) fails, inspect that
    torsion before changing order or chart. Exact consequences f with (p theta)^a f in I (vertical rows) may be
    adjoined first. After full p-saturation (T2) holds at some order exactly when q is excluded, but the saturation is
    a basis over Q.
  - Use the thick ideal I + theta^k, never the radical: M46's reduced Lemma E (K53) is the case k = 1, and it cannot
    apply where the boundary is non-reduced.
  - Charts adapted to the Newton data bring every unit to order 1 except isolated loci; corners on which the chart
    ideal mod p has no zero cost nothing; the cost is set by the order k and by what the ideal contains.
  - (T2) without a basis over Q (X47, (AX0)(i)'s h-edge at 65521): after a unit pivot is eliminated by its formal
    root, the thick quotient is filtered by theta-adic pieces R/J_j. When the top coefficient ideal reduces by exact
    identities (q_j A_i - q_i A_j = E L_i: exact division over Q, p-integral, q_j a guard unit) to as many generators
    as its residue height (mod p: coprime projections plus a zero-dimensional pivot section), every mod-p syzygy is
    Koszul and lifts, so R/J_j is p-torsion-free. This replaced a 466-element reconstruction that failed at 7936 bits
    (HREG4FLAT).
  - Cheap (T1) at order k: when every row but a unit pivot starts at theta^2 with constant q_i E, cancel E with the
    pivot and divide by theta. Membership of theta^k then becomes membership of theta in a thin ideal mod theta^2
    (467 elements, 69 s, 1.3 GB), where the direct colon of the order-3 obstruction had timed out at 7200 s.
  - Walls where a pivot vanishes: first make a ratio (P/h) integral by valuations. Use a unit coefficient where there
    is one. Over an exceptional graph, the root of three equations with unit Jacobian is unique; identify it with a
    P = 0 solution over the ring with one more factor inverted and pull P = 0 back by injectivity. Then work in an
    adapted chart with relative (T1): adjoin (c z - 1) theta^k and theta^(k+1), which specialises only the top
    coefficient.
  - A residue graph that carries an exact theta = 0 solution: solve two rows formally at theta = 0, extend the other
    rows by exact compatibility identities, and compare with the actual zero through a unit Jacobian in coordinates
    that include theta: theta = 0 follows (X47, the graph at z = 1/24).
  - A free top-level direction breaks a raw graph argument; divide it out first (X49, the raw (h, s) corner of model
    J). Where the top unknowns enter only through a combination (U = s k8v0 - (2h + s) k8v1: the direction
    (2h + s, s, 0) changes no row), the expected s = 0 graph does not exist off a divisor (k8v1 != 0, an order-two
    obstruction) although the Jacobian has the expected rank. Exact quotient coordinates (Y = U + beta k8v6,
    T = h k8v6; every row F_low + aY + dT over Q, with constant a or d in two rows) are integral whenever the lower
    levels are, so top-level poles cost nothing, and they carry an explicit s = 0 zero with a unit Jacobian. In a raw
    level chain each level's top block may also leave columns that only later rows see (two per level at that corner).
    Lower levels: eliminate every level >= L by affine pivots with monomial coefficients (a necessary system P_L; any
    poles above L allowed); the s = 0 graph survives in P_L, and the same comparison closed "levels 3-6 integral"
    (L = 7). One unbounded unknown closes by a chain of graph comparisons: compare, divide the normal differences and
    the rows by the boundary, compare again, until the root is an exact zero (three or four steps for a k4v0 pole of
    any order). Where several raw directions are unbounded, initial-form tests left positive-dimensional necessary
    systems after one or two further strict steps (the s = 0 family reaches raw infinity along its free v0 unknowns),
    and at L = 6 the residue branches z = 0, 1/8 gave 10 + 30 exact centres of rank 13 of 14 with an s-tangent; the
    lift stopped there (X49 REVIEW_2).
  - Pitfall (X49 REVIEW_2 Errors 1): flint's `compose` substitutes simultaneously, so a point {h: 0, k3v0: -g_1/12 -
    h^3/3} leaves h inside k3v0's value, and an evaluator that reads only the face coordinates' exponents then takes h
    as 1. A rank 14 claimed at ten centres came from this; the true rank is 13. Check ranks at centres by kernel charts
    on the polynomial system (msolve), which evaluates every variable.
  - A sheet on which every row vanishes, with linear normal matrix of rank two and kernel V (X47, the g_1-edge): then
    n = tV + t^2 E, and the second-order affine equations in E closed the rank-two part mod p in seconds. The rank-drop
    locus needs another chart.
  - Pitfall: a generator loop `for (x, z, w, k, s, a), c in f.terms()` rebinds the names of ring generators; the
    guard built after it became the constant 217 iv^4 - 1 (HWALL2's z = 1/24 input). Comprehensions do not leak their
    names, plain loops do. After such a fix, regenerate and hash every input of the generator.
  - Reconstruction: use degrevlex with t an ordinary variable, or the reduced basis over Q(t). Block-order elements
    with t a variable have tails of high t-degree (Bn: 143) and heights far above 6200 bits even when the basis over
    Q(t) is small (Bs: 15 elements, 6 s). A reconstruction validates p only if p is not among the primes it dropped
    (M83 REVIEW Errors 2).
  - A class t mod v holds infinitely many t, and no finite set of primes empties it: a one-prime proof must close
    every class at that prime, whether or not the special value lies in the region of interest (D_ell).
- Scope: (AX)(ii-a) first target, stage 10, chart N in ratio form, the line g0 = 6 at p = 65521: ten units of orders
  1-5 and two empty corners cover stratum (a) (ACCEPTED); which units are closed: `attempts.md`, (ii-a) first target
  (M83, M85, M86); the genuine special class t = 3 mod v closed (CLAIM, M86). Costs at that class: only the units
  whose boundary jumps mod p there or that have no basis over Q(t) needed a basis over Q with t a variable (a3vwt,
  utT, vtT, a2vwt, Z2); the corners at their bad points and nr2wt, nr3wt cost minutes mod p (nr3wt's family: 5 GB).
  Singular alone builds the corner J2 = I + (T^2, T U) in 5 s (msolve 35 s), but not nr2wt's family Jbar_4 in 15 min
  (degrevlex) or 55 min (block order); msolve: 132-484 s. Costs on the line: order-1 certificates 2-60 s locally, Z2
  at its triple corner 1 h / 22 GB; order 4/5 certificates 569 s / 3.1 GB and 1547 s / 12.4 GB on 16 cluster threads;
  bases over Q with t a variable 122-634 bits, Singular verification 3 s to 5.5 min locally, 2.2-6.5 h on the cluster
  (a2vwt, utT, Z2); ideals that contain the 20-sheet e-divisor curve (Bn; the corners with theta = product): 552503
  terms, 94 % not reconstructed at 1116 bits. On the exact plane rows the wt-top forms are jointly homogeneous with
  (h0, g0) (deg h0 = deg g0), the e-top forms are not: order-1 wt-type (T2) statements on the plane reduce to one
  line, (T1) does not. Not shown: the plane, the strata (u), (c1)-(c3), residues of degree > 1 for Bs, Bn. Pointwise
  route (X45, X48, X51; W11ALL at 65521, one place, M40's coordinates, which are M60's core by an exact triangular
  map): the g0-edge with bounded low jet and h s units (X48 added kappa_6 = W2 = 0: the residue graph F, two vertical
  graphs, walls, the rank divisor, K0 and K1), the single e5_1 pole (X48; X51 with kappa_6 in m), so M93's whole
  finite g0-edge, the ordinary h-corner and its exceptional loci but one (X51, in outline), the h0-edge with integral
  raw coordinates; residue units in seconds to 100 s and at most 4 GB (guard weight 16); X48's selected-minor plane
  72 min / 51 GB on 16 cluster cores, its A1 wall out of memory at 64 GB until the sign descent u = h^2 (exact basis
  then 3 min / 10 GB), K0QF 34 s / 2.8 GB, the twice-normalized Jacobian 6 min locally; X51's pole chart (kappa_6
  in m with the e5_1 pole) every test under 25 s and 0.5 GB locally, Singular's plane checks 2 s to 9 min; not
  shown: core poles, the h-corner's rank-13 locus and its poles, s0 in m, parameter infinity. (AX0)(i)'s piece A at 65521
  (X47, model J, 3 unknowns, parameters h, s, g_1): jet infinity over the torus (order 6, basis of 64), the bounded
  s-edge (order 5, basis of 62), the bounded h-edge (order 4 on the simple-root open, order 2 on the walls z = 1/24 and
  1/32, the graph by a Jacobian) and the rank-two g_1-edge sheet, each check seconds to a few minutes locally; one
  cluster run (HWALL2's wall 32: 507 s, 12.6 GB). At the (h, s) corner: raw levels 3-6 integral, a single k4v0 pole,
  only z unbounded, first poles at levels 4-5 with the v4 unknown maximal (X49; seconds each). Not shown, and the
  lift stopped there: the (h, s) corner with several unbounded raw directions or a level-6 pole over integral levels
  3-5 (40 centres with an s-tangent); the g_1-edge at rank drop and with k3v3 a unit (reduced to finite h-sets and
  located residues, X49); the other guard corners, parameter poles, mixed jet infinity.
- Evidence: the lemmas proved (ACCEPTED, M83, M85, M86); units exact mod p and over Q, one prime, CLAIM as a whole.
  Source: `swarm/M83/theorem.md` (Sec. 2-4, 6, 9), `swarm/M83/REVIEW.md` (verdicts 1-16, Errors 1-2, Open ends 3),
  `swarm/M85/theorem.md` (Sec. 1-4), `swarm/M85/REVIEW.md` (verdicts 1-10, Errors 1-3, Open ends 3-4),
  `swarm/M86/theorem.md` (Sec. 1-4), `swarm/M86/REVIEW.md` (verdicts 1-12); pointwise route: proved (ACCEPTED), its
  residue units CLAIM at one prime, `swarm/X45/theorem.md`, `strata.md`, `swarm/X45/REVIEW.md` (verdicts 1-12); added
  2026-11-24 by the referee of M83; rewritten 2026-11-24 by the round-10 close review; rewritten 2026-11-25 by the
  referee of M86; rewritten 2026-11-27 02:43 by the referee of X45; X47's strata ACCEPTED (exact at 65521),
  `swarm/X47/theorem.md`, `swarm/X47/REVIEW.md` (verdicts 4-7), rewritten 2026-11-27 09:28 by the referee of X47;
  X49's raw (h, s) corner ACCEPTED (exact at 65521), `swarm/X49/theorem.md` Sec. A, `swarm/X49/REVIEW.md` (verdicts
  1-4), rewritten 2026-11-27 12:47 by the referee of X49; X49's continuation: levels 3-6 and the single k4v0 pole
  ACCEPTED, two single-direction strata in outline, the z = 0 centres' closure rejected, `swarm/X49/earlier.md`,
  `swarm/X49/REVIEW_2.md` (verdicts 1-9, Errors 1), rewritten 2026-11-27 15:25 by the referee of X49's continuation (Claude Opus 5.5); the exact condition at q and the (T2) bullet ACCEPTED
  (textbook algebra), `swarm/X50/principle.md` Sec. 1-2, `swarm/X50/REVIEW.md` (verdicts 1-7), rewritten
  2026-11-27 12:54 by the referee of X50; X48's strata ACCEPTED as an implication, its residue tests CLAIM at 65521,
  `swarm/X48/theorem.md`, `rank.md`, `k0.md`, `swarm/X48/REVIEW.md` (verdicts 1-13), rewritten 2026-11-27 13:59 by
  the referee of X48; (T1), M[p] and the contraction check made precise, `swarm/X54/REVIEW.md` (verdicts 5, 9),
  rewritten 2026-11-27 15:42 by the referee of X54
- Reopen if: a unit's family-form basis has p as a bad prime (p dropped from the reconstruction, or (G'3) fails); or
  a bad corner point where (B1) fails (a double point, cut at t0 = 27/5) resists Proposition K and Theorem L; or on
  the plane the certificates D vanish on curves that no choice of theta removes, or the vertical associated primes
  of a family mod p sit where the order of theta is high.

## Censuses and sampling

### K20. Sampling cannot exclude extra components
- Lesson: Random parameter samples, F_p-point statistics, fixed rational slices and Krull counts see only components
  that dominate the parameter space; a component over an image of codimension >= 1 is invisible, and a `[1]` decides
  only its slice. Test a pointwise statement with slices through a suspected component (>= 2 symbolic parameters), or
  search for components numerically first (K21).
- Scope: M32's evidence for (AXG'_9) (F_p statistics, slices G9c-e `[1]`) was consistent with a false statement: M36's
  real 3-fold Y' (image of codimension 2).
- Evidence: proved by example. Source: referee_round3 M32, M36, M37; added 2026-11-18 (extraction from rounds 1-7)

### K54. F_p census with a calibrated positive control: where a pointwise statement fails
- Lesson: To locate the exceptional parameters of a finite statement, test every F_p-point of the parameter space at
  many primes (stored symbolic export, mod-p pre-elimination with parameter pivots as guards, guard loci through the
  raw conditions: 0.2-1.3 s per point; 0.1 s for msolve -g 1 on a 9-row subsystem of CORE10). A generic
  sign-symmetric Galois orbit shows F_p-points at 1 - e^(-1/2) = 39 % of primes (an S_n orbit at 63 %), so a negative
  needs 15-25 primes (heuristic: an assumed group of the exceptional set, independence across the chosen primes);
  components defined over Q give ~p^dim points. Measured on a set known to be non-empty (a triple of CORE10 rows with
  a certified real zero; isolated points): F_p-points at 7 of 21 primes, about 1/3 as predicted.
- Scope: (AX)(ii-a) over F_p^2 at 25 primes (tested: nr2, ni2 in the radical at each point, since symmetric jets
  exist), (i) over F_p^3 at 11 primes, stage 10 (2.2 M points, about 10^3 core-h, no hit), and the four
  constant-coefficient rows of (i) with the stage-9 core over F_p^3 at 21 primes 29-113 (5.2 M points of the half,
  135 core-h for 53-113, no hit; triple hits isolated, pair hits about p/2 per prime); controls (ii-b) stage 9 (56 of
  143 primes) and (ii-a) stage 9 on h0 = 0 (8 of 15). Blind to orbits whose Galois group rarely fixes a point
  (regular action: 1/n per prime); a hit cannot be lifted pointwise (CRT works on a line eliminant). A census is
  evidence, never a proof. At small primes many fibres degenerate: CORE10's stage-9 cover has generic degree 535 at
  p = 29 and 41 (M67), and at p = 43, 47 a third of the F_p-points have an escaping sheet (the escape cone D, about
  14/p of the points: M31's four planes, 5g0 = 12h0, 5g0 = 12s0 and non-planar cone components, degree about 184 on a
  line) or a non-reduced fibre (about 0.8/p); at 65521 one point in 200 (M68). The cover's monodromy group is S_536
  if its generic degree is 536 ([[13abce5a|Monodromy of the stage-9 cover of (AX)(i) is S_536 (M68)]]: the upper bound
  is CLAIM, no specialisation gives it), and then an F_p-point carries an F_p-rational stage-9 jet with probability
  about 1 - 1/e. Measure the fibre degree per prime and per point before reading hits or labelling fibres as
  generic. A census counts F_p-rational points: on average about one per Q-irreducible component
  of a finite set (Chebotarev, Burnside), whatever its degree. So it cannot size a set or a plane section (the
  censuses saw O(1) points of E_T per plane, while its component through M65's real jet has at least 183889 points
  over h = 1, M79, numerical; K79), and a partial census at one prime says little about emptiness (M40's census of
  913 of the 2756 points of s = 0 mod 53 saw no point of E_A, which has a certified real point and of the order of
  1e4-1e5 complex ones; M92, K88).
- Evidence: CLAIM mod p (census), heuristic (reading); the monodromy exact given the generic degree, the degree
  CLAIM (`swarm/X54/REVIEW.md` verdict 2). Source: M41
  `result.md`, `census.py`, `REVIEW.md`; `rounds/R8/RESULTS_REVIEW.md` item 1; `swarm/M67/PRIOR_ART.md` (bad primes),
  `swarm/M67/REVIEW.md` (verdicts 5-6); `swarm/M68/PRIOR_ART.md` T1-T4, `swarm/M68/REVIEW.md` (verdicts 1-5);
  `swarm/M79/REVIEW.md` (verdict 1), `swarm/M92/REVIEW.md` (verdict 5); added 2026-11-19 by the referee of M41;
  rewritten 2026-11-25 by the short referee of M92's prior-art check; rewritten 2026-11-27 15:42 by the referee of X54

## Numerics

### K21. Real points: Newton in coefficient space, then Krawczyk
- Lesson: To find real points of a jet variety, run Gauss-Newton on the unreduced bilinear system of Taylor
  coefficients from random starts, separate components by local nullity and the rank of the projection to the
  parameters, then certify a point by interval Newton / Krawczyk (Arb, mpmath). This gave a rigorous counterexample in
  one lane session where Gröbner bases were out of reach. A certificate of a square subsystem with frozen
  parameters proves more than its point: the Jacobian block it certifies invertible makes the solution set near the
  point a graph over the frozen parameters (IFT), and enclosing the tangent (Neumann series with the certificate's
  preconditioner, or a ball solve of the full Jacobian) plus interval minors certifies the local rank of any
  projection, in seconds (X55: the second-jet image of M36's stage-9 set is 3-dimensional at both certified jets,
  checked by a second engine). It does not certify a patch of the branch: that needs a parametric inclusion with the
  parameters in a box (K46) and every guard boundary covered. Full-row contraction fails where the Jacobian is
  rank-deficient at every zero. A certified stage-L point is
  certified not to extend to stage L+1 in seconds when part of the obstruction is constant on its fibre: at general
  axis-type jets the coefficients of Phi_6 with z^>=4 do not move along the 23-dimensional stage-9 fibre, so an arb
  enclosure on the Krawczyk box plus a rank certificate of the level 7-9 block on the box suffices
  (`swarm/M66/c2_cert10.py`, 12 s). Pitfall: build that block at an exact solution of levels <= 4 next to the stored
  point; at the stored decimals (not a jet) its kernel is 21, not 23.
- Scope: M36 (706 unknowns, 765 equations); X3, X12, X1, X14, M18, X27, X31 certificates; M66 (non-extension of
  M36's two certified jets, [[cdb49a21|The 6-jets of M36's certified real stage-9 jets do not extend to stage 10
  (M66)]]). Homotopy continuation was incomplete (M31: 396 of 535 points); float64 continuation on Y' stalls at folds
  and near H (M66).
- Evidence: proved (computer-assisted, refereed). Source: M36 `cert9.py`, `jetsys.py`; X3 `certify9.py`; X12, X14, M18;
  `swarm/M66/REVIEW.md` (verdict 6); `swarm/X55/projected_rank.py`, `swarm/X55/REVIEW.md` (verdict 1); added
  2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-22 by the referee of M66; local-branch sentence
  2026-11-27 by the referee of X55

### K46. Real invariant jets of high stage need exact or multiprecision arithmetic
- Lesson: The real invariant stage-9 jets of (AX)(i) are very badly scaled: the largest Taylor coefficient ranges from
  9e5 to 3e100 at (1,6,1). Float64 at them gives wrong ranks (27 for the exact 26) and spurious sign changes. Evaluate
  CRT-lifted rational models at 128-bit points or work at >= 50 digits. Follow an invariant quantity (the 2 x 2 Schur
  complement det S), not a determinant on columns chosen in float64: one such choice contained a column that is
  identically zero. What worked at real jets (M56):
  - tracking: exact evaluation of the Q-lifted model at dyadic points, arb at 400 bits;
  - certificate: Krawczyk on X x T with T of width 1e-312 at 2000 bits, endpoint boxes inside X, the denominator
    bounded on X x T (at 400 bits the X x T version fails: cancellation in the monomial expansion);
  - second engine: transport the jet by the model's parametrisation (lifted to Q) into M36's JetSys, check all
    residuals, recompute the determinant there (3.4 min for 7 points);
  - choose pivots modulo p at the exact image of a rational point: rounded arb midpoints broke the rank identities
    (rank 335 for 332), and arb_mat.det then returned only a bound with midpoint 0; for the 334 x 334 full matrix use
    point evaluation (the interval version at 1e-301 boxes fails);
  - a second model by a parametric Krawczyk: certify the jet's image in the other model (CORE10) with the parameters
    in a box that contains the first certificate's, and match exact invariants (nr2 = q/2 to 361 digits). A point
    certified at the midpoint parameters only says nothing for the rest of the parameter ball (M65's transport; M65
    REVIEW verdict 5, Errors 5);
  - a pseudo-arclength tracker jumped sheets near folds: only certificates count; a float64 arc re-tracked on
    another machine or with another code version leaves the recorded path at such spots (4 of 195 half-arcs of M81's
    cluster run, two of them recovered with the old tangent rule): certify after re-tracking, compare the certified
    point with the recorded one, reach a lost point through another arc that passes it;
  - pitfalls (M65): Python max() and < on overlapping arb balls are no order (a maximum returned the first ball); a
    Jacobian missing terms gave linear Newton convergence at a fixed rate and a failing Krawczyk at a correct zero
    (print the convergence history; test J against central differences); per-coordinate relative scaling stalls a
    tracker or reports false folds when a coordinate crosses 0 (scale by level groups);
  - over C (M79 and its referee): float64 suffices in M70's 11 x 11 kernel form (the large jet coordinates are
    eliminated); in M56's raw 56 x 56 system float64 Newton and tracking work with column scaling at most points but
    fail at |s| ~ 1e-6 (scaled condition 1e21) and overflow where jet coordinates reach 1e20; complex Krawczyk (acb) at
    400 bits certifies a point of the raw system in about 2 s (w on 26 columns of C chosen per point by pivoted QR,
    scaled by powers of two from the ball bounds). A Krawczyk PASS there already gives rank C_I = 26 (the w-columns
    of the Jacobian are [0; C_I]); the box radius is 2^-rho max(|m|, 1), so a parameter box taken relative to |m|
    misses it when |m| < 1 (M81's internal check);
  - CORE10 at a real E_T jet (M81 and its referee): the stage-9 point with (nr2, ni2) fixed by elimination (core[0],
    core[2], core[3] are linear in s2v; one resultant in s1v; 0.2-1 s against 160-980 s for msolve's fibre), kept only
    if Newton with all five unknowns free keeps (nr2, ni2); then a parametric Krawczyk in arb with the E_T box as the
    parameter box. Follow every small-residual candidate and check that exactly one keeps (nr2, ni2): the residual
    ranking is weak (non-solutions reach 1e-7..1e-10 of the term scale). Float64 resolves CORE10's rows to about 1e-14
    of their term scale, but float64 Newton on the stage-9 core stalls at 1e-8..1e-7 on ill-conditioned fibre points
    and fails at coordinates up to 1e35 (30 of 72 real fibre points lost on one continuation of 1e-4): decide identity
    and uniqueness with limits in arb (256 bits), continue fibres in arb where float64 fails.
- Scope: M40's `m40_float.py`, `m40_real.py`, `t13_real.py` (float64) against `t17`, `t18` (exact, 50 digits) at
  (1,6,1) and (1,6,3/5); M56 on (h, g) = (1, 6); M65 (E_T(R) on M56's Q-model, CORE10's real cover, 1600-4400 bits);
  M79 (E_T over C at h = 1, 6341 points certified by its referee); M81 (CORE10 at 1464 real E_T points, 400-1000
  bits).
- Evidence: exact against float comparison; M56 items refereed. Source: M40 `NOTES.md` (dead ends), `REVIEW.md`;
  `swarm/M56/REVIEW.md`; `swarm/M65/result.md` Sec. 5, `REVIEW.md` (verdicts 4-5, Errors 5); `swarm/M79/REVIEW.md`
  (verdicts 1-2); `swarm/M81/result.md` Sec. 5, `REVIEW.md` (verdicts 2, 3, 8, 9, cluster-result check); added
  2026-11-19 by the referee of M40; rewritten 2026-11-24 by the cluster-result checker of M81/ARCS
- Reopen if: a weighting of the jet coordinates by level brings the real jets to size O(1).

### K24. Calibrate before reading a numerical result as evidence
- Lesson: About ten times in rounds 1-3 a stall was read as an obstruction (or a decrease as progress) and withdrawn.
  Before posting a floor or "no solution": run the solver on a planted or known solution of the same system, double
  resolution and validate on independent points, recompute projectors at each point, report the baseline hit rate.
  For multistart searches report coverage (Good-Turing f1/n, minima clustered modulo the full symmetry group) and
  calibrate with planted isolated and positive-dimensional zeros using the same objective, walls and start mode: hit
  rates differed more than 30x between plants, so a pooled rate overstates sensitivity. A "positive minimum" needs
  converged mixed-precision runs. Before quoting a least-squares floor, look at the Jacobian spectrum at the endpoint
  (condition number, small singular values, Gauss-Newton step sizes in them) and try a trust-region solver.
- Scope: L5, L1, P2, L4, M5, M13, M15, M16 corrections; M38 + MS10a (f1/n = 0.60; 5 of 20 isolated plants never hit,
  upper bounds about 2e-4 per start; pooled 1.7e-3).
  M7's planar S4 "floor" 1.9e-6 on L2's branch was not converged: cond(J) about 1e11, 28 singular values below 1e-4,
  Gauss-Newton steps O(1) in them; a trust-region solver kept lowering it (1.82e-6 -> 1.78e-6 in 60 steps at M = 12,
  9.0e-7 at M = 16); planar S4 at finite c_a is undecided (M44).
- Evidence: record (referee-confirmed); S4: numerical (float64), reproduced by the referee. Source: referee M2, M5,
  M13, M15, M16, M38 and its cluster addendum; M38 `result.md`; M44 `result.md` item 1, `spec.py`, `REVIEW.md`;
  added 2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-20 by the round-8 knowledge review

### K25. Numerical searches drift to the degenerate loci
- Lesson: Searches for non-symmetric jets at the first overdetermined stage (vacuum stage 10, MHS stage 11) all ended
  undecided: they land on the symmetric locus or drift to the guard boundaries (G = 0, dF ^ dG = 0, W = 0, magnetic
  symmetry, small strain), where residuals fall without a solution. Normalise grad p != 0, deflate isodynamic and
  Killing (up to a flux-function factor) solutions and magnetic symmetry, report the distance to each locus at every
  endpoint. Another search of this type is unlikely to decide: prefer exact elimination on slices, structure, or
  certified local exclusions.
- Scope: M16, X3, X12, M15, X5, X11, M18, M19, M38 (with MS10a/u/w: no zero in about 370k runs; lowest values
  unconverged near W0 = 0).
- Evidence: numerical. Source: those lanes' `result.md`; referee X7; `reports/quasisymmetry.tex` "Pitfalls met";
  `rounds/R8/JOBS.md` (MS10 rows);
  added 2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-20 by the round-8 knowledge review
- Reopen if: a formulation where the guards are not attractors, with a calibration (K24).

### K26. Truncated jets look non-symmetric
- Lesson: A truncated jet solution is a symmetric solution plus free top-degree coefficients, so it looks
  non-symmetric (and rank counts look flexible) until the obstruction appears, at about the 10-jet of B at generic
  symmetric seeds. Test symmetry on degrees <= n - 2 only, promote candidates several degrees, prolong counts to N >= 10.
- Evidence: numerical + exact. Source: C5 `kill_by_degree.py`; C2 `NOTES.md`; `reports/quasisymmetry.tex` "Formal
  rigidity"; added 2026-11-18 (extraction from rounds 1-7)

### K30. The surface-free test is a filter, not an objective
- Lesson: T = det(grad F, grad G, grad H) (F = |B|^2, G = B.grad F, H = B.grad G) is a cheap necessary test for
  fields without a flux label; normalise point by point (T scales like B^9) and check on independent points. Do not
  minimise it: lowering it raised the Boozer breaking eightfold.
- Evidence: proved + numerical. Source: L4 `lemma1_test_structure.md`; L1 `NOTES.md`; the round-1 screen
  `swarm/ORCH/screen.py` (removed 18 Nov, in git history); added 2026-11-18 (extraction from rounds 1-7)

### K49. Periodic linear problems: kernel from the monodromy of the regular ODE; determine the codimension
- Lesson: Fourier collocation of the original index-2 DAE gave singular values drifting like 1/N (useless as a
  kernel test); the index-reduced regular ODE with a high-precision transfer-matrix monodromy converged to 26
  digits and located a kernel to 1e-45. A discrete symmetry combined with complex conjugation can make
  det(M - 1) real up to a known phase: kernels then come in codimension one (sign changes), not codimension two.
  Determine the codimension before reading "no kernel on a scan" as rigidity, or a found kernel as generic.
- Evidence: numerical, referee-reproduced. Source: M45 `onetorus.py`, `regular.py`, `hp.py`, `theorem.md`
  Lemma 3, `REVIEW.md`; added 2026-11-19 by the referee of M45

### K79. Numerical monodromy sizes a fibre where F4 and censuses cannot
- Lesson: From one regular point, numerical monodromy over a parameter line (a fixed set of loops, every (point,
  loop) pair tracked, conjugates added at a real parameter value) collects distinct verified fibre points fast, and
  each can be made exact afterwards by a complex Krawczyk test in an independent model of the same variety. The size
  comes only from overlaps of independent runs and the saturation of one large orbit: within one run the recaptures
  are structural (relations among the loops), so single-walk capture-recapture underestimates by orders of magnitude.
  Record every detour a task takes: an edge "point -(loop)-> point" whose path is not recorded cannot be re-tracked.
- Scope: M79 on E_T of (AX)(i) over h = 1 from M65's real jet: M70's 11 x 11 kernel form in float64 (0.7 ms an
  evaluation, 0.15-2 s a loop), local and 4 x 62 cluster cores for 100 min: 183952 points, at least 183889 verified
  (numerical; [[edc3b52d|E_T's component through M65's jet meets h = 1 in >= 183889 points (M79)]]); the size a few
  1e5 (heuristic: pooled overlaps 2.3e5, saturation 2.5e5, both still rising). The referee certified 6341 of the
  points (5200 a uniform sample, all 1127 real ones) in M56's raw 56 x 56 system ([[902f1626|E_T has more than 10^4
  points over h = 1 (M79)]]; tools and pitfalls: K46) and re-tracked edges in that system (RK4, 10-50 times the kernel
  form's steps).
  Not a count: no closed orbit, no trace test, no upper bound. HomotopyContinuation.jl could not be the second engine
  locally (its symbolic build of the 130727-term system passed 2.5 GB in 10 s). Cluster copies of a file that the job
  rewrites held a zero-filled block (drop rows with exact zeros; re-verify).
- Evidence: numerical (the bound), exact (the certified points), heuristic (the size). Source: `swarm/M79/result.md`,
  `swarm/M79/REVIEW.md` (verdicts 1-5), `swarm/M79/review/`; added 2026-11-23 by the referee of M79
- Reopen if: an exact count is needed (close one orbit, about 3e6 tasks or 25 h on 62 cores, then a trace test), or
  another fibre has a known regular point (E_T on h = 0, the curves of I40).
