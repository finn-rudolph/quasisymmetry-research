Last updated 2026-12-02 21:35 by the record drafter of round 14 (Claude Opus 5.5)

# Round 14: what we understand now

Round 14, from the last merge ed99654 (1 Dec 22:33) to 349e831 (2 Dec 21:14); lanes in `rounds/R14/LANES.md`, also
the reviews of X64, X65, M127 and M123's CONES addendum (88a1b9d). Grades come from the reviews: "M132 v2b" is
verdict 2b of `swarm/M132/REVIEW.md`, "M132 add." its second referee's addendum, "Job S" `swarm/M128/REVIEW_JOBS.md`,
"comp." `swarm/ORCH/review_R14_composed_claim.md`; a "first test" (`BRIEF_NOTES.md` of a lane not launched) is graded
in that lane's `REVIEW.md`. Fact IDs include the merge's new facts. Not used as results: the strategy panel, M132's
cluster answers after its review, CERT21F (running). This record's review: `RESULTS_REVIEW.md`.

**In one paragraph.** The user's test (`critic.md`: "suppose it succeeds; where could a counterexample still live?")
proved right on the first problem it met. Job S found only Killing points at one random symmetric constant point; a
census with all constants and W free then found, at special constants, a real, elliptic, stellarator-symmetric,
non-Killing solution P* of levels <= 4 [42a45e8c], so (R4) [da2ce361] as posed is false. P* is a truncation artefact: at
level 5 a helical axis, and more generally constant curvature, forces Killing. The geometric route's finite target is
now (R5) [4033d044], equivalent to "curvature is constant along every level-5 solution", and (N) gained a new part on
the way (Sec. 1.1). Closure in R^3 is a weak lever at level 4 (Sec. 1.2). On the jet route (N_sigma) holds at CLAIM for
every field; CERT21D's slowness was a performance bug, now fixed, and its continuation CERT21F runs, while for (i)
exactly the dense method fits a 1.5 TB node only if the universal degree is 36; 39 is expected (heuristic; Sec. 1.3).
Theorem A_p is ACCEPTED, and X72 brought a new analytic mechanism (Sec. 1.4).

## 1. What changed in the picture

### 1.1 From (R4) to (R5): level 4 is not rigid, level 5 may be

- **The exceptional set Job S could not see.** Job S (proposed by X64's referee; reduction ACCEPTED, M128 v1-3
  [fa5003f0]) found ALL KILLING at one constant point, two primes (CLAIM, a detector result), as M128's referee had
  predicted: it is blind by design to rigid non-Killing solutions at special constants. M132's brief writer ran the
  census with the symmetric constants and W free (fable's P2), found a candidate mod 13 in minutes, and M132 made it
  exact: P* lies over Q(sqrt D), is real with h_F = -0.2805, W != 0, Q != 0 (M132 v1, ACCEPTED, by an independent
  derivation); its axis is a helix, its data blow up at s = 2.97, and the loop identity excludes closure (v4-5). At
  all constants the non-Killing helical-axis solutions are exactly P*, its Galois conjugate and their sign images
  (v2, ACCEPTED [828a3af9]). P* sits at codimension 5 in constant space, invisible to ladder rungs below 5 (v9).
- **Level 5 kills it.** P* has no level-5 extension (v2b, ACCEPTED, three engines). Stronger: every germ with a
  helical axis and W != 0 that satisfies the level-5 W-equation is Killing, at all constants: an x^7 coefficient of
  that equation is the number 5760 (M132 add., exact, two engines). At levels <= 5, a solution is therefore Killing
  iff its axis is helical.
- **X73 at all constants.** On M126's chart (K Kbar Q Qbar w_0 != 0) where D(g/K) D(gbar/Kbar) != 0, the five level-5
  constants are rational functions of the state, and along an orbit there levels <= 5 hold iff w_0, Xi_4, M, L are
  constant; every moving real orbit has a subarc there (v1-2 [d5aef20e]). Constant curvature forces Killing at level 5
  (v5 [90f798f4]; it contains M132's helical statement), and so does Q = Qbar = 0 on an arc (v6 [8af2d63b]): all three
  ACCEPTED. Orbits that meet the complement of E_6 are algebraic, the upper constants lie in a set of dimension <= 4
  (v3-4 [145cd31a]), and the zeros and poles of curvature obey a table (v7 [58f63063]): in outline. The referee's
  corollary (ACCEPTED [9a2c8571]) is a new part of (N) [2f15dd88] and (N_sigma) [7f470209]: no pair with W != 0 has an
  axis of constant curvature on an arc.
- **Wrong or overstated.** Wrong: (R4) as posed, and with it the target of the dropped X68 (X68 v6); M132's "the route
  needs (R4_sigma^hel), not level 5" (M132 Errors 1). Overstated: X73's headline "confined to an explicit proper
  algebraic locus", true but weak: {D Xi_4 = 0} already gives that (X73 Errors 1).

### 1.2 Closure in R^3 (X67, X65)

- **X67.** Closed, embedded, elliptic axes (W_0 = 6, h_F = -3/4, many field periods) carry actual vacuum potentials
  through level 3 and both W-equations of level 4, with Xi_4 nonconstant (v1, ACCEPTED [4f93b5f8]). Such axes can
  also meet the mean, the reality bound and one set of six closure functionals (v2, in outline [9ca6d183]). The
  closure differential has rank six (v3), and astra's projection P.T = A is not a first-power consequence of level 4
  (v4-5 [4334e3e6]), both ACCEPTED.
  - So a proof of (N) through level 4 must use (III), Xi_4 = h_FFF, pointwise. Closure costs two scalar conditions
    per field period, so through level 4, (N) is essentially (R4) on periodic orbits ("What it answers").
  - Wrong: opus's expectation that such a negative would mean "level 4 cannot prove (N); stop (R4)" (X67, Important).
- **X65** (refereed 1 Dec 22:42). The planar closure-moment test gives bound-free (N) neighbourhoods of every
  noncircular planar curve that passes it, the first for planar axes; the example curve's neighbourhood contains
  stellarator-symmetric nonplanar axes (v4); v2-4 ACCEPTED [a136e2f9]. Positivity enters only through the mean of the
  level-2 Riccati equation. A positive-definite tube with Ric(B,B) = 0 and h_F < 0 exists (v7, ACCEPTED [3ce08a68]):
  scalar Bochner and quotient maximum principles cannot prove (N) without curvature beyond Ric(B,B).

### 1.3 The jet route: CLAIM everywhere; exact (ii-a) under way, exact (i) hangs on a degree

- **(N_sigma) holds at CLAIM for every field, with no exceptional set** (comp. v1-4): (i) at stage 11 on all of
  g0 s0 != 0, mod 65521 and 65519 [0ff527cf, d8c90967]; (ii-a) at stage 17, mod one prime (2147483647) [7be14893];
  the rest exact; each part at its own stage (X40 v13). Exactly, (N_sigma) holds today for every field whose crossing
  data avoid a set S0 of dimension <= 2. The R13 record omitted the stage-11 coverage (comp. v5).
- **CERT21D and M135.** CERT21D timed out after 48 h at 1000 lifting steps, 26-255 s per step against an estimate of
  1.5-3 s (`JOBS.md`, OUT 12-02 20:05). The cause was engineering: an OpenMP region per row, about 424000 per step, each
  waking 31 threads under `OMP_WAIT_POLICY=PASSIVE` (M135 R1, ACCEPTED on the measured node, in outline on CERT21D's).
  M135's blocked sweeps give bit-identical digits (R2, ACCEPTED, exact) at 1.27-1.74 s per step (R4). CERT21F continues
  from the checkpoint (31411073; NOTE 21:10: about 1.87 s per step); 22000-57000 steps, likely 45000-53000 (M135 R5,
  heuristic, the referee's range; M135's own 31000-51000 lies inside), 16-32 h (R6, CLAIM). Each step and the
  certificate are checked exactly (M135 review, top).
- **M127** answers R13 observation 2: the gradings differ; M123's weights are those of a family of scalings (mu^2 x,
  mu^beta y, mu^(beta+1) z), a reading that is heuristic and not unique (M127 v2). Beta = 0 is not cheaper; beta = 1
  promised a smaller block (heuristic; Short answer), but not overall (M135 R7, heuristic).
- **(i) exactly.** The universal degree at stage 11 is at least the line degree 36 (X69 v2-3, ACCEPTED, exact mod
  65521), about 39 by M120's gap of 3 (v7, heuristic). M120's dense block is at most 1.37 TB at D = 36, 2.15 TB at 37,
  5.05 TB at 39 (v6, corrected), so the no-go for the dense certificate rests on the expected degree >= 37 (v8).
- **Nine planes** at stage 10 give a unit ideal mod 65519 and 65521 (CLAIM, relative to M119's presentation; M123
  addendum [997e8979]). cone_M60 ran out of memory; no resubmission.

### 1.4 Pressure and the analytic side (M134, X72; first tests)

- **Theorem A_p [190c9e49] is ACCEPTED** (M134 v13). M35 Prop. 1 needs P(psi) not identically 0 near I, or
  div u = 0 (v1, Errors); the referee closed the gap in the q_n pivot (v4). Q4's elliptic case with C(p_axis) != 0 is
  now an ACCEPTED reduction to (AX_p) [5120c321], which has CLAIM evidence on slices only; a full-domain run is beyond
  the cluster (M133 v3, heuristic). With pressure, level 4 is the first overdetermined level, with the vacuum
  separants (X71 v2, v4), and not rigid: M23's families pass it and die at level 6 [1c5c866f] (v7, ACCEPTED).
- **X72** (independent, without the graph): vacuum neighbourhood rigidity near every solid torus of revolution, QS on
  one flux-torus collar, C^80 (v1, in outline [3a5d9eb7]), by a new mechanism, a superlinear bound closed by
  interpolation, past M126's loss of compactness. ACCEPTED: under the finite two-term condition |B| is constant along a
  regular closed axis for any flux function C (v5 [950a3d5f], strengthening [7a162f01]); J.B = 0 excludes nested regular
  pressure tori about a closed curve, without QS (v6 [de2cb6c8]; the regular-axis part of Q9 [06d4c149]); Landreman's,
  Issan et al.'s and Sengupta et al.'s families are excluded exactly (v15-16, ACCEPTED). GLT's straight seed is weakly
  QS with a non-Killing generator. GLT's bent branch fails the two-term form for large N (in outline), and its (W) is
  open (X72 open question 5). With pressure, results only near the degenerate toroidal vacuum (v3-4, in outline
  [fff33442, 89b7aa3e]).
- **First tests.** At Solov'ev c = 2, X18's stage-L nullity is 5L + 13 at all 74 tested points, off X18's (H) too
  (X74 v1, ACCEPTED, exact; rigidity there in outline, v2): no resonant divisors enter, and the smooth neighbourhood
  theorem reduces to a certificate (v4, CLAIM). Astra's foliation dichotomy recognises C6 Lemma 2's class and
  reformulates the rest (X70 v6, ACCEPTED).

## 2. What the theorems still need

| Theorem | Open input | State after R14 | Where it lives |
|---|---|---|---|
| 1 [c288533e] | (ii-a) first target [97361f4f] | stage 17 mod one prime [7be14893] (CLAIM); CERT21F running | CERT21F's result, its cluster check and `refcheck.py` (M135 Next steps 1); then [7be14893] proved |
| 1 | (i) [f785685f] | stage 11 mod two primes on g0 s0 != 0 (CLAIM); exact on lines and points; 9 stage-10 planes [997e8979] (CLAIM) | exact over Q on S = pi(E_T(R)) ∩ Z(R) ∩ D_ell: a generic-plane probe at D = 36-37 after CERT21F decides the dense route (X69 Alternative route); else new tooling, a reason for the gap of 3, or M93's lift |
| A_p [190c9e49], ACCEPTED | (AX_p) [5120c321] | slices only (CLAIM) | symmetric pressure census at level 4 with a level-5 filter (M133 Alternative route, with its corrections); M134 O1 |
| A0 [881d8f5d] | (AX0)(i) on D(h, s) = 0 | unchanged | `rounds/R11/RESULTS.md` Sec. 1.3 |
| (N) [2f15dd88], (N_sigma) [7f470209] | (R5) [4033d044], replacing (R4) [da2ce361]; (R4^hel) [85a384b9] at level 4 | Killing at level 5: constant curvature (X73 v5), helical axis (M132 add.), Q = Qbar = 0 (X73 v6) | non-constant curvature: orbits in E_6, algebraic orbits obeying the curvature table (X73 "What it answers", open questions, Next steps 1-2); (R5_sigma) by a census with the level-5 W-equation as filter (M132 Next steps 3) |
| (N): neighbourhoods | thin tubes [9ff16166]; the field topology [f9b10ec8]; rank-loss planar axes [b8ef555f] | new: planar moment test [a136e2f9]; tori of revolution, flux-torus topology [3a5d9eb7] (in outline) | X72 open questions 1-2, Next steps 3 (a write-up to ACCEPTED) |
| Q9 [06d4c149], Q6 [f67de93b] | non-generic cases; tokamaks with poloidal field [0b1d2410] | J.B = 0 with a regular axis closed [de2cb6c8] | null axis, constant p (X72, Relation 5); exceptional tokamaks and the Solov'ev certificate (X74 Alternative route) |

## 3. Observations across lanes

1. **The critic's exceptional set was real and isolated.** Sampling missed it: Job S at one constant point, rung 1 over
   a line (M132 v9), and X64's level-4 constant-curvature theorem at M126's control data (X64 v8 [eb8bf9bd]), which
   fails at P*'s constants (a helix). The statements at all constants came from leading parts free of the constants: a
   number at a pole (5760, M132 add.), or a state scaling that removes the lower constants (X73 v4-5, Tools). Sampling
   only detects.
2. **Why does level 5 rigidify, and why does pressure need level 6?** (Unexplained.) On the helical family level 4 is
   a square system with sporadic solutions (M132 v2b); the leading Laurent coefficient at the Riccati pole depends on
   the constants at level 4 and is a number at level 5 (M132 add., "Meaning"). X73's referee expects every level
   n >= 5 to add rational first integrals, which would explain M126 Remark 5.2 (X73 Tools; unproved for n > 5). With
   pressure, M23's families pass level 4 and die at level 6; about one profile constant enters per level (X71 v3,
   heuristic).
3. **Algebraic orbits are the missing piece; level 5 supplies them in part.** At level 4 an argument at infinity
   constrains only algebraic orbits, and nothing makes level-4 orbits algebraic (X68 v2, v5); P*'s orbit has an end, so
   no such argument is uniform in the constants (v6). At level 5 seven rational first integrals make every orbit meeting
   the complement of E_6 algebraic (X73 v3, in outline); places at infinity then decide constant curvature (v5) and
   constrain curvature poles (v7). The same tool closed X62's sector and the helical family (X62 REVIEW, Tools; M132
   add., "Meaning"). Left: E_6, expected empty by a count (X73 open question 1).
4. **Helices are where level 4 fails and closure is cheap.** Killing axes are helices (M126 Cor. 3.1); P*'s axis is a
   helix; X67's closed axes bifurcate from spatially resonant helical equilibria (v1, Tools). X67's open regime,
   non-Killing periodic orbits near those helices (open question 1), would need nonconstant curvature at level 5
   (X73 v5): it lies in (R5)'s open case.
5. **Closure says least on field-period shapes.** X65's moment test loses rank on every curve with a rotational
   symmetry of order >= 2 and on curves of constant width (X65 Summary); on C_N-symmetric curves X67's six closure
   rows reduce to two scalars that the amplitude can tune (X67 Tools). These are the shapes stellarator designs use.
6. **The whole is expensive, slices are cheap.** (Unexplained.) A hyperplane slice of V_sigma(12) is `[1]` in 0.8 s and
   0.23 GB (M128 v6). The whole system was killed at the workstation's 5 GB and took 3.7-5.5 min and 12-13 GB on 32
   cluster cores (Job S, Errors 4). X64's slices with 4, 5, 6 free coordinates take 0.1 s, 5 min, and more than 5 GB
   (estimated 0.1-1+ TB; X64 Summary); the gap of 3 between line and universal degree recurs (M127 v7; X69 v7), and at
   stage 11 it alone decides whether the dense certificate fits (X69 v8). This continues R13's observation 1; CERT21D's
   slowness, by contrast, is explained (M135 R1).
7. **Q = 0 is the recurring chart boundary.** The census charts need Q != 0 at a symmetry point (M128 open question 4;
   M132 v11, not closed); at level 4 the surviving ends at infinity lie at complex zeros of Q or Qbar (X68 v4); X73
   settles Q = Qbar = 0 on an arc (v6) but not one-sided complex Q = 0 (open question 4). With pressure the reduced
   flow is singular on the zero-quadrupole set, which is where M23's non-Killing class lies (X71 review, Errors;
   M133 review, Alternative route).

## 4. Also in this round

- **Process.** The panel (astra, fable, opus; not lanes, no referee) answered `critic.md`. M129-M131 and X66 were
  dropped after 2 min. X68-X71, M133 and X74 stopped on their first tests; a batched referee reproduced all six, and
  every drop stands. From the panel came X67, M132 and M134; X72 was the user's question, X73 M132's referees' proposal,
  M135 the user's answer to CERT21D's timeout.
- **Carried into R15.** M132 is paused with 2 h 07 left; its later census and rung-2 answers (`JOBS.md` OUT rows
  16:42-20:04) await a referee. CERT21F's result, with the three hazards its referee names (M135 review, top).
- **Notes from the reviews.** `rules/CLUSTER.md`'s calibration rule has no case for parameter-free systems (M128,
  Important). `OMP_WAIT_POLICY=PASSIVE` slows OpenMP code with many short regions 5-50x (M135 R8). `.gitignore`
  hides cited evidence (`*.out`, `*.log`; M132 Errors 3). `reports/guide.tex`'s Theorem 1 status is stale (comp.).
