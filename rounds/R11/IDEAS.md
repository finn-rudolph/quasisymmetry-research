Last updated 2026-11-27 16:22 by the referee of X56 (Claude Opus 5.5): I112

# Round 11: ideas and unexplained regularities

So that no idea is lost (`rules/ORCH.md`, "A round's life"). Every idea raised in or carried into the round gets an
entry: from panels, lanes (`result.md` open ends), referees' leads, the user, the orchestrator (a prior-art check
keeps its findings in its `PRIOR_ART.md`). The ledger lists observations that hold in the data but that nobody can
explain yet; they are candidate questions for exploration lanes. Rewrite an entry when its state changes; do not
append. A tried idea gets a brief verdict and a pointer to the lane's and the referee's files, not the details.
Numbers are kept when an entry is carried over; what moves to the next round at the close: `rules/ORCH.md`, "Keeping
the files clean".

Carried over from round 10 (`rounds/R10/IDEAS.md`, closed 24 Nov) with their numbers, strictly: an idea only with a
concrete first test, still promising after round 10, and bearing on the goals the user set (24 Nov): (AX)(i) with
its container (30948700, E_T), the (ii-a) first target (f55883cb), Theorem 1's scope (D_ell). Where a later idea
refines earlier ones only the latest is carried; the merged numbers keep their verdicts in round 10's file. I70 and
I71 are open ends of a round-10 referee that had no entry. New ideas start at I72, new ledger entries at U32.

## Ideas for (AX)(i)

### I56. E_T(R) in D_ell: a uniform bound away from the edges, asymptotics at the edges (source: R10 I56)

- Source: R10 I56 (M79's referee), with I45 (panel) and U15; the split by M81/ARCS's cluster-result checker (24 Nov).
- Idea: by the container (30948700), (i) in D_ell is a statement on the real curve E_T(R). Bound the five stage-10
  rows from below along certified arcs away from g s h = 0; treat the edges (g -> 0 first; s, h, v -> 0 and
  parameter infinity as in I45, U15) by the branches of E_T(R) there and the orders of the rows.
- Why still promising: on 1464 certified points and the arcs the rows are small only near g = 0 or s, h = 0, roughly
  like g^2/|h| (U28): the hard part may be an explicit edge analysis, not the whole curve.
- First test: re-track in arb the M81/ARCS half-arcs that end at g = 0 (`swarm/M81/review/ref81_newpts.py`); each
  row's order in g and the limits of the rescaled rows (a common zero is a candidate; none bounds the end). Hours.
- State: tried by M94 for the edge g -> 0: partly worked. The edge is explained: CORE10's rows carry a factor
  g h^a s^b (9c93afb9, CLAIM mod p), the stage-9 jet escapes along the shear chain (68342c39, exact; 0d44ccda), and
  in the jet normalisation F1..F4 stay finite and non-zero at the wall while F5 has a simple pole on one of the two
  kinds of ends (b5b9aa4b, numerical). Not done: the bound away from the edges, the edges s, h, v -> 0 and infinity,
  completeness of the arcs (Route B's wall). Carry over, narrowed: normalise the rows by g h^a s^b (or use M63's F_i)
  in any bound, and close the g -> 0 edge through I82, not by more arcs. `swarm/M81/REVIEW.md` verdicts 6-7, C3-C4;
  `swarm/M94/result.md`, `swarm/M94/REVIEW.md`; K91.

### I39. (AX)(i) on h0 = 0 by Theorem 2 alone: E_T at h = 0 (ET0) (source: R10 I39)

- Source: R10 I39 (M70 and its referee), with I23 (M64, round 9) and the rerun of I59 (M84's referee).
- Idea: at h = 0 E_T is 24 equations in 23 unknowns (M70's exact chart; the odd staircase halves there, R10 U20); if
  they are inconsistent, (i) holds on the guard plane h0 = 0 (344bb284, inside D_ell) by dd5bb762, without stage 10.
- Why still promising: M70/ET_H0 stopped at the 80000 s limit (F4 degree 10-11, 74-130 GB of 380), not at memory;
  msolve master is 4-6x faster on our systems and DMTCP passes the 48 h limit (K81, K82).
- First test: ET0 at 65521, 65519 and the control, msolve master under `swarm/M84/cluster/msolve_ckpt.sbatch`
  (cluster, a day or two); a `[1]` then needs 0.11.0 or a second engine. No answer again: I23's stage-7/8 functions.
- State: partly worked (M88, 25-26 Nov; `swarm/M88/result.md` Sec. 4, `swarm/M88/REVIEW.md` verdicts 6-9, 13). DRL
  stays hopeless (the generic line OOM at 190 GB), a weighted order decides lines in minutes, and an exact split by
  e3_3 cuts ET0 into four charts: e3_3 = 1/24 and 1/32 are `[1]` on the plane at both primes, main2B at 65521 (CLAIM,
  checked). Running at the end of the lane: the full weighted ET0 at both primes and main2A at 65521 (JOBS M88/ET0P,
  ET0P2). To be carried over until they are read; if the stage-11 route I95 is accepted first, ET0 still decides
  stage 10 on h0 = 0 (344bb284), which Theorem 1 does not need (finite stages suffice).

### I27. Full-jet closure at singular crossing fibres (source: R10 I27 = R9 I27)

- Idea: at singular crossing fibres (h0 = 0, the non-reduced fibres of M68's branch locus B, s0 = 0) the closure of
  the regular locus might give a necessary condition that the stages at the crossing do not see (X40, e6dbe69f).
- State: tried by M95's prior-art check (26 Nov; no lane, the user's decision): did not work as a source of
  conditions. At stage 9 closure adds none wherever the crossing locus has its expected dimension (36dd3176, proved;
  total rank 37 at folds of B, at (ii-a) jets on s0 = 0 and at jets over M70's curve C0 on h0 = 0, CLAIM mod p). It
  fails only on the symmetric family L on s0 = 0, which is irrelevant to (AX). At stage >= 10 the argument is silent,
  and the question is vacuous for (i) while every computed stage excludes every non-symmetric jet. Not to be carried
  over. Reopen if: a non-symmetric crossing jet that every computed stage admits (a point of Z), or a stage-10
  generator count that makes the crossing locus expected-dimensional. `swarm/M95/PRIOR_ART.md`,
  `swarm/M95/REVIEW.md`.

### I67. Lift (i)'s mod-p UNITs by one principle behind Lemmas E and R (source: R10 I67)

- Source: M85 (`result.md` Sec. 8), entered by M85's referee; M83's referee: cec55bc5 is reusable for (i)'s Route C.
- Idea: p-torsion-freeness from a mod-p statement (unramified, reduced, or I66's lengths) plus "every mod-p component
  is a limit of characteristic-0 points" lifts a mod-p UNIT where bases over Q are too large (2e47fe33, cec55bc5).
- Why still promising: (i) has mod-p UNITs (lines 1de2d8ff, 7773d0ac; the plane h0 = 3 at stage 11, 97c10cc1; since
  26 Nov all of h0 g0 s0 != 0 at stage 11, 0ff527cf, M88) and no route to exactness (`rounds/R10/STRATEGY_i.md`
  Sec. 4); Route C (Z finite) and Route D's UNIT both need exactly this step. M88's suggested first evidence: a census
  of primes on random lines of the three-parameter core (p-torsion shows as a prime where a line is not `[1]`).
- First test (proposed at this close): M83's gate on one (i) line with a UNIT: the boundary at infinity of the line's
  chart mod p and how many Corollary-T units cover it (hours, local). Worth it only if Route C is taken up
  (dropped 25 Nov; it needs no lifting for a mod-p CLAIM: `swarm/M87/REVIEW.md` verdicts 1, 4).
- State: open. The lifting step is now a proved lemma in general form (0ccb5a02: Theorem L, or its transfer form at
  the associated primes of the special fibre; M86). `swarm/M85/REVIEW.md` (Ideas), `swarm/M83/REVIEW.md` Open ends 3,
  `swarm/M86/theorem.md` Sec. 2 item 5, K84.

### I75. Scale the weight vector against the parameters before an (AX)(i) plane (source: M61 `result.md` Sec. 5)

- Source: M61 (`result.md` Sec. 1 item 8, Sec. 5 N1) and its referee (`swarm/M61/REVIEW.md` verdict 9); for M88.
- Idea: K70's weight search (least maximal weighted degree, parameters weight 1) returns the smallest vector, x1. On
  (ii-a)'s chart AN, doubling every unknown weight against the parameter (x2) halved a generic line's time and memory
  (616 s / 4.2 GB -> 285 s / 1.9 GB; x3 318 s, x4 507 s; one line, 65521); the plane that closed on the cluster ran
  with x2. K70's (AX)(i) planes were tried at x1 only.
- First test: CORE10 (or M60's vector on its core) on one generic line at x1, x2, x3, 65521, 4 threads, 3 GB
  (minutes each); then the plane in M88 with the faster vector.
- State: tried by M104 (P1, (i)'s plane h0 = 3 at stage 11, one node per prime, both primes): did not work alone.
  x2 at guard weight 1 took 4x the CPU of x1 on the plane, though the line had them tied; with the guard weighted
  (g = 4) x1 and x2 tie and both beat x1 g1 by 1.8-2.0x in CPU. Superseded by K70's calibration of scale and guard
  weight together and by I93. Not to be carried over. `swarm/M104/result.md` Sec. 0, `swarm/M104/REVIEW.md`
  verdicts 1, 7. M88's own tests agree: x2 and x3 were slower than x1 on (i)'s lines (the prior-art line; the
  three-parameter line, W3 1.8 s against x2 3.6 s), and every (i) plane and the volume closed at x1
  (`swarm/M88/REVIEW.md` verdicts 1, 3-5).

### I76. Route C's edges on the family over h0 = 3: infinity (Fable's field), then g0 -> 0 (source: M87 PRIOR_ART)

- Source: M87's prior-art check (`swarm/M87/PRIOR_ART.md`, Recommendation; the unlaunched brief `swarm/M87/MISSION.md`)
  and its short referee (`swarm/M87/REVIEW.md`, verdicts 2-4).
- Idea: (B3) Is Fable's exact field at h = k = 0 (`rounds/R10/panel/answer_fable.md` Sec. 5, unrefereed) a limit of
  stage-11 jets with k != 0 at h/k = 3? Answer it in raw coordinates, on the family through the plane h0 = 3, not on
  the plane alone (K86). (B2) Then the edge g0 -> 0, which matters for real fields (U28, I56).
- Why: B3 is the one edge that every plane h0 = c shares. A converging family would be the first concrete region of
  near-failures of (i) at large (g0, s0). Closing B3 at first order would price Route C, which was dropped on 25 Nov
  for cost and payoff and is not reopened by this idea.
- First test (hours, local, every run through `swarm/sw run`):
  - (a) Check Fable's field in qexp's coordinates up to stage 11, exactly.
  - (b) Take the raw conditions (`swarm/M60/exp60.py`) in M60's chart s0 = 1 (`swarm/M60/chart60.py`, adapted to the
    raw conditions) at k0 = h0' = 0. Find their solution set over a few values of g0' mod two primes, and say whether
    it is Fable's family or more.
  - (c) At one such limit point, on h0' = (3 + e) k0, find the order k with k0^k in I + k0^(k+1) at e = 0, and
    whether e is a nonzerodivisor on I + k0^k (K84's (T1) and (T2) in equal characteristic).
- State: open. For B2 (g0 -> 0) the jet-side leading orders are known: 0d44ccda (pole <= 2 along the shear chain) and
  b5b9aa4b (two kinds of ends); a chart for it is I83.

### I82. Z_0: F1..F4 on (AX0)'s stage-9 jets close the edge g -> 0 of (i) (source: `swarm/M94/result.md` Sec. 4, 8)

- Source: M94 (I-a) and its referee (`swarm/M94/REVIEW.md` verdict 11).
- Idea: a near-failure of (i) that concentrates at the wall g0 -> 0 with bounded low jet ends at an (AX0) stage-9 jet
  with F1 = ... = F4 = 0; so Z_0, "F1..F4 have no common zero on (AX0)'s stage-9 jets", closes this edge (09dced9c
  carried to g0 = 0).
- State: tried by M97: **worked mod p** (`swarm/M97/result.md`, `swarm/M97/REVIEW.md` verdicts 1, 4, 8). Z_0 holds mod
  65521 and 65519 on h s kappa_6 != 0 (98b7cf3a, CLAIM; weighted x2 planes, K70), h = 0 has no jet (c4630cbc), and the
  reduction is an implication on bounded levels 3-5 with h* s* kappa_6* P5* != 0, without (N) since 27 Nov
  (bb37a100, ACCEPTED; restates 319e2825). By-product: (AX0)(i) at stage 10 mod p in M40's model (ea4faafd).
- Carried over: yes, narrowed to what is left of the edge g -> 0 (Z_0 touches none of it):
  - (a) kappa_6 -> 0 ends (rank A_0 <= 12; real ones likely, 45067-/42487-: `swarm/M97/runs/kap6_ends.txt`). First
    test: promote kappa_6 (or eliminate e3_0 by kappa_6 = 0) and redo z0lib's reduction, weighted from the start
    (about a day with 128 GB cluster runs). (AX0_2) is proved at stage 10 (946b76e8), so the missing piece may be only
    the escape analysis at rank 12 (heuristic).
  - (b) {P5 = 0} on the class-2 limit surface S0 (rho = 3600 P5 / kappa_6, 13108f34): needs I83's chart.
  - (c) unbounded levels 3-5: the 28 stretches, and class 3 (36387-: e5_1 ~ 1/g with kappa_6 -> 37.6, so neither
    bounded nor a kappa_6 -> 0 end).
  - (d) the corners: h* = 0 (no class-1 end by c4630cbc; the escape branch is not excluded, F5's residue vanishes
    there) and s* -> 0 (I84); Z_0 over Q (a route: I92). Proposition P's (N) is no longer open where h* s* kappa_6*
    != 0: X52's Schur chart reduces it to r(0) != 0, and X45's exact Schur residual (the constant 60) gives that
    identically (`swarm/X52/REVIEW.md` verdict 4); restated in ec538089 and bb37a100 (`swarm/X51/REVIEW.md` verdict 10).

### I83. Chain coordinates as the chart at the g0-edge (source: `swarm/M94/result.md` Sec. 8 item 3)

- Source: M94 (I-c); the referee's exact chain (68342c39: k0, k1, kappa_6 = 30 g'(x0)).
- Idea: re-eliminate M70's even core keeping E5 = g e5_1, E6 = g e6_2, E7 = g^2 e7_1 as coordinates; the cover should
  then be regular at g0 = 0, with fibre the two boundary pieces (class-1 ends x c', class-2 points). It is the chart at
  the g0-edge that M93's boundary list (lifting UNITs, I67) and I76's B2 need, and the setting for an ideal-level
  version of 0d44ccda.
- First test: the re-elimination at one rational (h, s) mod 65521 with g symbolic; check the fibre at g = 0 against
  b5b9aa4b's ends (hours, local).
- State: tried by X45: did not work as posed. The bounded stratum needs no chart (unit pivots, 00066630); the cover
  has degree 536 in I83's chart at (3, 7), but its special fibre stopped at 58 GB (FIBRE), and the chart misses the
  branches with a single e5_1 pole (there g e6_2 and g^2 e7_1 have the pole of e5_1; g^2 e6_2, g^3 e7_1 would keep
  them). `swarm/X45/strata.md` R3, `swarm/X45/REVIEW.md` verdict 9.

### I84. The chain method at the edge s -> 0 (and h -> 0) (source: `swarm/M94/result.md` Sec. 5 item 6, I-d)

- Source: M94 (side question 6, I-d); the prior-art check (`swarm/M94/PRIOR_ART.md` (a): rows bimodal, order 0 or 1,
  at s -> 0).
- Idea: each 2-jet parameter is the symbol of one kernel direction (g: the shear s(x^n); s: the harmonic direction
  g(Im zeta^n), coefficient 2688 s at stage 10; h: kk, pivot 1680 h). At s -> 0 the same analysis (which coordinates
  carry s in their pivot, the rank drop, Lemma L) should give the orders of the rows (CORE10's factor s^3..s^5 against
  poles of the F_i) and identify M92's bounded E_A ends as the analogue of class 1. h0 = 0 was M95's question (I27,
  answered at stage 9); only the edge of E_T(R) there is meant.
- First test: in a chart that holds e7_0 (K45, M92: M56's model is singular on s = 0), read the s-pivots of M70's
  back-substitution and the rank of A at s = 0 (minutes); then two of M92's E_A ends (hours).
- State: tried by M101's prior-art check (26 Nov; no lane, the user's decision). Answered in substance: there is no
  rank drop at s = 0 in the e7_0 chart, so nothing like Lemma L; EC9's s-pivots belong to the chart that holds e7_4,
  and E_A ends are regular limits (outline). The one unexplained piece, the Gamma ends, is U39. `swarm/M101/PRIOR_ART.md`
  item 4, `swarm/M101/REVIEW.md` verdict 10. Not to be carried over.

### I85. M96's identity on g = 0: F1..F4 = 0 there needs q = -4hs or (1, -1) in Pi (source: `swarm/M96/result.md` Sec. 7 N1)

- Source: M96 (N1) and its referee (`swarm/M96/REVIEW.md` verdict 13 and "For the orchestrator").
- Idea: the proof of the Cramer identity (6cde18ab) uses g != 0 only through (LK) and the free family. If it extends
  to g = 0, where v = (q + 4hs)(1, -1), then at an invariant stage-9 jet over (h, 0, s) with h s != 0, F1 = .. = F4 = 0
  forces q + 4hs = 0 or (1, -1) in Pi(y); so I82's Z_0 would lie in {q + 4hs = 0} cup {(1, -1) in Pi}. Without the
  identity, closedness of "v in Pi" alone gives: a bounded end of E_T at g -> 0 with rank C = 26 in a model valid there
  has q + 4hs = 0 or (1, -1) in Pi (U37).
- First test: (a) q + 4hs and Pi at the jets where M97 evaluates F1..F4 (I82), and whether (1, -1) is in Pi at M94's
  two certified (AX0) jets (minutes each); (b) the proof at g = 0: (LK) there (A loses SB's column, so [x^5 z] joins
  the left kernel: harmless, kappa_500 = 0) and Lemma 2 for the free family in a model without g-pivots (I83's chart).
- State: tried by M103's prior-art check (26 Nov; no lane, the user's decision): **answered, yes**. The identity
  holds on g = 0 with h s != 0 as w S (1, -1)^T = L F, w = q + 4hs, by M96's proof; the g = 0 inputs (the 6-member
  family with k0, the left kernel of A on the z^>=2 rows) are exact over Q in two definition engines. So Z_0 lies in
  V cup P (53994033, proved). Both premises of the first test (b) were wrong and harmless: k0 takes [x^5 z] where
  kappa_6 != 0, and no chain chart is needed. `swarm/M103/PRIOR_ART.md`, `swarm/M103/REVIEW.md` verdicts 1-7. Not to
  be carried over.

### I86. Certificate denominators and the norm of det S (source: `swarm/M96/result.md` Sec. 7 N3)

- Source: M96 (N3; Sec. 9 items 4-5).
- Idea: off H the identity is a certificate: g s det S lies in the stage-9 ideal plus (F1..F4), with cofactors
  adj(S) L (6cde18ab). The F4 certificates of X38 and M69 have denominators of degree about 1600 in h; if these contain
  the norm of det S over the cover (the equation of H's image), the denominators have a known factor, which could
  help a lift (M93, I67).
- First test: on one line mod p, compare the roots of a certificate's denominator with the points where the cover
  meets H (`swarm/M96/e2_cramer.py` finds them; an hour).
- State: answered no by M102's prior-art check (26 Nov; no lane, the user's decision). X38's three sections share only
  linear forms and an order artefact, so the norm divides at most one of them; fresh sections at p = 11, 13, 43, 53 are
  regular at H points at the controls' rate (CLAIM; K65). `swarm/M102/PRIOR_ART.md`, `swarm/M102/REVIEW.md` verdicts
  1-2. Not to be carried over.

### I88. The pitchfork's next order: a stage-12 condition on E_T (source: `swarm/M96/result.md` Sec. 4, 7 N2)

- Idea: along the axis of a hypothetical solution the odd part of the jet moves like l and the even part like l^2; the
  pitchfork's branch equation a(e) + c t^2 = 0 enters the odd rows at order l^3: a'(e_0)[e_2] + c tau^2 = 0 at stage 12,
  on E_T jets that extend to stage 11.
- State: set aside (M96, hand derivation, heuristic; `swarm/M96/REVIEW.md` verdict 10): it acts at stage 12, not on
  the stage-10 functions, so it is no third layer on E_T and of no use for (i). Not to be carried over.

### I92. Z_0 in characteristic 0 through V and P (source: `swarm/M103/PRIOR_ART.md` Sec. 6, `MISSION.md`)

- Source: M103's prior-art check and its short referee (`swarm/M103/REVIEW.md` verdicts 3, 6-7, 10).
- Idea: by 53994033, Z_0 lies in V cup P, V = {e3_3 = 0} on the (AX0) curve (finite: CLAIM), P = {(1, -1) in Pi}
  (expected empty). So Z_0 over Q is two zero-dimensional questions. One is that F1, F2 have no zero on V, checked on
  a rational description of V. The other is that P misses Z_0. That would give Z_0 over Q (98b7cf3a), which
  319e2825 assumes for the edge g -> 0 of (AX)(i), and with M97's implication (AX0)(i) at stage 10 in M40's model.
- First test: deg V. Run core + e3_3 = 0 + guards at 65521 in M97's weighted x2 form (Z0W driver), solve mode or -e
  for an eliminant in h (a cluster hour). Then P, which needs an odd core of M40's model at g = 0 (none exists).
- Risk: K23. V with thousands of points and large coefficients would make the step over Q as heavy as the plane,
  and P has no model yet. Kind if launched: a target lane on Opus.
- State: open (recorded 26 Nov; not recommended now, the user's choice).

### I93. The runs K18 and K63 call the wall, again with the guard variables weighted (source: `swarm/M104/result.md` Sec. 5, 6 item 3)

- Source: M104 and its referee (`swarm/M104/REVIEW.md` verdicts 3, 5, 6; K70).
- Idea: weighting the Rabinowitsch variables moved (ii-a)'s chart-AN plane from 7 h 22 / 184 GB to 21 min / 12 GB
  (x2 g4; probably 10-13x in time on one CPU model, 15x in memory). No run with more symbolic parameters, and none of
  the forms K18 and K63 record as undecided, has been tried with g > 1: (AX)(i) planes at stage 10, M48's
  three-parameter C10SYM chart AN (no answer at 84000 s), and (ii-a)'s Route D (three parameters, priced at 200 days
  / 600 GB from DRL factors in R10). E_T's forms have no covering vector, so only g and a uniform scale are open
  there.
- First test: a W11ALL twin at W3 g4 (65521, 32 cores; W11ALL took 14 h 08 / 161 GiB at W3 g1, its core line was 2x
  faster at g4). It is calibration only: W11ALL is `[1]` at both primes. It shows whether g carries to three
  parameters. Then each wall run is checked on a line with `python -m qslib.calibrate` (any number of parameters;
  minutes) and sent at g = 4 unless the line says g = 1 (K70; the median rule is refuted). M88 declined the twin for
  its lane (decides nothing new; `swarm/M88/result.md` Sec. 5); its price is now known (W11ALL: 14-28 h, Slurm 380 GiB
  under DMTCP; `swarm/M88/REVIEW.md` verdict 11).
- State: partly tried (26 Nov): M105 made the line check work for three parameters; the lines of M93's
  three-parameter units nr2 k 3 and ni3 k 8 run 2.2-2.3x faster at g = 4, and nr2 k 3's plane at zg^4 took 1.6x less
  CPU and half the memory of the plain one (30658145; the first g > 1 run with three parameters; ni3's pair is
  running). The W11ALL twin and the wall runs themselves are untried. `swarm/M105/result.md` Sec. 4, `REVIEW.md`
  verdict 6. Bears on (AX)(i) and on the (ii-a) first target over all of (h0, g0, s0).

### I94. ET0's plane with the guard squared: the one exception tested on a plane (source: `swarm/M104/result.md` Sec. 5)

- Source: M104 (ETL, ET0's s = 2 line) and its referee (`swarm/M104/REVIEW.md` verdicts 6, 10).
- Idea: on both of ET0's lines g = 1 was best (g = 2, 4, 8 1.1-1.7x slower), the only system of five where the guard
  weight lost. But lines missed the plane's size by more than 6x on (ii-a) and its best g. M88's ET0 plane runs (WP,
  g = 1, since 25 Nov, checkpointed) decide (i) on h0 = 0 through I39. A z -> z^2 twin of the plane tests whether
  the exception holds on a plane, and may finish first.
- First test: the twin at 65521 (`prof104.py --rekummer --w z=2` on M88's plane input), the same flags and threads
  as the running plane (cluster). M88 declined it for its lane (its ETL lines preferred the plain weighting;
  `swarm/M88/result.md` Sec. 5).
- State: open (new 26 Nov; the orchestrator's call: it competes with the running ET0 planes for memory). M105 found a
  second line-negative family, M93's g0 edge (g = 1 1.2x faster on its line, g = 4's matrix 7.6x smaller); its plane
  pair is undecided (both forms out of memory; R11 I100), so no plane has yet tested a negative line sign.

### I95. (i) on the guard plane h0 = 0 at stage 11 by M60's pipeline, not by ET0 (source: `swarm/M88/REVIEW.md` Open ends 2)

- Source: the referee of M88 (26 Nov), from the question what remains of (i) mod p after T3 (only h0 = 0).
- Idea: Theorem 1 needs (i) at some finite stage (f785685f), so h0 = 0 may be decided at stage 11 like the rest.
  M88's three-parameter core cannot do it (its pivots carry h0), but `core60.py` on the export `exp60.py 11 0 sym sym`
  with (h0, g0, s0) = (0, t, u) has 12 monomial pivots in (g0, s0) (guards g0 s0) and leaves 70 rows in 14 unknowns
  (s1v, s2v, nr2-nr7, ni2-ni7).
- First test (done by the referee, local, workstation master, 4 threads, level weights s1v 3, s2v 5, nr_k 2k - 2,
  ni_k 2k - 1): the line (0, 2t - 7, 2 + 11t) `[1]` in 6 s / 0.09 GB (DRL killed at 3 GB); **the whole plane h0 = 0,
  g0 s0 != 0, `[1]` mod 65521 (149 s, 1.8 GB) and mod 65519 (170 s, 1.8 GB)**, 38714 pairs at both primes, F4 degree
  21; raw conditions at sample points of h0 = 0 `[1]` by msolve and Singular. Stage <= 10 alone on the plane gave no
  answer in 900 s / 3.5 GB, and the positive control (stage <= 9 on a line, where C0 has points) did not finish in
  3 GB: unfinished, not results. Not checked by anyone but the referee who ran it.
- State: worked (26 Nov, the I95 checker, a fresh agent: `swarm/M88/review/I95_CHECK.md`). Regenerated from the raw
  export with its own scripts: every hash equal (raw f33e0798, inputs f508553a / 03f24313), `[1]` at both primes with
  the same F4 counts; region and derivation over Z_(p) checked; Singular agrees at sample points; the stage <= 8 core
  keeps the jets that exist over every point. New fact d8c90967 under f785685f: with 0ff527cf, (i) at stage 11 mod p
  on all of g0 s0 != 0 (CLAIM). The stage-9 control and Singular on a line did not fit locally: cluster requests
  M88/I95CTL, I95SING (`swarm/M88/review/i95_requests.md`; their state in JOBS.md). Not to be carried over.

### I96. Route D for (AX0)(i): its three parameters in one weighted run (source: `swarm/M88/result.md` Sec. 8)

- Source: M88 (Sec. 8, first idea).
- Idea: (AX0)(i) (ea4faafd; (h, s, g_1), stage 10) is the other three-parameter finite statement; the pipeline that
  decided (i) (monomial-pivot core, covering weighted order, master, PASSIVE, DMTCP) may decide it mod p in one run.
- First test: build the core with symbolic (h, s, g_1) and check that its pivots are monomials (K59's promoted
  coordinate may be needed); then one line and one plane on the workstation or the cluster, to price the volume by
  M88's factors (line -> plane 60-90x, plane -> volume 400-1000x). Hours.
- State: tried by M106's prior-art check (26 Nov; no lane, the user's decision): **worked mod p**
  (`swarm/M106/PRIOR_ART.md` Sec. 0, 4-5; `swarm/M106/REVIEW.md` verdicts 1-7). The first test ran the volume itself:
  M48's model-J chart AN with (h, s, g_1) symbolic, covering weights (3, 2, 4) and guard weight 16, is `[1]` at 65521
  and 65519 in 3.5 min and 4.1 GB each on the workstation, and chart B in 13 s. With M48's h = 0 core, (AX0)(i) holds
  mod both primes on its whole domain (CLAIM; ec049f39, ea4faafd), rerun by the referee on the committed qslib. No
  pipeline, DMTCP or cluster job was needed; M88's factors overestimated the volume 20-50x. What remains for Theorem
  A0 is (AX0)(i) over Q (I101). Not to be carried over.

### I97. (AX)(i) in characteristic 0 through the container curve E_T (source: the orchestrator, 26 Nov; `swarm/X42/PRIOR_ART.md`)

- Idea: compute E_T's ideal mod p (lines, planes or the whole family) under M104's calibrated weights, cut it by two
  of the three residual functions of (i) on E_T (2755f7f2 Corollary 4) to a finite set, show the third non-zero
  there, and lift that finite statement to Q.
- State: tried by X42's prior-art check (no lane): **did not work** (`swarm/X42/PRIOR_ART.md` Sec. 0,
  `swarm/X42/REVIEW.md` verdicts 1-5). Step 1 is walled by degree: a plane section has > 10^4 points, and a weighting
  never shrinks a zero-dimensional ideal; E_T's s-line stayed unfinished under seven weightings at 2.6-4.5 GB. Step 2
  is mis-posed: on the curve E_T two functions have no common zero in general, and that emptiness is 09dced9c, which
  needs no E_T. Step 4: E_T's ends are of plane-section size (>= 10219 at h = ∞ with multiplicity), and as families
  they are M93's edges. E_T's conditions lie in the radical of (i)'s ideal on h g s != 0, so (i) never needs E_T as
  input. Remainder, low prior: one M93 boundary unit with E_T's conditions added (sound in characteristic 0; needs
  E_T exactly in M60's coordinates, whose dictionary is a CLAIM), only if M93's pricing lane runs. Not to be carried
  over.

### I98. The p-adic reading of 319e2825 at M93's g0-edge (source: `swarm/X42/PRIOR_ART.md` Sec. 7 idea 1)

- Source: X42's prior-art check and its short referee (`swarm/X42/REVIEW.md` verdict 6 (a)).
- Idea: read 319e2825's shear-chain argument with p-adic valuations. Let a characteristic-0 counterexample of (i)
  reduce at p onto g = 0, with p-integral levels 3-5 and h s kappa_6 P5 a p-unit. Either v_p(t g) < 0, so F5 has
  negative valuation (contradiction), or the jet reduces to an (AX0) stage-9 jet mod p with F1..F4 = 0, which Z_0
  mod p excludes (98b7cf3a, `[1]` at two primes). So on that stratum the g0-edge's (T1) is Z_0 mod p, already in
  hand. The (T2) content is the regularity of I83's chain chart over Z_(p), a p-adic Proposition P (0d44ccda).
- Needs: 13108f34's identities over Z_(p) (CLAIM mod p); M60's stage-11 core matched to M40's model over Z_(p).
  It inherits 319e2825's open strata (kappa_6 -> 0, P5 = 0, unbounded levels 3-5, the corners, (N)).
- First test: I83's (M70's even core re-eliminated in chain coordinates at one (h, s) mod 65521 with g symbolic;
  hours, local).
- State: tried by X45: partly worked. Proved without (N) and without a chart at one place above 65521
  (00066630, ACCEPTED as an implication); with Z_0 and the residue units 1adf35ab (CLAIM at 65521: WALLPK, KU, KP, the
  ordinary h-corner) a counterexample with bounded M40 low jet and h s units has kappa_6 = W2 = 0 in the residue.
  X48 closed kappa_6 = W2 = 0 (I105) and the single e5_1 pole (I104) at 65521 (00f9e6e1); X51 closed kappa_6 in m
  with the pole and, by an exact map between the cores (734d261f), M93's whole finite g0-edge (420abca6, CLAIM at
  65521 through its tests). Open: core poles, the h-corner's rank-13 locus and poles, s in m, parameter infinity
  (I108). (N) is no longer a stratum: 319e2825 is restated without it (bb37a100). `swarm/X45/result.md`,
  `swarm/X45/REVIEW.md`, `swarm/X51/REVIEW.md`.

### I100. M93's g0-edge unit with the guard at zg^4 above 128G (source: `swarm/M105/result.md` Sec. 10, I-M105b)

- Source: M105 and its referee (`swarm/M105/REVIEW.md`).
- Idea: the g0-edge unit (unitedge_g0_k3, the only gate unit without an answer) ran out of memory plain at 128G and at
  380G (2 h 53, 398 GB) and at zg^4 at 128G (52 min, 134 GB). Its line prefers g = 1 by 1.2x in CPU, but g = 4's
  largest line matrix is 7.6x smaller in area, and memory is what stops the plane. The zg^4 form (d455f3f3, written
  on the cluster) has never run above 128G.
- First test: the zg^4 form at 380G with the checkpointing driver, exact -g 2 as 30636367 (hours; per-user memory).
  Its answer, or its peak against 398 GB, is also the first plane test of a line-negative sign (I94).
- State: open (26 Nov; the orchestrator's call). Its purpose is met another way: X51 excluded the finite g0-edge
  pointwise at 65521 (420abca6, given Z_0, 1adf35ab, d5eeb896, c4cdbab1; `swarm/X51/REVIEW.md` verdict 7), so this
  unit is now only a second route (and a calibration of the zg^4 form at 380G), not needed for the lift.

### I101. (AX0)(i) over Q: the smallest three-parameter unit as the first test of a lift (source: `swarm/M106/PRIOR_ART.md` Sec. 9)

- Source: M106's prior-art check and its referee (`swarm/M106/REVIEW.md`, Open ends).
- Idea: (AX0)(i) at stage 10 (ea4faafd) is a CLAIM mod 65521 and 65519 on its whole domain in model J, and it is
  Theorem A0's only gap ((AX0)(ii) is exact, ec5ecdc5). Its unit is the smallest three-parameter one in the project
  (3 unknowns; minutes per prime weighted). Use it as the first test-bed of I67's lift (K84; the thick-boundary
  Nakayama step 2e47fe33; Lemma R with lengths 0ccb5a02) before M93's larger (AX)(i) units.
- First test: the weighted volume at about 20 primes in (2^15, 2^16) (about 1.5 h on the workstation; evidence of no
  p-torsion only, heuristic); then the boundary at infinity of the weighted chart mod p (which edges a lift must
  treat, as M93 lists them for (i)). Over Q K67 has no three-parameter method, and K23 warns against whole-system
  lifts.
- State: tried by X47 (27 Nov): partly. Piece B (h = 0) is proved over Q (23824c47); piece A is proved over Q off a
  curve D(h, s) = 0 (6957894c); the lift at 65521 closes jet infinity over the torus, the bounded s- and h-edges and
  the rank-two g_1-edge sheet (d4dedf66). Open: piece A over D(h, s) = 0 (I106), the lift's remaining strata (I107).
  `swarm/X47/result.md`, `swarm/X47/REVIEW.md`.

### I106. Shrink (AX0)(i)'s curve D(h, s) = 0 by more Cramer circuits (source: `swarm/X47/result.md` Next steps 4; `swarm/X47/REVIEW.md` verdict 2)

- Idea: X47's Cramer circuit (a 1769-square minor of the multiplication matrix for the target g_1^2, 77 exact left
  relations in Q[h, s]) puts every piece-A jet over Q on D(h, s) = 0. A second circuit with another target (g_1^3,
  g_1 Q), cofactor support or column order gives D'. If D and D' share no curve, piece A reduces to finitely many
  (h, s) points, which K67's resultant test (mod p on lines, exact local bounds at shared points) and point or line
  certificates can close: Theorem A0 over Q without finishing the lift.
- First test: on the line h = 3, the minimal common denominators of the two circuits' solutions (K65's series and
  Pade at one 31-bit prime, as BPLANE's probe did; the determinant itself has degree up to 22997 and is not needed),
  then their gcd mod that prime (minutes). A small gcd on several lines h = c means no common curve component outside
  those lines' exceptional points.
- State: **walled as posed** (M108's prior-art check, 27 Nov, `swarm/M108/PRIOR_ART.md`, unrefereed): every g1^2 circuit shares
  the curves C_V (the g1-edge rank-drop projection) and C_13 (unidentified, s-degree 13); g1^3 circuits avoid them only at the
  denominator level, while the exact det M contains C_V, C_13 and s = -h; about 10 % for thousands of core-hours. The lift
  (I107) is the cheaper route to Theorem A0. A narrowed gated brief is on file (`swarm/M108/MISSION.md`). Not to be carried
  over unless the lift stalls.

### I107. The remaining strata of (AX0)(i)'s lift at 65521 (source: `swarm/X47/result.md` Open strata, Next steps 2-3)

- Idea: finish the one-prime lift of piece A (d4dedf66 holds the closed strata). Left: the bounded g_1-edge at normal
  rank drop (the curve V = 0 and the finite set where every cross-product multiplier vanishes; first normal schemes of
  dimension 2 and 1 mod p) and with k3v3 a unit (T1 at order 2 there by `gpure.txt`; T2 missing: use the monic
  quadratic in w and linearity in x, as on the h-edge); the bounded h,s corner (z residue 0 or 1/8; in v(h) > v(s)
  the row-7 w pivot is a unit); the other guard corners; parameter poles and mixed jet infinity (several fans meet the
  balance v(s) + v(g_1) = 4 v(h); X47's fans are unrefereed, `swarm/X47/REVIEW.md` verdict 8).
- First test: the g_1-edge z-unit order-2 coefficient ideal and its residue height, as on the h-edge (15-30 min on
  four cores, 3 GB); rerun `faces.py`, `triple.py`, `mixed.py` before relying on a fan.
- Notes: M108's check (27 Nov): the g1-edge rank drop projects onto C_V = {3s(16h^2+1) + 32h^3(h^2+1) = 0}, where
  g1's order is 3. X49's prior-art check (27 Nov 12:07, `swarm/X49/PRIOR_ART.md`): theta = g1, k = 3 on the whole
  g1-edge mod p; C_13 is covered by E_g (not a lift stratum); the core is fat at the corners (every core row vanishes
  at h = s = 0), so the corners were re-posed in M48's raw coordinates. X50 (27 Nov, `swarm/X50/result.md` Next steps,
  `procedure.md` Sec. 3; `swarm/X50/REVIEW.md` verdicts 9, 14): (a) X48 closed I105 over C_V in its own model. An
  integral normal-coordinate change with invertible row transfer on C_V carries the quadratic cokernel class up to a
  unit square, so check such a transfer to X49's Gamma_V, or verify the needed normal rows directly there (heuristic;
  1-2 h). (b) For the z-unit T2 at order two, the coefficient pieces are R/(a_i) and
  R/((a_i) + {s.b : s.a = 0}), so only the exact syzygies of the constant rows are needed (ACCEPTED).
- State: **tried by X49 (27 Nov, two turns): did not work for the corners; the lift stopped** (the user's re-gate on
  step 1, the earlier raw poles at (h, s), did not pass, 14:08-14:44). Closed at the (h, s) corner (exact at 65521):
  raw levels 3-6 integral with any higher poles and a single k4v0 pole of any order (ACCEPTED, 0e37d935); only z
  unbounded in the core and v4-maximal first poles at levels 4-5 (in outline, 3618a90b). Open there: every stratum
  with two or more unbounded raw directions (positive-dimensional necessary systems after one or two strict steps;
  156 occupied mixed-infinity cones), and levels 3-5 integral with a level-6 pole: 10 + 30 exact centres of rank 13
  of 14 with an s-tangent (X49's closure of the 10 was an evaluation error, `swarm/X49/REVIEW_2.md` Errors 1).
  Unchanged from the first turn: Gamma_V reduced to at most 60 residue h-values, the eight multiplier centres, the
  z-unit residues located; the other corners, parameter poles and mixed infinity untouched. Steps 2-3 (Gamma_V with
  X48's pencil, the z-unit T2) were not started (the stop rule). With I106 walled at the same corner, Theorem A0 over
  Q needs a new idea (I112). `swarm/X49/result_1.md`, `result.md`, `earlier.md`, `swarm/X49/REVIEW.md`, `REVIEW_2.md`.

### U45. The g_1-edge's eight multiplier centres carry the special factors (source: `swarm/X49/theorem.md` B1-B3)

- The common multiplier zeros of the g_1-edge form an exact degree-8 Q-algebra (H8 = 10752h^8 - 3040h^6 - 1952h^4 -
  331h^2 - 21); mod 65521 H8 splits into four quadratics, and exactly these account for the h-only common factors of
  both B1 chart presentations on Gamma_V (C4 is two of them). Over all eight centres the quadratic direction schemes
  are positive-dimensional in each of the three charts. On the z-unit face the off-Q residue algebra (1134 points) has
  no F_p-rational h. Exact over Q (H8) and at 65521 (`swarm/X49/REVIEW.md` verdicts 6-8).
- State: unexplained (the lane notes the coincidence, `theorem.md` B2). Matters for I107's g_1-edge continuation.

### U46. Rank 13 of 14 with an s-tangent at every "levels 3-5 integral" centre of the (h, s) corner (source: `swarm/X49/REVIEW_2.md` verdicts 3-4)

- At the raw (h, s) corner with levels 3-5 integral, the divided system of X49's P_6 has 10 exact centres over
  k3v3 = 0 (a Q-algebra over 483840 g_1^10 - 1291200 g_1^8 + ... - 10130432) and 30 over k3v3 = 1/8. At every one the
  Jacobian in all 14 coordinates has rank 13: the h-column is independent and the kernel vector has v_s = 1, v_h = 0
  (msolve, exact at 65521; the same on the referee's independent projection). On k3v3 = 1/8 the modular quadratic
  coefficient along the tangent also vanishes in the cokernel (X49, CLAIM).
- State: unexplained. Both residue branches of the level-3 row behave alike; the s = 0 family may be tangent to the
  divided system there. X50's order-two coefficient formula decides each centre (minutes); matters only if I107 or
  I112 resumes the corner.

### I111. "C_8 onto" as an identity: rank L = 2 from rank C = 26 alone (source: `swarm/X52/REVIEW.md` verdict 1)

- Source: X52 (`mechanism.md` Sec. 1) and its referee.
- Idea: the stage-10 transfer has rank dim coker C - dim coker C_8, C_8 = C on the 19 odd rows of stages 4-8 (684e7444).
  So where C_8 is onto, rank L = dim coker C: rank L = 2 at every jet with rank C = 26 (M96 Corollary 4's hypothesis on
  E_T), and rank L' = 2 on E_A wherever rank C = 26 there (M101 verdict 9's "Missing for ACCEPTED"; rank C = 26 at E_A
  is accepted in outline, M92 verdict 2). C_8 depends only on the jets of levels <= 7; its pivots may be monomials in
  h, g, s as in X45's 12-minor.
- First test: a 19-minor of C_8 symbolic on M56's Q-model (M96's `q2_exact.py` builds M symbolically), or C_8's rank at
  M92's certified real E_A jet (5b284e96) and at the three exact E_T jets (an hour). Observed 19 at 8 orbits
  (`swarm/X52/review/ref_transfer_rank.txt`).
- State: open (27 Nov, from X52's review).

### I109. The nested-axis scope of (AX0)(i): h != s and a strict-extremum inequality (source: `swarm/X53/REVIEW.md` verdict 5)

- Source: X53 (`backbone.md` Sec. 4, l. 58) and its referee.
- Idea: Theorem A0 is used at a nested (strict-extremum) axis. There a simple zero of W on l forces h != s (the
  Hessian of psi at the crossing is diag(2(h - s), 0), rank one; proved). A strict extremum also needs a sign condition
  one order up: in the normal plane, psi - psi(Gamma) = lambda x^2/2 + c x y^2 + d y^4 + (higher weight), lambda =
  2(h - s), y -> -y by parity, so lambda d >= c^2/2 is necessary (else psi changes sign along x = -c y^2/lambda). c
  and d are polynomials in the 4-jet of psi, i.e. in the stage-4 data of the jet. So nested fields need (AX0)(i) only
  for real jets with h != s that satisfy this inequality: a semialgebraic cut that could remove real failure sets.
- First test: compute c, d in M40's or model J's coordinates (minutes) and evaluate lambda d - c^2/2 at M94's two
  certified real stage-9 (AX0) jets with s != 0 (6aa2ca0d). If it is negative at both, test along the exceptional
  curve: the physical A0 might then need less than stage 10 there (heuristic; an hour).
- State: open (27 Nov, from X53's review).

### I112. A corner-adapted Cramer certificate for (AX0)(i)'s piece A in raw coordinates (source: `swarm/X49/REVIEW_2.md`, "Stopping")

- Source: the referee of X49's continuation.
- Idea: both routes to Theorem A0 over Q stop at the corner h = s = 0: the core is fat there (every core row lies in
  (h, s)), so every core circuit determinant vanishes there to high order (M108), and the lift has no step for
  several unbounded raw directions (X49). In M48's raw coordinates the corner face is a reduced linear sheet with a
  unit Jacobian along the s = 0 family (X49 REVIEW verdicts 1-2, REVIEW_2 verdict 2). A Cramer circuit of the raw
  rows (after the level-8 quotient) for a target s^m g_1^k (the s = 0 family forces a power of s) might have a
  determinant u(h, s) with u(0, 0) != 0. Then no zero with s != 0 lies near the corner at any prime, the corner is
  closed over Q at once, and piece A is left on D(h, s) = 0 away from h = s = 0. Unknown: whether the raw poles force
  u(0, 0) = 0, as the core's fatness forces det = 0.
- First test: X47's point-lift support (K65) on the raw rows for the target s g_1^2 at a point of h = 3; then the
  circuit's determinant mod p on two lines through the origin, (h, s) = (lambda a, lambda b), at a few lambda: its
  lambda-order at 0 against the order forced by s (heuristic; an hour or two locally). K23 warns that raw-size
  certificates may be large.
- State: **did not work as posed** (X56's prior-art check, 27 Nov, refereed; no lane, the user's decision). Cramer's
  rule cancels the target's s^m, so det g_1^k lies in the ideal, and the exact s = 0 graph (all h) forces s | det for
  every support (c1729b41, proved): no circuit determinant is a unit at the corner. Open and held: the guard-stripped
  reading, det = h^a s^b u with u(0, 0) != 0, or guard-divided columns (`swarm/X56/MISSION.md`; heuristic 10-20 %).
  First test if reopened: one raw circuit mod p (point-lift support at h = 3), the det's orders on lines s = c,
  h = c and through the origin; u(0, 0) != 0 iff the origin order is a + b (cost unmeasured for the raw rows).
  Such a certificate exists if piece A holds; its size is the question. `swarm/X56/PRIOR_ART.md`,
  `swarm/X56/REVIEW.md` (verdicts 3, 6, Errors 1-2).

### I114. The generic degree of (i)'s stage-9 cover: an upper bound 536 (source: `swarm/X54/gaps.md` Sec. 1; `swarm/X54/REVIEW.md` verdict 2)

- Source: X54 and its referee (27 Nov). New.
- Idea: 13abce5a (S_536) is proved given that the generic fibre of CORE10's core[0..4] has at most 536 points over
  the closure of Q(h0, g0, s0); slices, primes and lines give only >= 536. Two routes: (a) M43's (b9) at p0 = (1, -2,
  3/2): no point of the closure of X9 at infinity over p0, by M46's Lemmas R and E applied to the five stage-9 rows
  (with an OCERT-type lower bound where Lemma E needs one), then an exact count of the fibre at p0 over Q; (b) Groebner
  witnesses over Q(h0, g0, s0): ideal members with explicit cofactors whose leading monomials leave at most 536
  standard monomials. A mixed volume of 536 in other coordinates would do it too (628, 618 reached; M42).
- Why still promising: it upgrades 13abce5a (and K54's 1 - 1/e reading) to proved; (a) reuses M43/M46's machinery
  and M42's boundary data (six B-top components at p0).
- First test: the rank survey of M46 Proposition 3 with the five stage-9 rows only, mod p at p0: list the boundary
  points where Lemma R fails and their embedded lengths (`swarm/M46/reduce3.py`; at z5 the length is 0, at O* the
  slice length 9). Hours. Only worth a lane if a result uses S_536 or the degree as a premise.
- State: open.

## Ideas for the (ii-a) first target and Theorem 1's scope at s0 = 0

### I102. A stratified Cramer rule for the pressure system (AX_p) (source: the orchestrator, 26 Nov; the user's choice)

- Source: the orchestrator's lane candidates (26 Nov 23:15); `rounds/R11/STRATEGY.md` Sec. 0, 3 (Theorem A_p would do most
  for the Goal; no five-parameter budget buys it).
- Idea: in vacuum, the stratified Cramer rules (6cde18ab, 75e0c575, 2755f7f2; 634ee970 on s = 0; 53994033 on g = 0)
  explain stage 10: S v = L (F1..F4) ties the crossing jet's displacement to the first stage-10 obstructions, and their
  common zeros lie in the container E_T (hence the container forms 30948700, 4fdfb117). Does the mechanism carry over to
  (AX_p) (5120c321) with its pressure and current profile parameters? If so, (AX_p)'s common zeros localize to a
  pressure container, and Theorem A_p (190c9e49) gets the shape Theorem 1 has, with a smaller effective parameter
  count than M100's (028c727c: stage 11, margins 6 and 8).
- First test: the odd system of (AX_p) at invariant stage-9 jets on one profile slice where the vacuum rule is known:
  does the analogue of the level-8 block and of S v = L F exist, and with which correction terms in the profile
  parameters?
- State: **did not work: walled for its payoff by a count (heuristic); the identity itself untested** (X46's
  prior-art check, refereed in `swarm/X46/REVIEW.md` verdicts 1-5). Pressure adds only even unknowns at the crossing
  (67e22ac9, accepted in outline). A container localises only where f < k < f + d (f: even fibre over the d
  parameters, k: odd cokernel); with pressure stage 9 has f = 4 (the tails; the container is dominant) and stage 10
  has k >= 7 > 5 (expected empty). Nothing in A_p moves. One condition is open: generic Pi10^p = 0 (it follows if
  rank C10^p = 33; it needs the pressure odd engine). The pressure Lemma 1 has vacuum's form, v_P + v_u = g0 s0
  (6770bf8b, the referee's exact computation), so v^p vanishes nowhere on (i)'s scope.
  Not to be carried over; X46's narrowed brief is on file if A_p's footing is wanted, with its item 4 (the odd ranks)
  first (REVIEW verdict 10). K10. X52 (27 Nov) sharpened the count, not the verdict: the top odd block at the
  crossing is z-free, so coker C10^p >= 10 and the new stage-10 conditions are >= 8 where rank C9^p >= 26; and it
  sketched the pressure Theorem 2 (both accepted in outline, `swarm/X52/REVIEW.md` verdicts 7-8).

### I103. Do the profile directions (c0, p0) stay cheap at stage 11? (source: `swarm/X46/PRIOR_ART.md` Sec. 8)

- Source: X46's prior-art check (26 Nov), entered by the orchestrator.
- Idea: the real lever on A_p's parameter count is the profile directions, not re-centring. At stage 10 they are cheap
  (Observation P, K61: whole (c0, p0)-planes in 30 s); M47's stage-11 lines (I11c on c0, I11s on s0 in chart form;
  msolve 0.11) gave no answer in 20000 s (36 and 103 GB). `rounds/R11/STRATEGY.md` Sec. 3 prices a fourth direction by
  transplanting M88's cost.
- First test: one stage-11 (i) (c0, p0)-plane at a generic (hh, g0, s0) with msolve master and weights, against the
  same plane's (hh, s0) twin. A pricing question, not a structural one.
- State: open (26 Nov; pointers checked by X46's referee, `swarm/X46/REVIEW.md` verdict 11). Carry over only if A_p
  is taken up.

### U44. With pressure, the stage-11 obstruction increment of (i) (11) equals the vacuum odd cokernel at stage 10 (11) (source: `swarm/X46/PRIOR_ART.md` Sec. 3.3, 8)

- The stage-11 increment of R - r_c is 11 both for (i) and for the (ii-a) first target (M100: 11, and 12 - 1); it equals
  vacuum's coker C10 (11, M74, CLAIM). Vacuum's own stage-11 increment at a fixed stage-10 fibre is 12. With the
  profile 2-jet fixed the pressure increment is 12 too; the tails absorb exactly the stage-10 obstructions
  (5 -> 4 -> 0). Counts CLAIM, three primes (`swarm/X46/REVIEW.md` verdicts 3, 11). PRIOR_ART's "both of M100's
  stage-11 margins follow from it" is numerology.
- State: unexplained. Understanding only; not to be carried over unless A_p is taken up.

### I99. Prune M93's h0 -> 0 boundary with the plane fact d8c90967, in raw coordinates (source: `rounds/R11/STRATEGY.md` Sec. 5, X44)

- Source: the round-11 strategy assessor X44 (26 Nov), entered by the orchestrator.
- Idea: conditional on d8c90967 ((i) at stage 11 on h0 = 0 mod p, CLAIM; its controls I95CTL, I95SING pending), a
  characteristic-0 jet whose raw Taylor coordinates are integral at a place above 65521 with g0, s0 units and h0
  reducing to 0 reduces to an excluded jet of the native h0 = 0 plane; this covers h0 of positive valuation as well as
  h0 = 0. A point with finite eliminated-core coordinates can still have a pole once the raw coordinates are recovered
  through a pivot containing h0, so the h0-edge chart of M93's inventory may be removable or mergeable with a chart at
  jet infinity.
- First test: in M93's pricing lane, back-substitute the recorded pivots on one h0-edge chart at its generic point and
  identify which raw coefficient must have a pole (a few workstation hours).
- State: tried by X45: partly worked. The integral part (raw coordinates integral, g0 s0 units, h0 in m) reduces to
  the native plane, so d8c90967 excludes it at 65521 (20033f92, ACCEPTED as an implication; `swarm/X45/strata.md`
  D3, `REVIEW.md` verdict 12). The first test (which raw coefficient has a pole on M93's h0-edge charts) not run;
  what is left of the edge is raw-coordinate poles and g0 in m. Carry over with M93's pricing.

### I104. The single-pole class of the g0-edge at 65521: the global residue test (source: `swarm/X45/result.md` Next steps 1)

- Idea: on the unit-hs EC9 chart, a pole of e5_1 alone (v(e5_1) >= -v(g)) with kappa_6 a unit forces P5 in g O, and
  its residue satisfies EC9 at g = 0, P5 = 0 with h s kappa_6 != 0 (X45 `strata.md` R3; the slopes are multiples of
  P5 mod 65521). A `[1]` of that system excludes the class at 65521.
- First test: eliminate e3_1 with the kappa_6 pivot of P5 and solve the remaining five EC9 equations with the guards
  (the (3, 7) slice is `[1]` in 0 s; the native two-parameter test timed out at 45 s locally): price on a line, then one
  exact cluster solve (minutes to hours, tens of GB).
- State: **tried by X48: worked (CLAIM at 65521).** X45's test was a curve (prior-art check); X48 built the full
  residue system Sigma (X45's slope identities over Q, the pole amplitude Z = res(g e5_1), Pi = P5/g fixed by the fifth
  row): a plane unit with only h s kappa_6 inverted (18 s, 0.6 GB), which also covers Z = 0, so WALLPK is not needed
  (00f9e6e1, ACCEPTED as an implication; d5eeb896, CLAIM). `swarm/X48/theorem.md` (I104), `swarm/X48/REVIEW.md`
  verdicts 12-13, Errors 1.

### I105. kappa_6 = W2 = 0 at the g0-edge: a transverse obstruction along the residue family (source: `swarm/X45/result.md` Next steps 2)

- Idea: at kappa_6 = W2 = 0 every residue equation vanishes on e3_3 = 0, e4_4 = h^3 s (other entries free), so no
  residue unit can exclude it (X45 `r1_affine.txt`, `r1_sample.txt`). Lift one order: along the family, the g^1
  terms of stage 9 and of F1..F5 with the residues of kappa_6/g and of the next W coefficient (level 6 enters) as
  unknowns; a `[1]` of that first-order system excludes the stratum at 65521.
- First test: write the first-order system on the family at one (h, s) mod 65521 and solve it (hours, local).
- State: **tried by X48: worked (CLAIM at 65521), not as posed.** The first-order system has solutions (no `[1]`);
  the obstruction is at order two. Residue set: the exact graph F and two vertical graphs over 4h^2 + 1 = 0; exact
  first-order identity on F; order-two units on the selected-minor open (Z2PLANE, 51 GB), the walls A1, A2, the
  regular rank divisor; K0 by an exact common linear row and a binary pencil, whose 16 zeros (h^2 = -1) a
  twice-normalized Hensel chart excludes; K1 and the vertical graphs by transverse tests (00f9e6e1, ACCEPTED as an
  implication; d5eeb896, CLAIM). Not explained: why the pencil's zeros sit at h^2 = -1 on a quartic in S/h; W3
  vanishes identically on F. `swarm/X48/result.md`, `swarm/X48/REVIEW.md` verdicts 1-11; next: I108.

### I108. The rest of W11ALL's g0-edge above 65521, and its transfer into M93's lift (source: `swarm/X48/result.md` Next steps 2; `swarm/X48/REVIEW.md` Open ends)

- Idea: with 00066630, 1adf35ab and 00f9e6e1 the g0-edge at one place above 65521 is closed for an integral M40 low
  jet with h, s units and for the single e5_1 pole (one prime, given Z_0). Write the bookkeeping that carries these
  M40-coordinate strata into M93's lift (X45's chart transfer, M60-core charts), and price what is left: core poles
  (a pole among e3_1, e3_2, e3_3, e4_2, e4_4: leading-coordinate charts, as M93's x-infinity), kappa_6 in m with an
  e5_1 pole (U/z loses its unit), the h-corner's exceptional loci (s kappa_6 (24 e3_3 - 1)(32 e3_3 - 1)
  (4 e3_3 s - 3 e3_0) in m), s in m, parameter infinity.
- First test: the integration check X48 names (under an hour, no new plane run), then the five core-pole charts'
  leading systems at one (h, s) mod 65521 (minutes each, local).
- State: tried by X51: partly worked. The two cores are related by an exact triangular map (734d261f), so M93's
  finite g0-edge is M40's "h, s units, core integral"; its last stratum A (kappa_6 in m with an e5_1 pole) closed in
  the integral pole chart t = 1/e5_1, Z = g e5_1, so the finite g0-edge is empty at 65521 (420abca6, an implication
  from four CLAIM inputs); C1 closed except the rank-13 locus e3_0 = e3_2 = e3_3 = 0 (residue units, CLAIM). Left: C1's
  rank-13 locus, C2a, and the corners B, C2b (with x-infinity), D (with the s0-edge), E (parameter infinity).
  Observation: the EC9 leading cone of B maps onto M60's leading surface under the map's leading terms, so B is one
  problem in either core. `swarm/X51/result.md`, `swarm/X51/REVIEW.md` (Open ends).

### I65. The family form on the plane (source: R10 I65)

- Source: M85 (Next steps 5-6) and its referee; with I60 (M83's referee) and I62 (M83 and its referee).
- Idea: M83's route with (h0, g0) as ring variables: (T1f) certificates D(h0, g0) mod p; (T2f) of the order-1
  wt-units from the line by the joint grading (I60); Bs, Bn by a global mod-p Lemma E (I68) or by I62's raw-core
  rigidity along L (no characteristic-0 input); corners by Lemma R or I66; strata (c1)-(c3) not started.
- Why still promising: the family form removed the residue classes on the line (2e47fe33); M85's referee puts the
  route to the plane at about 15-20 % if M86 closes the class t = 3.
- First test (M86 has closed the class t = 3 at 65521, CLAIM): the three plane probes of `swarm/M85/REVIEW.md` Open
  ends 3: (T1f) of a3vwt mod 65521 (cluster; M86 expects minutes to hours, tens of GB), I60's scaling for one unit
  (minutes), Bs over Q(h0, g0) with a global mod-p test in Lemma S's form (characteristic polynomials over
  F_p(h0, g0) of the corner charts' invariant coordinates). Corners by Proposition K, thick units by Proposition V
  (0a191581) rather than by Lemma R; `swarm/M86/result.md` Next steps 3, `swarm/M86/REVIEW.md` Open ends 4.
- State: open.

### I66. Lemma R with lengths instead of reducedness (source: R10 I66)

- Source: M85's referee; with I61 (M83 and its referee; Lemma E is its etale case).
- Idea: p is a nonzerodivisor on M = S_q/J_q if M/pM has no embedded primes and, at each minimal prime, its length
  equals the characteristic-0 multiplicity; this allows thick special fibres. Proof sketched only.
- First test: write the proof for a referee; then the lengths at the minimal primes of the corner locus over t0 = 3
  mod p against the multiplicities over Q. Needed only if RADP answers "0" at t0 = 3 (M86's fallback).
- State: tried by M86: worked, partly. The lemma is proved in general form (Theorem L with Lemmas L1, L2; 0ccb5a02,
  ACCEPTED), and Lemma L1 (p-torsion is seen at the associated primes of the special fibre) closed cut, cvt, nr2wt
  and nr3wt at t = 3 by transfer (Propositions K, V; 0a191581). The length comparison itself was not needed and was
  not run on the line (RADP never answered). `swarm/M86/theorem.md` Sec. 1-2, `swarm/M86/REVIEW.md` verdicts 1, 3,
  5 and Errors 1.

### I68. The e-divisor as one scheme (source: R10 I68)

- Source: M85 (`result.md` Sec. 8), entered by its referee.
- Idea: Bs, Bn and the corner pieces of u~, v~, r~, q~ are charts of one boundary family (20 sheets over the line);
  as one scheme, with Lemma E on its etale locus, it replaces several units and is the plane's form of Lemma E (I65).
- First test: the 20-sheet family over g0 = 6 mod 65521 in the e-grading's weighted coordinates: is it finite over
  the line, where does it ramify (M85 Next step 5, endorsed by its referee; about a day)?
- State: partly, by M86's Lemma S: characteristic polynomials over F_p(t) of the deck-invariant coordinates of a
  corner chart on B_s's 20-point family show where sheets leave B_s and where they land in the corners (1 min
  Singular, 2-4 min python-flint per chart and prime); the one-scheme cover itself is not built.
  `swarm/M86/theorem.md` Sec. 3, `swarm/M86/REVIEW.md` verdict 4.

### I80. A certificate polynomial for (T2f), and Proposition V on the plane (source: `swarm/M86/result.md` Sec. 7)

- Source: M86 (`theorem.md` Sec. 4 Remark 3; `result.md` Sec. 7) and its referee.
- Idea: for a unit with one boundary variable, the residues t0 at which the family mod p has vertical associated
  primes are the roots of one polynomial d(t) = (Jbar_k : Jsat) ∩ F_p[t] with Jsat = Jbar_k F_p(t)[x] ∩ Sbar; off them
  Corollary V0 and the basis over Q(t) give (T2f). On the plane: sort the associated primes of the special fibre by
  their image in the parameter plane mod p (dominating: a basis over Q(h0, g0); over a curve: a line problem; over a
  point).
- First test: d(t) for nr2wt and nr3wt on g0 = 6 mod 65521 (one saturation each; nr3wt's family needs 5 GB, cluster).
- State: open.

### I81. The other roots of the units' D on g0 = 6, by Proposition K (source: `swarm/M86/result.md` Next steps 2)

- Source: M86 and its referee.
- Idea: close the remaining exceptional classes at 65521 with M86's tools: cut, cvt at the other roots of their D
  (6 and 19300 done for cut; 27/5 needs Lemma D for a bad point of length 2; the two quadratic factors need Lemma S
  at a place of degree 2), crt at the roots of its D with theta = T Z (Proposition K; CERTP rtP gave D = 1 for T Z at
  both primes), Z2 at the two roots of its D.
- First test: cut at t0 = 27/5: the structure of (Ibar + (T^2, T U)) : T there (length 2) and whether the sheet is
  tangent to T = 0 (minutes, workstation).
- State: open.

### I70. The (ii-a) container E_A, never computed (source: `rounds/R10/container_theorem.md` Remark C2)

- Source: the container theorem's referee (24 Nov, Open ends); first in `rounds/R10/STRATEGY_i.md` Sec. 7. New.
- Idea: by M40 Cor. 2.1 (b) (ae63ff29) the first target can fail only over pi(E_A), E_A = {invariant stage-9 y over
  (h, g, 0), q(y) != 0, (1, -1) in Pi(y)}: two conditions on a 2-fold, so expected finite.
- Why still promising: a finite container would turn the first target into finitely many points, each tested by
  stage 10 as M81 did on E_T(R); M40's census of 913 of the 2756 points of s = 0 mod 53 found none (CLAIM). The
  container step is a fact (M89): Theorem 1 needs the first target only over pi(E_A(R)) cap D_ell,0 (4fdfb117, exact |
  ACCEPTED, no open input).
- First test: E_A at s = 0 on one line h = const mod a large prime with M40's engine (M70's cores hold only on
  h g s != 0), then the plane mod p on the cluster; count its points.
- State: did not work (M92's prior-art check, 25 Nov; no lane, the user's decision; `swarm/M92/PRIOR_ART.md`,
  `swarm/M92/REVIEW.md`): pi(E_A(R)) cap D_ell,0 is not empty (a certified real E_A jet, 5b284e96), and E_A is E_T's
  trace on s = 0, of the order of 1e4-1e5 points (outline and heuristic; K88), so a complete list is E_T's
  plane-section wall. Not done: stage 10 at the certified jet (M63's five functionals; about an hour).

### I71. Two small open ends of the container theorem (source: `rounds/R10/container_theorem.md` verdicts 3-4)

- Source: the container theorem's referee (24 Nov, Open ends). New.
- Idea: (a) the identification nr2 = q/2, ni2 = -r/2 for all s0 and the restricted container form; (b) one
  Hensel-lifted rigid point of the cover gives dim pi(E_T) <= 2 exactly (with 13abce5a).
- Why still promising: (b) bounds the container for (i).
- First test: (b) M40's slice test at one rational point mod a large prime and the Jacobian of EC9 there (minutes).
- State: (a) worked (M89, 25 Nov; `swarm/M89/REVIEW.md` verdicts 1-2): e78f3c05 ACCEPTED (exact) for all s0 (the
  script read and rerun, an independent sympy engine, e50 at five points; a hand derivation, ungraded), and the
  candidate is fact 4fdfb117 (no field has data at a crossing outside pi(E_T(R)) cup (pi(E_A(R)) x {0}); exact |
  ACCEPTED). (b) open.

### I87. The Cramer rule at s = 0 for the (ii-a) first target (source: `swarm/M96/result.md` Sec. 7 N4)

- Source: M96 (N4) and its referee (`swarm/M96/REVIEW.md` verdict 14).
- Idea: at s = 0 the 960 s of (T2) vanishes and Z leaves col C, while the q11 entry -13440 h of the family's
  derivative D survives (75e0c575); the same computation should give [(kappa.c_P - kappa.c_u) + 13440 h t
  (kappa_311 - kappa_131)] q = kappa^T R (A z + b), t the free level-7 coordinate (e7_0 at s = 0). A Cramer rule for
  the first target with t as an unknown; it may also say whether Pi depends on the family at s = 0 (K45, open). E_A
  (I70) is where (1, -1) lies in Pi.
- First test: the identity at the rational orbits of one s = 0 slice mod p with M40's engine (it reduces at s = 0;
  K45), at two values of t (an hour).
- State: tried by M101's prior-art check (26 Nov; no lane, the user's decision). Did not work as posed: the premise is
  false. Z stays in col C where h != 0, Pi is constant on the s = 0 families where h g != 0, and t does not enter. What
  replaces it worked: the identity holds at s = 0, and off Omega_0 = 0 without F4 and F5, so F1 = F2 = F3 = 0 forces E_A
  (634ee970, exact | ACCEPTED). The first target over E_A is three functions on E_A, and listing E_A is still the
  wall (K88). `swarm/M101/PRIOR_ART.md`, `swarm/M101/REVIEW.md` verdicts 1-9. Not to be carried over.

## Ideas for (AX_p) (pressure; the user's go of 26 Nov)

The count of M100 (028c727c, K92; heuristic) expects (i) and (ii-a) empty from stage 11 (margins 6, 8) and (ii-b)
from stage 10. The ideas below are its next steps.

### I89. The (ii-a) first target at stage 10 on a p0-line: a test of the count's least certain prediction (source: `swarm/M100/result.md` Sec. 9 item 2)

- Source: M100 and its referee (`swarm/M100/REVIEW.md` verdicts 8, 10).
- Idea: the count says the (ii-a) first target fails at stage 10 on a hypersurface of (hh, g0, c0, p0). A line then
  meets it in finitely many points. In parts (ii) the count was pessimistic twice: (ii-b) at stage 9 and chart B at
  stage 10. A line with no failure would mean (ii-a) might be decided at stage 10, one stage below the campaign.
- First test: M35's `--pelim` formulation on one p0-line at stage 10, both primes. Cluster, a few hours at 16 cores.
- State: open. Carry over only if the user wants (ii-a) at stage 10. Otherwise stage 11 decides, and this only tests
  the count.

### I90. A stage-11 (ii-a) generator without the level-10 rows (source: `swarm/M100/result.md` Sec. 3, Sec. 8)

- Source: M100 (`subsets.py`) and its referee (`swarm/M100/REVIEW.md` verdict 9).
- Idea: without the 7 level-10 rows, (ii-a) at stage 11 keeps margin 1 (count). The generator then needs levels <= 8
  only (`pcross.crossing(..., nmax=8)`). (i) needs at least 2 of the 7 rows.
- First test: one stage-11 (ii-a) slice with and without the level-10 rows (msolve, both primes). Compare the answers
  and the time (hours, cluster).
- State: open. Carry over if a five-parameter (ii-a) campaign is planned: it is the cheapest generator the count
  allows. Margin 1 is thin and lies in parts (ii), where the count has erred (pessimistically).

### I91. Why chart B at stage 10 is clean where the count predicts failures (source: `swarm/M100/result.md` Sec. 4, 8)

- Source: M100 and its referee (`swarm/M100/REVIEW.md` verdict 10, Errors 1).
- Idea: at fixed (hh, g0) the profile directions alone make chart B's stage-10 map dominant (rank +2 = R), so every
  (c0, p0)-plane should meet a finite failure set. On hh = 0 the count gives R - r_c = 3 = d. Yet M47 found seven
  planes clean, and G4G all of hh = 0 (f5c137b1). Candidates: a forced zero in the chart's target ni2, or solutions
  escaping to infinity. Neither is visible in the stage-5 row, s1 = -2 (8 hh + g0) ni2 / (16 hh + g0).
- First test: the iib9-style structure (`swarm/M100/iib9_structure.py`) on one clean plane's stage-10 system: linear
  parts in ni2 and the base ideal (an hour).
- State: open. Understanding only. Not to be carried over unless chart B at stage 10 is to be stated for all
  parameters.

### I110. M35 Proposition 1 to proof level: an all-symbolic Cartesian identity for E4, E6 (source: `swarm/X53/result.md` Next steps 2; R10 I35)

- Source: X53 and its referee; M35 REVIEW verdict 2 (what is missing for ACCEPTED); R10 I35 (set aside then as
  outside the goals; pressure is a goal since 26 Nov).
- Idea: Theorem A_p's footing is accepted in outline only because the closed forms E4, E6 of the pressure line system
  were checked as PDE residuals at random rational data, not as identities with all jets symbolic. Do what M71 did for
  vacuum (L13): an independent Cartesian engine and an exact symbolic identity through the levels E4, E6 use.
- First test: the level-4 identity (E4) with all jets symbolic in an independent Cartesian engine, reusing M71's
  vacuum engine with the two profile terms added (a lane-day on the workstation; split by level if over 3 GB).
- State: open (27 Nov). Raises 992e4afc and hence 190c9e49, 4b2a142b from "in outline".

## Ideas for the general vacuum case (Theorems G, G*)

### I113. A certified (c, x~, y~) patch of Y' for the closed-axis tests (source: `swarm/X55/result.md` Next steps 2; `swarm/X55/REVIEW.md` verdicts 1, 3-4)

- Idea: at M36's certified jets the stage-9 set is locally a graph over 26 frozen coefficients with (c, x~, y~) as
  coordinates of its 3-dimensional second-jet image (395fa4f1, exact). On a patch around the elliptic jet E, test
  the closed-axis inputs of Theorem G*'s variants (a9af98f1 note): the guarded stationary function f A + E Df
  (f = P~^2 + s1~^2, maximum inside E_L), and A + a x~' E with a per-c weight; then M66's 14 stage-10 functionals on
  their zero sets. Positive outcome per patch: the zero set has the expected dimension 2 (or 1 at fixed c) and the
  functionals have no common zero on it. A surviving real stage-10 jet refutes that variant at stage 10.
- First test: write the normal-form polynomial of Df (P', s1' in level-3 coefficients; one symbolic check against
  M37's A), evaluate f A + E Df and its gradient in (c, x~, y~) at E with `swarm/X55/review/ref_rank.py`'s tangent
  (minutes); then a parametric Krawczyk on a small (c, x~, y~) box (hours; K46). Bears on the general-vacuum goal only
  (R11 STRATEGY Sec. 3: "if general vacuum becomes a priority").
- State: open.

## Tools and infrastructure

None carried. The rerun with msolve master and DMTCP that a goal needs (R10 I59) is I39's first test.

### I72. Every OUT row names the msolve build (source: `swarm/M90/result.md` Sec. 7)

- Idea: `swarm/ORCH/cluster_out.py` reads the per-target line `msolve: <build> <binary>` of `python -m qslib.msolve
  run` (gen_solve's blocks, from the M90 qslib commit on) into the OUT row of `JOBS.md`, so that a master answer can
  never be taken for a 0.11.0 one (M84's referee, Error 3).
- First test: parse a gen_solve log of the patched driver (`swarm/M90/review/ref_patch.py` writes one); about 20 min
  with a test in `swarm/ORCH/test_cluster_out.py`.
- State: open (orchestrator).

### I73. Move the (G'1)-(G'3) and CRT copies to the library (source: `swarm/M90/result.md` Sec. 5, 7)

- Idea: M86 and later lanes replace their copies of M85's `frecon.py` / M83's `trecon.py` (Singular checks, `ratrec`
  and CRT loops, prime lists, height profile) by `qslib.singular.check_basis` and `qslib.exact.reconstruct`; P7 of
  `rounds/R11/qslib_check/PROPOSALS.md` then shrinks to the chart transforms.
- First test: rerun one of M85's (G'1)-(G'3) checks through `check_basis` and compare the verdicts (about 1 h).
- State: open.

### I74. `singular.run` fails on the warnings that change a script's meaning (source: `swarm/M90/REVIEW.md` Errors 3)

- Idea: run Singular without `--no-warn` and add "is invalid as characteristic" and "is no standard basis" to
  `singular.FATAL`, so that a hand-written `ring r = 65520, ...` (silently mod 32003) or a `reduce` modulo an ideal
  without the standard-basis attribute is not `ok`.
- First test: the two probes of `swarm/M90/review/ref_run.py` as tests, plus the suite (whether other warnings
  appear in normal runs); 15 min.
- State: open (orchestrator or the next qslib change).

### I77. The master suite at production thread counts and on every node model of a build (source: `swarm/M91/result.md` Sec. 6-7, `REVIEW.md`)

- Idea: add a `-t 16` (and `-t 32`) determinism profile on the preprocessing-heavy inputs (M61's 8992 control, pcross)
  and run the suite once on an Intel v3 node (Xeon Gold 6230) and an AMD EPYC 7352 node: the suite ran at most 4
  threads, while production runs use 16-32 and master's parallel symbolic preprocessing is its newest code; the v3
  build's pass was on an EPYC 7543 only.
- First test: one 16-core job per node model with `--cases 'm61|pcross'` and a `t16` profile (minutes each).
- State: open.

### I78. Admit 0.11.0 by a reference fingerprint, not by its version text (source: `swarm/M91/REVIEW.md` Errors 2)

- Idea: `msolve.admit` accepts a binary as "the 0.11.0 release" when its `-V` and help text look like 0.11.0; the pass
  records already hold each machine's reference fingerprint (`ref.fingerprint`), so 0.11.0 could be admitted only
  with a recorded fingerprint, closing the `LD_LIBRARY_PATH` swap on the workstation. Cost: a library update refuses
  0.11.0 too until the suite is rerun; jobs that name `msolve` on PATH (M86's `job.sh`) must then run in the recorded
  environment.
- First test: the change plus the stub tests of `test_msolve_suite.py` (30 min); check every running driver's
  environment first.
- State: open (orchestrator; not urgent: the cluster's builds load their libraries by RPATH).

### I79. A fingerprint registry for Singular (source: `swarm/M91/result.md`, ideas)

- Idea: the same pattern for `qslib.singular`, whose runs also decide statements: record Singular's binary and
  libraries (factory, flint, gmp) with a pass of a small suite, refuse others.
- First test: none run; `build_identity` works on any dynamic binary (minutes to try on the workstation's Singular).
- State: open.

## Unexplained regularities (ledger)

### U2. Stage 9 fails on exceptional sets and stage 10 repairs it: why, and why is stage 10 empty? (source: R10 U2)

- Source: R10 U2 (round-9 ledger from M51, M52, M64; S1's reading) and U12 (M64's referee).
- Observation: in every part tested stage 9 fails on exceptional points or curves and stage 10 holds (K7, CLAIM mod
  p mostly); in M64's count stage 9 is square (five free low unknowns, five level-5 equations; the odd sector too)
  and stage 10 is the first stage with excess (heuristic; `swarm/M64/REVIEW.md` verdict 11).
- Why it matters: why the stage-10 set is empty, not only small, is the one ledger question whose answer could be an
  identity-type proof of (i) (`rounds/R10/STRATEGY_i.md` Sec. 3).
- Closure does not explain it: stage 10 repairs stage 9 by contact, not closure (M95; `swarm/M95/REVIEW.md` verdict 7).
- State: partly explained by M96 (`swarm/M96/result.md`; `swarm/M96/REVIEW.md` verdicts 3-6, 10-11). Off E_T stage 10
  is empty by an identity: the re-centring identity S v = L F among v(y) and F1..F4 (6cde18ab, exact, ACCEPTED) puts
  every common zero of F1..F4 into E_T (2755f7f2); F5 never enters, because the top odd level fills the z-free rows
  (75e0c575). On E_T three functions remain on a curve (margin 2) and no third identity is known: the emptiness there
  looks generic (heuristic). U12's odd half (28 = 28) is now U38. The first half (stage 9 fails on exceptional sets) is
  M64's count, unchanged. Not to be carried over as a ledger question: what is left is (i) on E_T, which computation
  decides (M88, M93). Reopen if two of the three residual functions on E_T vanish together at a point that recurs
  across primes (test: all rational E_T jets of many slices mod 11, 13, `swarm/M96/result.md` Sec. 9 item 3, about 100
  core-h on the cluster; check each slice's point count, `swarm/M96/REVIEW.md` Errors 5).

### U5. No exceptional F_p-point at any prime tested (source: R10 U5)

- Source: M41 (round 8); M67's census and its referee (`swarm/M67/REVIEW.md` verdicts 5-6).
- Observation: the stage-10 exceptional sets of (i) and (ii-a) have no F_p-point at any prime tested, nor have
  F1..F4 alone for (i) at 21 primes (09dced9c, CLAIM), while positive controls are hit.
- Why it matters: empty, or without rational structure (ca81d136, heuristic)? The answer says what kind of argument
  can close (i).
- State: explained for (i) as far as a census can be (M96; `swarm/M96/REVIEW.md` verdict 5). Off E_T an F_p-point of
  F1..F4 is impossible by an identity (2755f7f2; for M67's CORE10 rows through c6e4bc52, CLAIM). On E_T, about p
  F_p-points per rational component meet two conditions (the quadruple) or three (all of stage 10): an expected count
  of order 1/p per prime, so no hit at 21 primes is what the count predicts (heuristic). Overtaken at stage 11 by M88's
  W11ALL, UNIT with h0, g0, s0 symbolic mod 65521 and 65519 (0ff527cf, CLAIM, cluster-result checked;
  `swarm/M88/REVIEW.md` verdict 1). (ii-a)'s half not addressed (I87).
  Not to be carried over.

### U28. The stage-10 rows on E_T(R) scale like g^2/|h| (source: R10 U28)

- Source: M81's referee (verdict 7) and the M81/ARCS check (C4); with U14 (M65, round 9) and U29 (M81).
- Observation: on the certified points and 3.9e5 arc points, log10 N = -8.8 + 2.0 log10|g| - 0.2 log10|s| - 1.0
  log10|h| (numerical, scatter 1.7 decades); on the stage-9 cover off E_T the branches to g = 0 differ (core[17]
  stays non-zero there).
- Why it matters: the order of each row at g = 0 along E_T(R) is what I56's edge analysis needs.
- State: explained by M94 (`swarm/M94/REVIEW.md` verdicts 10, 13). The edge order 1 is CORE10's factor g: core[8] =
  -30720 g h^4 s^3 F1, core[5] = -24576 g h^5 s^4 F2, core[9], core[6] likewise with admixtures (9c93afb9, CLAIM mod p
  at three points); in the jet normalisation no row vanishes at g -> 0 (b5b9aa4b). The cross-sectional |h|, |s|
  exponents mix the monomials h^4..h^6 s^3..s^5 with the jet's size; the bulk "g^2" is a population statistic no
  decision needs. Not to be carried over.

### U31. Zero torsion, g0 = 2h0, in several roles (source: R10 U31, narrowed)

- Source: M83's referee (U31), M85 and its referee, M61's referee; the reading tau = g0/2 - h0 by S1 (2126543d).
- Observation: g0 = 2h0, zero axis torsion at the crossing, is a plane of (i)'s escape cone D (M68), the genuine
  jump value t = 3 of M83's units on g0 = 6 (exact over Q; M85 REVIEW verdict 8), a failure line of M78's domination
  (edcba67e), a guard line of X41's chart, and the line where (ii-a)'s stage-9 jets with nr2 != 0 drop from 338 to
  332 (pcross, exact vdim at four points of g0 = 2h0 mod 65521 and two mod 65519, 338 next to it; CLAIM at points;
  `swarm/M61/review/ref_runs.txt` Sec. 3-4).
- Why it matters: a reason would say which special lines the plane programs of (i) and (ii-a) must expect.
- State: narrowed by M98 (prior-art check, no lane; refereed: `swarm/M98/REVIEW.md`). For (ii-a) one mechanism,
  exact over Q: at chart N's wt-boundary two rows are s1v times linear forms in (a3v, a2v^2) with determinant
  8 h0 tau, so the surface {nr2 = 0, 3 h0 a3v + 2 a2v^2 = 0} is boundary exactly on g0 = 2h0 (71ee0c04; U34); no other
  boundary jump off the guards (CLAIM, every slope mod 101, 103, 1009). For (i), M46's C4 depends on tau alone and
  falls into C1 at tau = 0 (exact); M78's line is one of a generic family c h0 - g0 (weak). Left: the link to (i)
  (do (i)'s two escaping sheets go to C4's limit, the (ii-a) ones to S; one Puiseux count at a point, about an hour),
  the raw origin of tau in c0 + g0 c4, X41's guard, CORE10's core[14] = (2h0 - g0) core[2], X38's root. Priority low:
  g0 = 2h0 lies outside D_ell for (ii), and in family form t = 3 closes like any other class (M86). Not to be carried
  over (understanding only; no decision depends on it).

### U32. Heavier unknown weights against the parameters are faster, up to about x2 (source: M61 `result.md` Sec. 5)

- Source: M61 and its referee (`swarm/M61/REVIEW.md` verdicts 4, 9; reproduced in part).
- Observation: (ii-a)'s chart AN on a generic line (65521): x1 616 s / 4.2 GB, x2 285 s / 1.9 GB, x3 318 s, x4 507 s;
  on g0 = 6 x2 is 1.4x faster than (2,5,1,1,2), on h0 = 1 no change; the planted finite set of M52's control (chart B
  of the stage-9 rows on g0 = 6, exact linear algebra) gets faster as the weights grow (33 -> 19 -> 13 -> 7 s for
  prod w = 1, 2, 4, 8) although its point count grows with prod w. Measured, one run each.
- Why it matters: a reason (e.g. the Newton profile of the rows: pure parameter monomials in 22 of 23 DRL top forms,
  M61 REVIEW verdict 14) would predict a plane's vector instead of measuring it on lines (I75).
- State: explained as far as decisions need it (M104). The scale has a U-shape: the closing degree grows about
  linearly in it, and zero reductions fall up to x2, then stay flat. The row statistic lambda* gives the best line
  scale, or one within 10 % of it, on five systems (1.25x off on ET0's generic line). No row reading predicts a plane:
  on (i)'s plane x2 lost 4x at guard weight 1. The larger knob is the guard weight (K70; its open part is U41). Not to
  be carried over. `swarm/M104/PRIOR_ART.md` items 1-3, `result.md`, `REVIEW.md` verdicts 6-7.

### U33. msolve's `-P 1` at p = 2147483629 takes more than 1.2 GB on tiny systems (source: `swarm/M91/result.md`, observations)

- Observation: `-P 1` on systems with 1, 10 and 24 solutions at 2147483629 grew past the 1.17 GB cap within 1-2 s on
  both builds, while `-g 2` at the same prime needs 24 MB (`swarm/M91/runs/measure_ws.txt` lines 38-39, 115-116,
  201-202; workstation, one run each).
- Why it matters: solve mode at a 31-bit prime cannot run in the shared workstation budget and is not in the suite;
  probably a table sized by the prime (not checked).
- State: unexplained.

### U34. At t = 3 on g0 = 6 everything special lies on 3 h0 a3v + 2 a2v^2 = 0 (source: `swarm/M86/result.md` Sec. 6)

- Source: M86 (Sec. 6, the reading) and its referee (the fibre components, exact over Q).
- Observation: at h0 = t = 3 (g0 = 2h0) the special objects of M83's units lie on a3v = -(2/9) a2v^2: the
  two-dimensional components of the fibre over Q of a3vwt (tau = yn2 = 0, 2 y2^2 + 9 = 0), utT (T = R = 0,
  9V + 2 = 0) and vtT (T = R = 0, 2 Up^2 + 9 = 0) (exact over Q, `swarm/M86/review/logs/ref_t3fib_*.txt`); the bad
  corner points of cut (V = -2/9) and cvt (Up^2 = -9/2) and the vertical torsion surface of nr3wt
  (y2^2 = -(9/2) y3) (mod 65521 and 65519, CLAIM). Z2's triple corner has V = -2/(3t) for every t, i.e.
  3 t a3v + 2 a2v^2 = 0 at one boundary point; at t = 3 the relation holds on surfaces. At t = 6 the bad point of cut
  is not on it (V = 16987 mod 65521, not -1/9).
- Why it matters: if the jump at g0 = 2h0 is one event (the relation with g0 in it), the plane program knows where
  to expect its special curve and what it looks like; it may also explain U31's other roles.
- State: explained by M98 (prior-art check, no lane; refereed: `swarm/M98/REVIEW.md` verdicts 1-6; 71ee0c04): the
  relation is the top form of chart N's row c4 on nr2 = 0 and contains no g0; g0 enters only through tau, in the
  second row c0 + g0 c4 = -4 h0 tau s1v a3v, which cuts the surface unless tau = 0 (exact over Q, two pipelines).
  Z2's triple corner lies on the curve Gamma (nr2 = s1v = 0 on the relation), boundary for every t. Not checked chart
  by chart: that each of M86's objects is a piece of the surface. Not to be carried over.

### U35. M63's l2 (on class 2), l3, l4 do not see the shear chain at stage 10 (source: `swarm/M94/result.md` Sec. 10 U-a)

- Observation: along E_T(R) half-arcs into the wall g = 0 the stage-9 jet escapes along k0 (order up to 2) and k1
  (order 1), order 3 on one arc (68342c39, b5b9aa4b), yet F1..F4 tend to finite limits on every class (numerical, arb,
  5 arcs and 17 class-1 half-arcs).
- Why it matters: a reason would make "F1..F4 are regular at the wall" a statement for the whole cover, the footing of
  I82.
- State: explained by M97 (`swarm/M97/result.md` Sec. 3; `swarm/M97/REVIEW.md` verdict 5; 13108f34, CLAIM: identities
  mod 65521 and 65519, re-derived at 65497): kappa_6 d_k(g) R = O(g^2) on every row l1..l4 read except x^3 z^3, where
  the first-order term is 400 g P3 with P3 a stage-5 row at g = 0, hence O(g) on the variety. Exact over Q since X45
  (13108f34, `swarm/X45/REVIEW.md` verdict 13). Settled: not to be carried over.

### U36. F5 has a simple pole exactly at the ends that are not (AX0) jets, also where the jet's pole has order 3 (source: `swarm/M94/result.md` Sec. 10 U-b)

- Observation: in the jet normalisation F5 ~ 1/g on class 2 (pole 2 of the jet) and on the one class-3 arc (pole 3),
  finite on class 1 (pole 1) (numerical, 3 + 2 arcs); with CORE10's factor this is core[17] -> non-zero on all 28
  class-2 half-arcs and O(g) on class 1 (the prior check's slopes). Hypothesis (M94): F5's residue is a non-zero
  multiple of the 15th (AX0) condition delta.
- Why it matters: it is the one place where stage 10 sees the wall at leading order; a formula for the residue would
  make the dichotomy of b5b9aa4b a statement about F5.
- State: answered numerically by M99 (prior-art check, no lane; refereed: `swarm/M99/REVIEW.md`; d6cc5cff): k0 is
  invisible to F5 at g = 0, the chain's first-order footprint on the read rows is x^3 y^2 z alone, and
  Res F5 = 2240 h s rho C = -2240 h s rho delta on class 2 (C = lim g^2 e7_1, delta normalised by lambda15 . w2 = 1,
  rho = lim (1/g) d_k(g) [x^3 y^2 z] Phi_6), F5 -> F5(y0) + 2240 h s rho c' on class 1 (two routes; 3e-11..4e-7 and
  4e-6..2e-5 after extrapolation). The why (one row) and rho's closed form, rho = 3600 P5 / kappa_6: M97 (13108f34,
  exact mod p); with them the edge reduces to Z_0 where rho != 0 as an implication (319e2825). Left open: {rho = 0}
  on class 2 and class 3, carried in I82 (b), (c). Settled as a ledger entry: not to be carried over.

### U37. v(y) -> 0 linearly in g on some class-2 ends, and q + 4hs small at both certified (AX0) jets (source: `swarm/M94/result.md` Sec. 10 U-c)

- Observation: on 75293- and 53478- v(y) tends to 0 like g, on 63876- and 38791+ not (numerical); at the two certified
  (AX0) stage-9 jets q + 4hs = 0.0117 and 0.0076, small against the jets' other entries (`swarm/M94/ax0cert_52560m.txt`,
  `swarm/M94/review/ref_ax0cert_50437p.txt`).
- Why it matters: probably nothing; if q + 4hs -> 0 at every (AX0) stage-9 jet, it would be a second equation of
  M48's exceptional curve (cheap to test at the next certified ends).
- State: **explained (numerical) for the (AX0) / class-1 part** by M103's prior-art check (`swarm/M103/PRIOR_ART.md`
  Answer item 3; `swarm/M103/REVIEW.md` verdicts 8-9). Along a class-1 arc S tends to S(y0 + t k1), t = -30
  c'/kappa_6, not to S(y0). So the candidate above fails at y0 itself, and the ends are of two kinds: (1, -1) in the
  kernel of that limit (52560-, 29225+; 0.0117 is an ordinary value), or y0 in V = {q + 4hs = 0} with v -> 0 like g
  (50437-, 73837-: M97's ~1e-5). "q + 4hs -> 0 at every (AX0) jet" is refuted (1e-5..0.34 at 14 certified jets). The
  class-2 part (v -> 0 like g on 75293-, 53478-) is untested but bears on no goal (F5's pole decides (i) there,
  d6cc5cff). Not to be carried over.

### U38. Stage 9 is square in both sectors, 5 = 5 even and 28 = 28 odd (source: `swarm/M96/result.md` Sec. 5, 7)

- Source: M96 and its referee (`swarm/M96/REVIEW.md` verdict 11); R10 U12 (M64's referee), merged into U2 in round 10.
- Observation: the four odd directions that enter no stage-9 condition (bcdabf6c, exact) are three level-8 ones
  killed by the top transfer and one harmonic level-7 one, the odd twin (2h+s) g(Re zeta^7) + s s(Im zeta^7) of the
  free direction X0 (its stage-8 column is zero and its stage-9 column z-free: exact, the referee's engine); the five
  free even directions are four level-8 ones and X0 (584ee5f0). So the odd system is effectively square (28 x 28), as
  the even core is (five equations in five unknowns). M96 reads both equalities as one fact: the non-symmetric
  stage-9 jets form a family of dimension 3, like the symmetric ones (heuristic).
- Why it matters: the square odd system is what makes the rigid layer of the Cramer rule exist; a reason for
  "dimension 3" would say why stage 9 is a finite cover and stage 10 the first excess (U2's first half). Nothing in
  (i) depends on it.
- State: explained by the count (M100's prior-art check, refereed): with the per-level kernels and per-stage
  conditions split by the half-turn and 5 + 4 free directions, the excess of each sector is a cubic in the stage, and
  both cubics vanish at stage 9 only. M96's "one fact" is the identity eps_e - eps_o = (L - 9)/2, which comes apart on
  g = 0. No index, variational or syzygy mechanism beyond the count (heuristic). f04ab334;
  `swarm/M100/PRIOR_ART.md` Sec. 2-3; `swarm/M100/REVIEW.md` verdicts 1-2. Explained as a count; not to be carried
  over.

### U39. E_T's ends on Gamma = {s = 0, q = 0} (source: `swarm/M101/PRIOR_ART.md` item 4, `swarm/M92/PRIOR_ART.md` Sec. 2)

- Source: M101's check and its referee (`swarm/M101/REVIEW.md` verdict 10).
- Observation: of 120 witness points of E_T over h = 1 followed to s = 0, 44 end on Gamma with q/s bounded, not in
  E_A (M92; numerical). Their limits have nr2 = 0 (q = 2 nr2). There the (ii-a) second target excludes a stage-10
  limit only if ni2 != 0; a limit with nr2 = ni2 = 0 is excluded by nothing known.
- Why it matters: it is the s-edge of I56. Ends in E_A are regular limits, where the first target at the limit
  decides (M101). The Gamma ends are the one part of that edge without an explanation: near s = 0 a near-failure of
  (i) could accumulate only there, or at an E_A end that fails the first target (heuristic).
- State: unexplained. A first test, if wanted: at the limits of M92's 44 Gamma ends, r(y) (= -2 ni2) and the orders
  in s of F1..F5 (hours, numerical).

### U40. rho takes nearly equal values at distinct certified (AX0) jets (source: `swarm/M97/result.md` Sec. 9 U-a)

- Observation: rho = 3600 P5 / kappa_6 is 41.3638 at the (AX0) jet ending 40863- ((h, s) = (0.801, -0.417)) and
  41.3619 at 73837- ((0.470, -0.306)), and -16.61, -16.46 at 29225+, 32123+, among 14 certified jets with rho from -262
  to 1618 (`swarm/M97/runs/ax0_qcheck.txt`; numerical, 8 digits).
- Why it matters: probably nothing (the pairs may lie on one real component where rho varies slowly); if rho is
  constant on a component, P5 - c kappa_6 is an equation of it, a hidden relation on the exceptional curve.
- State: unexplained. First test: follow the real (AX0) curve between the two jets by Newton in h (M94's ax0cert
  machinery) and watch rho (an hour, numerical).

### U41. Where the guard weight helps, and why lines prefer a heavier one than planes (source: `swarm/M104/result.md` Sec. 4-5)

- Observation (measured, single runs): a guard weight g > 1 cut F4's new elements and largest matrix on three planes
  and on the lines of four systems. On ET0's two lines it lost (on s = 2 with the same element and pair counts at g =
  1 and 2), and on M93's g0-edge line (1.2x, M105) although g = 4 shrank its largest matrix 7.6x in area, as much as
  on X43's vtT line, where g = 4 gained 2.1x: on M105's six line pairs the rounds grew 2.2-3.8x and the largest
  matrix shrank 3.8-114x at g = 4 whatever the CPU sign. The cost is not convex in g ((ii-a)'s lines: g = 2 worse
  than g = 1 and 4). (ii-a)'s lines ranked g = 8 ahead of g = 4 by 1.15-1.24x, while the plane ran 3.2x faster at
  g = 4 (same CPU model). On all three planes the best g tried was the median unknown weight at the scale; on 26
  Nov's lines the median missed in both directions (`swarm/M105/PRIOR_ART.md` Sec. 5). On (AX0)(i)'s model-J chart
  AN (M106, unknowns (3, 2, 4)) the lines (1 s) could not rank g = 4-16, while the generic plane ran 3.8x faster at
  g = 16 than at g = 4, and only g = 16 fit the volume in 4.8 GB (g = 8, 32 did not): here the heaviest weight tried
  that fit was best, and the median (3) was 10x slower than g = 8 on the plane s = 1 (`swarm/M106/REVIEW.md` verdict
  9). Also: (ii-a)'s final descent has 3996 single-element rounds
  at g = 2 and 4 on both lines, the point count of V9 cap {c15 = 0} over l1 (M61); not checked.
- Why it matters: a rule that predicts g would replace the two-weight plane runs of K70; ET0 is the case to explain.
- State: unexplained. Low priority: two plane twins cost less than the analysis. Not to be carried over unless a
  run's weight choice comes to depend on it.

### U42. The third parameter direction cost 5x more than the second (source: `swarm/M88/result.md` Sec. 3, 8)

- Observation (measured, one run each): on (i)'s stage-11 core, line -> plane cost 60-90x in time and 20-40x in
  memory, plane -> volume about 410x and 50x on the same build (about 1000x across builds). On (ii-a)'s chart AN the
  second direction already cost 580-700x. On (AX0)(i)'s model-J chart AN (M106, weighted (3, 2, 4) g16, one
  workstation) line -> generic plane cost about 35x in wall time and plane -> volume 21x in CPU, 10x each in memory:
  there the third direction cost less than the second, and 20-50x less than M88's, so the factors depend on the
  system (`swarm/M106/REVIEW.md` verdict 9, Errors 1).
- Why it matters: it is the only data for pricing a fourth direction ((AX_p), I93); a rule (e.g. the volume's F4
  degree 28 against the plane's 19-21) would turn M88's heuristic 230-460 days into an estimate.
- State: unexplained. Not to be carried over unless a four-parameter run is planned.

### U43. ET0's e3_3-pivots are exactly 24 e3_3 - 1, 32 e3_3 - 1 and 280 e3_3 - 11 (source: `swarm/M88/result.md` Sec. 7, 8)

- Observation (exact): in M70's odd core at h = 0 five kernel coordinates have pivots c g^a s^b (24 e3_3 - 1) or
  (32 e3_3 - 1) (rows 1, 3, 5, 8, 10), row 6 has 280 e3_3 - 11, and row 0's w0 coefficient is
  c s (g s + 4 s^2 + 4 e3_3).
- Also in model J's (AX0) (X47, exact): in the native h = 0 elimination the pivots of k4v4, k5v4, k6v5 carry
  32 k3v3 - 1 and that of k4v1 (24 k3v3 - 1)(32 k3v3 - 1); on the h-edge row 7's w-derivative is
  k3v3 (24 k3v3 - 1)(32 k3v3 - 1) s^4/16, and these two values are the walls of the lift (`swarm/X47/theorem.md`).
- Why it matters: these values split ET0 into cheap charts (M88); a reason might give the same split on other strata.
- State: unexplained. Not to be carried over (understanding only; no decision depends on it).
