Last updated 2026-11-21 10:15 by the cluster-result checker of G4, G4G (Claude Opus 5.5)

# M47 review (round 8): (AX_p) with symbolic parameters ((ii-b) and chart B of (ii-a), stage 10)

Read in full: MISSION.md, PRIOR_ART.md, result.md, theorem.md, NOTES.md, cluster/README.md, cluster/*.sh, pgen.py,
pcross2.py, interp.py, sing.py, census.py, selftest_hc.py, wcheck.py, the logs in `work/*.txt`, and the M47 bulletin
lines. Also read: M35 theorem.md Sec. 4-5 and REVIEW.md; X37 REVIEW.md verdict 1; `rounds/R8/cluster_out/M47_PB/PB.txt`
(PB answered after the lane stopped). Reruns used a scratch copy of the lane's scripts on cores 0-3. Every process
stayed under 1.2 GB and ended or was killed by PID. The referee's scripts are in scratch, not in git.

- **Base plane** ((hh, g0) = (13/12, 6), (c0, p0) symbolic, stage 10, 65521; `pgen.py --coords hc --L 10 --hh 13/12
  --g0 6 --c0 sym --p0 sym --zero nr2`, then the four piece options of NOTES.md "PLANE").
  - The export was regenerated in 720 s / 1.1 GB. It has the same SHA-256 as the lane's cache.
  - msolve on it: chart B `[1]` in 23 s; (ii-b) s1, chart nr3, chart ni3 `[1]` in under 0.1 s each. Pivots
    20/14/17/19, all numeric, no guard, as logged.
- **Export against the original engine.** At two random points (c0, p0) = (-363/37, 367/49) and (239/2, -407/6), I
  compared the plane export with `qslib.engines.pcross.crossing` run directly in the original coordinates
  (h0, g0, p0, l0) = (hh - c0/2, g0, p0, c0 - p0). All 28 conditions agree as polynomials in the unknowns (88 s per
  point). This checks pcross2 and the export together, away from the slice.
- **Own Singular leg** (K40). My own text writer from the npz; zeros, chart scaling, Rabinowitsch inverse, and a
  linear elimination with constant pivots written in Singular, then `std`. No pgen, sing.py or qslib code.
  - Base slice: chart B and all three (ii-b) pieces are unit (0.1 s each).
  - Negative control on the slice (a3 inverted instead of a deviation): NOT unit (dimension 54), as it must be.
  - Base plane: (ii-b) s1, chart nr3 and chart ni3 are unit in 0.2-0.5 s.
  - Base plane, chart B: unit in 293 s, 0.39 GB (20 variables eliminated, 9 generators left). The lane's
    Singular run used its own pgen elimination and took 405 s.
- **Degree for G4.** I ran the stage-10 conditions on one random line (hh, g0, c0, p0) = base + t v that moves all four
  parameters (my variant of pcross2, 394 s). The maximum t-degree is 11, in E6[X^3] and E8[X^1]. At stage 8 it is 7,
  which equals the lane's direct four-symbol export. So D = 11 is the true total degree (with high probability).
- **interp.py in four parameters** (stage 8, D = 7, 330 nodes, three chunks, 6 min).
  - The interpolant is identical to the lane's direct four-symbol export, and `check` prints OK.
  - Fault injection (one coefficient + 1): `check` FAILED, at both points.
- **The six pivot points of PB's hh-line.** PB was undecided at six points of the hh-line. Four of them (hh = 0, 2,
  15/2, -3/2) lie on the lane's planes. The other two are hh/6 = (19 +- 4 sqrt 13)/68, mod 65521 hh = 32117 and
  hh = 25699. I generated numeric slices at those two points (99 s each): chart B `[1]`, numeric pivots.
- **Not rerun.** The other six planes (logs read), the 32009 plane, the censuses, R6, R7 and AXPi6 (cluster).

## Verdicts

1. **Coordinates and engine pcross2.** hh = h0 + (p0 + l0)/2, c0 = p0 + l0 is an invertible linear change (det -1).
   pcross2 differs from `pcross.crossing` only in the parameter set-up (diff read). The lane's test: identical at
   stage 8, at a slice and with all four parameters symbolic. My test: the stage-10 plane export equals the original
   engine at two random points. **ACCEPTED as a tool.** Conditions engine: Cartesian residuals through level 10 (M35
   referee, K38); the lane reran `cart8.py` at level 9.
2. **Lemma C, Lemma E and the chart split of (ii-b)** (theorem.md Sec. 2). **ACCEPTED** (proofs read).
   - The split is complete. (b1) puts s1 in the radical, so V = V ∩ {s1 = 0}. Then (b2) gives nr3 = 0 and (b3) gives
     ni3 = 0. Appending a radical member (pgen's `--zero2`) does not change V. The statement holds off the union of
     the guards of the three pieces.
   - Chart B is complete in both forms. In the ni2 form (planes) this is direct. In the b1 form (G4, PB, G4G), the
     stage-5 identity (16 hh + g0) b1 = -g0 ni2 gives ni2 != 0 => b1 != 0 whenever g0 != 0; on 16 hh + g0 = 0 the
     identity alone forces ni2 = 0.
   - pgen.Elim matches Lemma E: the substitution is c^d h(v = -q/c); it divides only by inverted guards and by
     monomials in units.
   - Claim (2), "the charts make (ii-b) lines cheap", is correct as measured: on the p0-line, chart nr3 takes 0.1 s,
     native nr3 42.5 s, and M35 needed 98-121 s.
3. **Observation P** (pivots depend on (hh, g0) only). **CLAIM: a computational observation about particular
   elimination orders, not a structural fact.**
   - Shown exactly mod p: the stage-8 four-symbol run; at stage 10, numeric pivots on lines and planes at fixed
     (hh, g0). At stage 10 with all four parameters symbolic it is untested.
   - It depends on the elimination order. The indicial coefficient of mr_0 in E4[X^j] contains 4 hh c0 (M35 Lemma
     F_p (iv)). The lane's own `prefer` run (R7, NOTES 06:58) used nr4 and p2 pivots that are not homogeneous in
     (hh, g0) at (c0, p0) = (1/6, 1/2); the lane attributes this to c0 and p0.
   - **What it gives:** nothing beyond the plane computations. A plane `[1]` at (hh, g0) is already the statement for
     all (c0, p0) over the closure at that (hh, g0); P only explains why that run needs no guard and is cheap.
   - **What it does not give:** anything at other (hh, g0). The non-pivot coefficients depend on (hh, g0), and an
     empty fibre at one point does not make nearby fibres empty (solutions can escape to infinity; K41).
4. **R1, R2** ((ii-b) and chart B of (ii-a) at stage 10 on the whole (c0, p0)-plane at (hh, g0) = (13/12, 6), no
   guard). **CLAIM at two primes (65521, 32009), cross-checked.** Evidence: regenerated byte-identical; matches the
   original engine at random points; msolve rerun; my Singular leg with its own elimination (ii-b: unit;
   chart B: unit in 293 s). Ready for the mod-p column. Missing for exact: certificates over Q.
5. **R5** (the same two statements on six more (c0, p0)-planes at g0 = 6: hh = 0, -3/8, -3/16 on the structural loci,
   and hh = 2, 15/2, -3/2 at the pivot ratios 1/3, 5/4, -1/4). **CLAIM at one prime** (logs read, not rerun). On
   16 hh + g0 = 0, s1 is shown by the chart s1 != 0, which is a valid form of (b1). Each plane is one point (hh, 6)
   of its locus, not the locus.
6. **R1', R6, R7.** **CLAIM at one prime.**
   - R1': (ii-b) on M35's p0-line in the original coordinates, off 16hh + g0, hh, 32hh + g0. Also on the hc lines.
   - R6: chart B on the lines hh = t g0, at (c0, p0) = (1/6, 1/2) only.
   - R7: (ii-b) on the (hh, g0)-plane at (c0, p0) = (1/6, 1/2), off hh g0 (16hh + g0) Q2 Q4. Q2 and Q4 are pivot
     curves of one elimination order and have not been tested.
7. **R3, R8 (censuses).** **CLAIM, F_q-points only.** For the hh-line they are superseded by PB (item 8). The stage-9
   result (non-unit at 100 of 101 points) is a useful negative: with pressure, chart B fails at stage 9 almost
   everywhere on the line, not at isolated values.
8. **PB** (cluster 29630885, after the lane stopped).
   - **hh-line** (g0, c0, p0) = (6, 1/6, 1/2): chart B `[1]` in 179 s / 11.6 GB. The input inverts hh and five pivot
     factors: hh = 15/2, 2, -3/2 and the two roots of 272 t^2 - 152 t + 9 = 0 with t = hh/6.
   - Those points are closed: hh = 0, 2, 15/2, -3/2 by R5's planes, the two irrational roots by my slices.
   - **So chart B holds on the whole hh-line at stage 10, mod 65521. CLAIM, one prime.**
   - **(hh, g0)-plane:** no answer after 10000 s, 71 GB, F4 degree 16, matrices about 1e7 x 1.2e7. This is the
     scale of the four-parameter chart-B file of G4, whose cap is 7200 s.
9. **R4 (AXPi6).** (i) at stage 11 at s0 = -35/12 on the base slice (on 16 hh + g0 + 8 s0 = 0). **CLAIM, one prime**
   (JOBS row 11-19 04:46).
10. **G4 design** (`interp.py`, `cluster/README.md`). **Sound as a basis for mod-p claims, provided step 2's check
    passes.**
    - Lower set: 1365 = C(15, 4) nodes of the lower set |alpha| <= 11 on a tensor grid with distinct nodes per axis.
      They are unisolvent for total degree <= 11 over any field (flint's inverse would fail otherwise). The
      float64 product mod p is exact (1365 (p-1)^2 < 9e15).
    - Degree bound: the bound 11 is right (reruns: random line; 11 is also attained on the (hh, g0)-plane). The
      README's derivation "weights, M35 Sec. 4" does not hold as written (Errors, E4).
    - The check: two direct runs at random points off the grid. A wrong D or a corrupted node changes some condition
      by a nonzero polynomial of degree <= 11, which survives one random point with probability <= 11/65521. Shown
      to work in four parameters (reruns: exact identity at stage 8, and the injected fault was caught).
    - It is still the same engine (K57): the export adds no engine independence.

## Errors and overstatements

- E1. result.md:6, theorem.md R5, bulletin 08:20 say "seven (hh, g0) points covering every guard locus at g0 = 6".
  - In fact each plane is one point (hh, 6) on each structural guard line, plus three of the five non-structural
    pivot lines of chart B.
  - The p2 lines t = (19 +- 4 sqrt 13)/68 were not sampled by any plane. Their hh-line points are now covered (item 8).
  - Nothing is shown between the seven points.
- E2. theorem.md:51-54 (Observation P: "every pivot ... (hh, g0) alone ... c0, p0 never occur") and bulletin 08:20
  ("pivots depend on (h^,g0) only").
  - Correct: true for the elimination orders used on the planes and lines. It fails for the `prefer` order of R7
    (pivots not homogeneous in (hh, g0)), and the table's mr_0 coefficient contains 4 hh c0. Not tested at stage 10
    with all four parameters symbolic.
- E3. result.md:72 says "the (c0, p0)-directions are free (Observation P)". This is a statement about cost only. The
  plane results say nothing at other (hh, g0) (verdict 3). The four-parameter statements rest entirely on G4.
- E4. The README's degree argument does not hold as written. README:17 says "total degree ... <= 11 (weights, M35
  theorem.md Sec. 4)", and NOTES.md:44 says "E6[X^r] <= r + 8".
  - Observed maximum term weights grow by 2 per X-order: E6[X^r] up to 7 + 2r, E8[X^r] up to 11 + 2r. So "weight
    W_n + r" from M35 Sec. 4 is not the bound.
  - D = 11 is right by measurement (reruns, "Degree for G4") and is checked by step 2.
  - wcheck.py cannot read hc caches (no weight for hh, c0).
  - The assemble step will print "WARNING: degree reaches D, raise D" at stage 10. That is expected, because the
    degree is exactly 11; the check decides.
- E5. theorem.md:73 and result.md R2 say Singular on the reduced plane system used an "own text writer". The reduction
  there is pgen.Elim, which is shared code, so it was a second solver, not a second elimination. My Singular leg
  supplies the independent elimination.
- E6. NOTES.md:109 and bulletin 06:47 say the ratios 5/4, 1/3, -1/4 are "NOT exceptional". That is shown at
  (c0, p0) = (1/6, 1/2) only.
- E7. theorem.md:97 lists "Not decided: ... on the hh-line". This is superseded by PB plus the guard points (item 8).
- E8 (cluster wiring). G4G (29639443) is chained `afterany` on G4 step 2. If step 2's check fails, G4G still runs on
  an unchecked interpolated cache, because guards.sh does not check. G4G's answers count only if step 2's generator
  log shows "CHECK OK".

## STATUS changes

Row "(AX_p) pressure", column mod p / numerical, replace with:

    stage 11, isolated points: (i) on 5 slices at both primes (incl. h^ = 0 and 16 h^ + g0 = 0) and at s0 = -35/12 on 16 h^ + g0 + 8 s0 = 0 (65521, M47); (ii-a) nr2, ni2 on 3 slices at both primes (one on 16 h^ + g0 = 0; the slice h^ = 0 timed out at 6 h). Stage 10, coordinates h^ = h0 + (p0 + l0)/2, c0 = p0 + l0 (M47, refereed): (ii-b) and the second target of (ii-a) (chart B: nr2 = 0 => ni2 = 0) on the whole (c0, p0)-plane at (h^, g0) = (13/12, 6) (both primes; referee: export regenerated and equal to M35's engine at random points, own Singular elimination agrees) and at h^ = 0, -3/8, -3/16, 2, 15/2, -3/2 with g0 = 6 (65521; one point on each of h^ = 0, 16 h^ + g0 = 0, 32 h^ + g0 = 0); chart B on the whole h^-line (g0, c0, p0) = (6, 1/6, 1/2) (65521; cluster PB + six pivot points) and on the lines h^ = t g0 (t = 5/4, 1/3, -1/4, 1) at (c0, p0) = (1/6, 1/2); (ii-b) on the (h^, g0)-plane at (c0, p0) = (1/6, 1/2) off h^ g0 (16 h^ + g0) and two pivot curves (65521). Stage 9 is not enough ((ii-b): 16 p0 on a line; chart B: 100 of 101 F_101-points of an h^-line). Engine = Cartesian residuals through level 10 (referee M35)

Same row, column Missing, replace with:

    all four parameters at stage 10: M47 G4 (interpolated export; step 2 at 65521 29639442, at 32009 29639453; guard loci G4G 29639443); chart B on the (h^, g0)-plane: no answer at 71 GB / 10000 s, F4 degree 16 (PB); (i) on lines (I11s, I11c); first target of (ii-a) after vacuum AX11R; Q

Open questions, Q4, replace with:

    - Q4 pressure: reduced to (AX_p) (M35, refereed: Lemma F_p, Theorem A_p ACCEPTED); (AX_p) mod p at isolated points, and at stage 10 for (ii-b) and the second target of (ii-a) on whole (c0, p0)-planes at seven (h^, g0) and on lines (M47); no statement for all parameters yet (M47 G4 pending); W = 0 crossings and C(p_axis) = 0 not covered.

Conditional, when G4 answers. First read G4 step 2's generator stdout. Nothing below applies unless it shows
"CHECK OK".

- (ii-b) with b_s1, br_chart and bi_chart all `[1]` at both primes. Append to the mod-p column: "(ii-b) at stage 10
  for all (h0, g0, p0, l0) with g0 h^ (16 h^ + g0)(32 h^ + g0) != 0, two primes (M47 G4, interpolated export checked
  against two direct runs)". Use the guards as printed.
  - With G4G `[1]` for all three (ii-b) pieces on each locus at both primes, add: "and on h^ = 0, 16 h^ + g0 = 0,
    32 h^ + g0 = 0 off the guards G4G prints". G4G at 32009 still has to be submitted.
  - If G4G prints no guard beyond g0 and units: "(ii-b) at stage 10 for all parameters with g0 != 0 (mod p)". In
    that case Q4 gains "(ii-b) for all parameters, mod p".
- One prime only: the same, marked "(65521 only)".
- B_chart `[1]`: "chart B at stage 10 for all four parameters off h^ g0 and <printed guards>". Each non-structural
  printed guard goes to the Missing column as an open locus.
- B_chart with no answer (expected after PB): Missing gets "chart B with h^ symbolic: no formulation decided (F4
  degree reached)".

## KNOWLEDGE entries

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
- Evidence: CLAIM mod p (two primes at one plane; second solver with its own elimination). Source: M47 theorem.md
  Sec. 1, 3, NOTES.md; `rounds/R8/cluster_out/M47_PB/`; `swarm/M47/REVIEW.md`; added 2026-11-19 by the referee of M47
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
- Evidence: exact at stage 8; the stage-10 use is CLAIM until G4's check passes. Source: M47 `interp.py`,
  `cluster/README.md` G4; `swarm/M47/REVIEW.md`; added 2026-11-19 by the referee of M47

Update to K7:

    - Update (M47, 19 Nov): with pressure, chart B of (ii-a) at stage 9 is non-unit at 100 of 101 F_101-points of an h^-line: a generic failure (the profile tails add unknowns), not isolated values. Stage 10 holds at every point of F_101 and F_103 and on the whole line over the closure (PB plus its pivot points, 65521). For pressure, plan chart B at stage 10 directly; the K7 route of appending the stage-9 eliminant does not apply.

## Open ends

1. **G4 step 2** (65521: 29639442; 32009: 29639453).
   - First read the generator stdout: "CHECK OK", the guards printed for each file, and the pivot kinds (this is
     also the first test of Observation P at stage 10 with all four parameters symbolic).
   - Then read the four answers, with the meanings in cluster/README.md and the conditional STATUS text above.
   - Expect B_chart to give no answer within 7200 s (PB's plane was not decided in 10000 s). If so, record the F4
     degree.
2. **G4G** (29639443). It counts only with CHECK OK in 29639442. Submit it at 32009 after 29639453.
   - It uses `--allow prefer`, so it may print non-structural guards; each one is another locus.
   - Its s1 piece is the chart s1 != 0 (pull guards.sh of 08:20; the orchestrator says this is done).
3. **Second prime for the lines.** PB's hh-line at 32009 (input regenerated with `--p 32009`; on the cluster 179 s,
   12 GB at 65521) and AXPi6 at 32009 would make R4 and item 8 two-prime claims.
4. **I11s, I11c**: (i) on the s0-line (chart form) and on the c0-line at stage 11. Chart A of (ii-a) waits for vacuum
   AX11R.
5. **Chart B with h^ symbolic**, if G4's B_chart fails.
   - The lane's next steps (NOTES "Next steps" 3(a)-(c)).
   - A census over (h^, g0) in F_q^2 with (c0, p0) symbolic needs an export mod a small prime q (interp.py at q).
     G4's exports are mod 65521 and 32009 and are too large for this. It costs about 30 s per plane, so about 85 h
     at q = 101, and covers F_q-points only. NOTES "Next steps" 3(c) says "from G4's export", which does not work.

## Addendum 2026-11-21: cluster-result check of G4 and G4G

By the cluster-result checker (Claude Opus 5.5), 21 Nov, fresh context, no cluster access. Read: the logs
`rounds/R8/cluster_out/M47_G4/G4_65521.txt`, `G4_32009.txt`, `M47_G4G/G4G_65521.txt`, `G4G_32009.txt`; the M47/G4 and
G4G rows of `rounds/R8/JOBS.md`; `cluster/README.md`, `cluster/g4_points.sh`, `g4_solve.sh`, `derive.sh`, `guards.sh`;
`interp.py`; `pgen.py` (`Elim`, `main`); verdicts 2 and 10, E4, E8 and Open ends 1-2 above; facts 6610a882, c3077840,
f5c137b1. The four-parameter caches are on the cluster only; rebuilding one costs about 60 core-hours (1365 nodes),
beyond my limits, so no G4 or G4G input was regenerated. Local runs on cores 16-19 under `ulimit -v` 3 GB.

G1. **Export (6610a882).**
    - Code: `pcross2.py`, `interp.py` and pgen's generation are unchanged in git between step 1 (submitted 19 Nov
      04:20) and step 2 (08:23) except their header lines; the pgen options added in between (`--bvars`, `--onez`)
      act after generation.
    - Assembly, both primes: 1365 of 1365 nodes loaded, the Vandermonde system inverted, 28 rows; the cache was
      written at the key path (not `_interp.npz`), and the check, the four G4 inputs and all G4G inputs load that same
      path. Maximum parameter degree 11 = D, reached in the E6 r = 3 and E8 r = 1 rows, as this review measured on a
      random line ("Degree for G4"); the "raise D" warning is expected (E4).
    - Check (`interp.py check`): at two points drawn from [100, p - 100) (never a node: the nodes are small integers,
      g0's are -5 ... -38), each interpolated row is evaluated and compared with a direct pcross2 run as a polynomial
      in the unknowns. "0 of 28 conditions differ" at both points at both primes, "CHECK OK".
    - Grade: **the export is validated at CLAIM level at both primes: degree measured (this review) and checked off
      the grid at two points per prime (job logs), as K62 asks.** A wrong row passes only if it vanishes at both
      points (about (11/p)^2). Same engine as every other M47 run (K57). The tool stays open (checked at samples).
G2. **G4 answers (c3077840).**
    - Inputs: written inside the job by `g4_solve.sh` (gen_solve `-g`); the 12-digit sha printed by each pgen run is
      the prefix of the sha256 gen_solve printed for the file it solved (4 of 4 at each prime). msolve `-g 2` without
      `-l`: exact linear algebra. UNIT read from the head "[1]:" with rc 0.
    - Guards: hh and g0 are units (inverted, `derive.sh`); the only printed guard of the (ii-b) files is
      hh + 61426 g0 (65521) and hh + 14004 g0 (32009), both hh + g0/16, i.e. 16 hh + g0.
    - b_s1 (native target s1): UNIT at both primes (0.3 s, 0.7 s). bi_chart: UNIT at both; its input contains a
      non-zero constant (lint warning), i.e. pgen's elimination (Lemma E, verdict 2) already derives 1 = 0. br_chart
      and B_chart: NO ANSWER at 7200 s at both (F4 degree 16 and 20; 49 / 38 GB and 57 / 31 GB).
    - Grade: **CLAIM (two primes): s1 = 0 on every (ii-b) jet, and no (ii-b) jet with s1 = nr3 = 0, ni3 != 0, for
      all (h^, g0, c0, p0) with h^ g0 (16 h^ + g0) != 0; with G4G's h^ = 0 files (G3) this is c3077840 as stated.**
      (ii-b) for all four parameters still lacks chart nr3; chart B for all four parameters is open.
G3. **G4G answers (f5c137b1).**
    - Inputs: as in G2 (12 of 12 sha prefixes at 65521, 9 of 9 at 32009). Gating (E8): G4G ran on the cache G4's step 2
      wrote and checked at the same prime (same path), and both step-2 logs print "CHECK OK".
    - h^ = 0 (g0 a unit, no guard printed): s1 chart, chart nr3, chart ni3 UNIT at both primes (each input contains
      a non-zero constant, so the elimination decides); chart B UNIT at both (667 s / 13.2 GB and 629 s / 13.2 GB, a
      real F4 run).
    - 32 h^ + g0 = 0 (h^ a unit): s1 chart and chart ni3 UNIT at both (constants); chart nr3 UNIT at both (5.6 s, 5.2
      s) off three printed guards; chart B NO ANSWER (3000 s, 65521; not run at 32009).
    - The three guards ('prefer' pivots of one elimination order). They are printed monic mod p. Chinese remaindering
      of the two primes with rational reconstruction gives, at both primes, the same three curves over Q:
      58 h^2 - 4 h^ c0 + 3, 8760 h^2 + 84 h^ c0 - 7, 19670 h^2 - 33 h^ c0 + 9. The points (h^, c0) = (1, 61/4),
      (1, -8753/84), (1, 1789/3) lie on the printed curves mod both primes. Each curve is linear in c0, so it is
      the graph c0 = c(h^) over h^ != 0; nothing marks it as exceptional.
    - 16 h^ + g0 = 0: chart nr3 (three guards, over Q 26 h^2 - 4 h^ c0 + 3, 2472 h^2 + 44 h^ c0 - 3,
      13536 h^2 - 102 h^ c0 + 19) and chart ni3 UNIT at both; s1 and chart B NO ANSWER (65521). Nothing complete on
      this locus from G4G. But chart B needs no run there: by verdict 2 the stage-5 identity (16 h^ + g0) b1 = -g0 ni2
      forces ni2 = 0 on 16 h^ + g0 = 0. Checked here: with all four parameters symbolic (pgen, stage 6, nr2 = 0, 1 s),
      the row E4_re21 (r = 0) is -(1/8) ((16 h^ + g0) s1 + (16 h^ + 2 g0) ni2) mod 65521, which is that identity. So
      on this locus only s1 and the three guard curves of chart nr3 are open.
    - Local test of the three guard curves on 32 h^ + g0 = 0 (direct generation with pgen, no interpolation, on
      the p0-line at h^ = 1, g0 = -32 and c0 = 61/4, -8753/84, 1789/3, one point of each curve; pieces as in
      `guards.sh`): at all three, s1 chart, chart nr3 and chart ni3 are `[1]` at 65521 and 32009, with numeric pivots
      only and no guard (generation 260-358 s, 0.45 GB; the chart-nr3 inputs are lint-clean, 2-4 unknowns besides
      p0). So the guard curves are not exceptional at these points (CLAIM, one point of each curve), and the s1 and
      ni3 answers of G3 on this line agree there with a direct generation without interpolation.
    - Observation, not followed: the first guard on both lines is the restriction of one polynomial,
      3 - 2 h^ (g0 + 3 h^ + 2 c0) (g0 = -16 h^ gives 26 h^2 - 4 h^ c0 + 3, g0 = -32 h^ gives 58 h^2 - 4 h^ c0 + 3).
    - Grade: **CLAIM (two primes): (ii-b) and chart B on h^ = 0 for all (g0, c0, p0) with g0 != 0, and (ii-b) on
      32 h^ + g0 = 0 off h^ = 0 and the three guard curves of chart nr3.**
G4. **What it means for (AX_p).** At stage 10, mod 65521 and 32009: s1 is forced on (ii-b) jets for all parameters
    off g0 (16 h^ + g0); (ii-b) holds on h^ = 0 and on 32 h^ + g0 = 0 (off three curves); chart B holds on h^ = 0
    (and on 16 h^ + g0 = 0 by the stage-5 identity). Not decided for all parameters: chart nr3 of (ii-b) and chart B
    (no answer at 7200 s); on 16 h^ + g0 = 0: s1.

Graph changes (`swarm/sw facts check`: no error in these facts):
- 6610a882: evidence unrefereed -> CLAIM | CLAIM (G1), verdict_refs verdict 10 and this addendum; status open.
- c3077840: evidence unrefereed -> CLAIM | CLAIM (G2), primes 65521, 32009; note: h^ = 0 from G4G's files; depends_on
  adds f5c137b1.
- f5c137b1: evidence unrefereed -> CLAIM | CLAIM (G3), primes 65521, 32009; body: the three guard curves over Q, the
  local test, and what 16 h^ + g0 = 0 lacks.
Knowledge: `knowledge/attempts.md` ((AX_p), the M47 line); K62 Evidence (row in `knowledge/review_log.md`).

Open ends: chart nr3 of (ii-b) and chart B for all four parameters need another formulation (both no answer at
7200 s with F4 at degree 16-20); s1 on 16 h^ + g0 = 0 (no answer at 3000 s; the plane at g0 = 6 was decided by the
s1 chart in 14 s, so a longer run or a split in c0 may do); the three guard curves of chart nr3 on each line beyond
the sampled points (one p0-line each).
