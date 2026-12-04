Last updated 2026-12-03 21:21 by the record drafter of round 15 (Claude Opus 5.5), with the corrections of
`RESULTS_REVIEW.md`

# Round 15: what we understand now

Round 15, from the last merge 79a77b6 (2 Dec 21:33) to 2471fef (3 Dec 20:38); lanes in `rounds/R15/LANES.md`, also
M132's third referee and M120's cluster-result addendum (CERT21F). Grades come from the reviews: "X79 v5" is verdict
(item) 5 of `swarm/X79/REVIEW.md`, "M132 v12" a verdict of its third referee's addendum, "X78 C2" a verdict of X78's
addendum, "M120 add." the addendum 2026-12-03 of `swarm/M120/REVIEW.md`. Fact ids include the new facts of this
round's merge. Quoted but not graded: M138 (paused, no review: the lane's own measurements) and cluster answers after
their lane's review (M132/C53t, M136/ST2). This record's review: `RESULTS_REVIEW.md`.

**In one paragraph.** The round's aim was to close (R5) [4033d044], non-constant curvature at level 5. It closed the
algebraic half at full grade and reduced the rest. No algebraic non-Killing level-5 orbit with w_0 != 0 exists, at any
constants, for real data (over C where k = K Kb is not identically 0) (X75 v1 with M137, ACCEPTED; [c398917b]). A real
counterexample to (R5), the level-5 route to (N), must have a transcendental orbit closure of dimension 2-3 in E_6
(CLAIM bounds). At one random profile such closures are excluded up to exceptional sample points (X78 C2, CLAIM): what
is left is uniformity in the constants, P*'s lesson at level 4 again (Sec. 1.1). The stellarator-symmetric (R5_sigma)
splits by the order of stationarity of the slope at the symmetry point: where the slope is stationary to order >= 2 it
is Killing, where it is stationary to order exactly 1 the level-5 set is finite, and the generic stratum is open above
rung 2 (M136, CLAIM; Sec. 1.2; [e4580e3d]). Off the aim, CERT21F made (AX)(ii-a) exact: Theorem 1's container form is
unconditional, and (AX)(i) on pi(E_T(R)) ∩ D_ell is the jet route's only non-exact input (Sec. 1.3). For flat
full-profile equilibria with F != 0 and |B| nonconstant on a dense set of tori, Killing reduces to one scalar, area
preservation on flux tori (X77 v2, Sec. 1.4). The exceptional-tokamak question became exact, and its brief's premise
false (X79, Sec. 1.5).

## 1. What changed in the picture

### 1.1 (R5): the algebraic half closed, the transcendental half reduced to exceptional constants

- **Algebraic orbits, all constants: ACCEPTED.** A nonconstant rational curvature k has a pole. X75 excluded each of
  X73's three pole types at level 5; [90f798f4] then gives Killing, and zeros of k need no analysis (X75 v1-6). Its
  referee graded it in outline only for its inputs. M137 recomputed both inputs (X73's pole table, X75's h_F = 0
  classification with its boundary strata) in its own parametric faces engine; its referee checked the faces of all
  506 strata in a third engine and re-decided each in Singular (M137 v1-3). So [58f63063] and algebraic (R5) are
  ACCEPTED ([c398917b]; item (b) of [4033d044] settled).
- **Transcendental orbits.** What remains on the guarded chart is (T) [a6f912ca] (`swarm/X78/BRIEF.md`).
  - A counterexample's closure S lies in E_6 [145cd31a], with 2 <= dim S <= 3, every divisor over k = infinity
    invariant, upper values of dimension <= 1 (X75 v9, CLAIM; [29f45d4d] (a)). No trajectory approaches the principal
    balance (v8, CLAIM).
  - X78: X75's zero-sum family dies (constant centre residue at logarithmically regular polar primes with bounded
    quadrupoles, v3, ACCEPTED; [a5f03b8f]). Threefolds dominate the positions, with degree <= 17 and p >= 1 at generic
    polar primes (v1, v2, v4, in outline on X75's CLAIM inputs). At a generic position prime of a dominant threefold a
    bounded centre at p = 1 is excluded (C7); at a logarithmically regular polar prime with h_F != 0 a stationary
    centre is excluded (C8) (both CLAIM; computations reproduced in the referee's engines; [29f45d4d] (b), (c)).
- **Generic constants are not where the difficulty is.** At one random profile, mod two primes, the level-5 invariant
  equations (G, D^k Xi_4 for k <= 8) have no common zero on two five-dimensional sections, also at the profile with
  omega_G = l_FG = 0 (as at P*), the other five constants unchanged (X78 C2, CLAIM). Threefold closures at that profile
  are excluded up to probability 4.2e-9 at p = 2013265921 (C6, in outline as a probability; CLAIM for characteristic
  0). The exceptional profiles form a proper closed set, not yet located (X78 add., What it answers).
- **Level 6.** Its rows are exact by an independent engine (X78 add., The level-six rows; [195cd454]). Psi != 0 on V(G)
  (C4, in outline); the full level-6 first-derivative locus is empty on one section (C1, CLAIM; [051b4d93]).
- **Wrong or overstated.**
  - Expected: level 6 as the missing filter. At generic constants the level-5 Lie towers already empty the sections,
    on one of them the level-4 Xi_4 tower alone; X78 filed these tests under level 6 (C2; X78 add., Errors).
  - The count behind [4033d044] (a), "is dim {D Phi = 0} = 1?": not at level 5, where V(G) has three-dimensional
    components at the sampled profiles (C4); the count becomes favourable only with level 6 (X78 add., Relation;
    [051b4d93]).
  - X75's "exact over the indicated fields" includes lengths transferred from finite primes (X75 Errors).

### 1.2 (R5_sigma): strata by the slope at the symmetry point (M136, M132)

- **The brief's input was degenerate.** {KC1 = E1 = 0} lies in every V(W_2, ..., W_n), so a non-unit answer from the
  W_n means nothing; every [1] from them stands (M136 v1, ACCEPTED).
- **The replacement.** Four strata S_j: D a = ... = D^(j-1) a = 0 != D^j a for the slope a = g/K at the symmetry point
  (stationary to order exactly j - 1; [e4580e3d]) (v2 ACCEPTED; v3 ACCEPTED for j = 1, 2, in outline for 3, 4); it
  refines X73's rank formula [d5aef20e]. All CLAIM, two primes:
  - slope stationary to order >= 2 (S3, S4): Killing at all symmetric constants (v4-5);
  - S2: V5 meets it in a finite set (v6; [e4580e3d] (iii); emptiness open, [7e390078]), not in "isolated points of
    V5" as the lane wrote (Errors 1); its top ST2 ran out of memory on a 380G job (peak 398 GB) at 65521 after the
    review (JOBS 18:37) and runs at 65537;
  - S1, the generic stratum: no non-Killing component whose constant image has codimension <= 2 (v7); its top ran out
    of memory on a 380G job, peak 398 GB (ST1); S1R3 runs.
- **M132's cluster results** (v12-14). Census at p = 13, 17, 29, 37, 41 (both charts) and 53, 61 (k = 1 chart): every
  non-Killing survivor is a reduction of P* (v7, v12, CLAIM per prime); rung 2 at two primes (CLAIM); rung 3 about
  20 TB (heuristic). A level-5 solution is a level-4 one, so an (R5_sigma) census at these primes is already answered
  (M132 add. 3, What it answers). C53t has since given the two predicted survivors (JOBS 15:01, unrefereed).

### 1.3 The jet route: (ii-a) exact, (i) alone (M120 add., M138)

- **CERT21F.** kappa^2 g^17 r2 lies in the kappa-homogenised ideal of the 47 selected stage-17 equations (degree 21);
  two exact checkers passed. Theorem B is ACCEPTED (exact, computer-assisted).
  - [7be14893] and [97361f4f] proved, [30948700] unconditional, [4fdfb117] implied. (AX) [71997388] misses only (i)
    [f785685f]; (i) on pi(E_T(R)) ∩ D_ell is the only non-exact finite input of (N_sigma)'s jet route (M120 add., What
    it means). ILINE6 ACCEPTED, weaker than [5be0037f].
  - 24500 lifting steps (the last 23500 in CERT21F's 14 h 17): R14's "likely 45000-53000" (M135 R5, heuristic, from
    lines) was about twice the real number (M120 add., What it means 4).
- **M138** (paused, unrefereed; mod 65521). The dense route on M60's three-parameter core, which needed universal
  degree 36 (X69 v8), is a no-go: no pure form on the generic plane through degree 37, and a second engine (elimination
  on a generic affine line) gives at least 37. The h0 = 0 core, which that core cannot reach, exists exactly over Q and
  has line degree 30 on two lines (one by two engines); HPROBESEQ decides it. M120's referee proposes pricing a
  universal (i) identity in M112's presentation, whose lines need degree 18-20 (M120 add., Next steps 4).

### 1.4 The bundle form and pressure (X76, X77)

- **X76** (the user's question; independent, no graph). The quotient by u makes sense after period normalisation,
  K = (T/2 pi) u: an annulus on a shell, a disk at a nondegenerate elliptic axis (v1-3). New, all ACCEPTED: an axis
  dichotomy for a C^1 (W) generator, so the axis curvature of every (N)-pair vanishes nowhere (v3-4; [d062b43e]);
  identity (5), which fixes u's period by the profiles (v7; [cd3e43ce]); Landreman's sheared family and the
  complex-phase family of Issan et al. have no (W) generator C^1 to the axis (v5; an entry on [2e5d241d]); the bundle
  form, planar data and a fibre-periodic metric whose only fibre dependence is the conformal class on ker B^flat (v8-9;
  [bfb4fc4c]). The rest is known in substance (X76 REVIEW, Summary; Relation to the graph). It led the user to restate
  the goal (131e2f4): u = p'(psi) K is non-Killing where p'' != 0, so the question is whether u is ever not a flux
  function times a Killing field.
- **X77** (X76's fibre-loop question, widened by the user).
  - On tori with F != 0 and |B| nonconstant: if the circle action preserves the area of every flux torus, the two
    flux-normal Codazzi equations force K Killing (v1, ACCEPTED, new; [6628b8e7]). For a Euclidean full-profile
    equilibrium with F != 0 and |B| nonconstant on a dense set of tori: K Killing iff K(|K|^2) = 0 iff (P' != 0) |J|
    is constant along K-orbits (v2, ACCEPTED). Each component alone fails, and the pair without the area hypothesis
    (v3-4).
  - With area preservation, one meridional component suffices on an analytic filled tube with a nongeodesic elliptic
    core and F != 0 on it (v5, in outline; [6bac4c5a]); analyticity is needed (v8).
  - No curvature-only forcing subsystem was found: {Ric(B, B), R}, C and D alone have curved non-Killing models
    (v9-11; [3533ee53]), and five suitable components already give full flatness (v12-14; [8c538d6a]). (N) and (AX_p)
    do not move; in vacuum the area route is (N) itself (X77, What it answers). Open: [5c4e1065], and the other half of
    the strain [2f603818].

### 1.5 Exceptional tokamaks (X79)

- **Open, now exact.** Whether class T contains an exceptional tokamak is open [cb872ec6]. X18's criterion is a
  statement on strain jets V(B) (v1, in outline; [96de3ac4]); V(B) has finite type at ordinary centres (v2, ACCEPTED;
  [936d52e4]); the shear is nonzero by order 4 at the axis (v3, ACCEPTED; [aa8cff2d]). Hence E_all = E_15, and a member
  is exceptional iff it carries an actual non-Killing V(B) germ (v4, in outline; [54ffed61]).
- **Wrong.** The brief's premise that the stage-9 axis rank drops only on the round stratum: regular off-round members
  with axis rank 672 exist (v5, ACCEPTED, exact for (1, 2); [deae1a77]). A family defeats any finite sampling (v12: the
  rational example ACCEPTED, exact; the construction in outline; [464b3852]). Overstated: `result_1.md` l. 10 and
  l. 30, `result.md` l. 3, and the "written proof" of `axis/reduction.md` l. 3 and `axis/design.md` l. 3 (X79 Errors).
- **New.** Every positive Solov'ev tokamak is regular (v9, ACCEPTED, exact; [b7775a90]), so X25/X26's finite-jet
  neighbourhood theorem covers the family; [fc7022a9] is out of date (superseded by [95164b5b]). Angular sectors cut
  (v14; TSC, JTR, ROR two-prime CLAIM; [6d396765]); SHU1/2 no answer at 348 GB. Also: the two-row axis test
  [0f918f54], excess nullity at round axes [d458f1f4], axis germs [8e514852].

## 2. What the theorems still need

| Theorem | Open input | State after R15 | Where it lives |
|---|---|---|---|
| 1 [c288533e], container form [30948700] | (i) [f785685f], only on pi(E_T(R)) ∩ D_ell | (ii-a) proved [7be14893], [97361f4f]; [30948700] unconditional (M120 add.); (i) at stage 11 mod two primes (CLAIM), exact on lines | M138 (paused; HPROBESEQ, PLANESEQ resubmitted), `swarm/M138/result.md`; M112's presentation (M120 add., Next steps 4) |
| (N_sigma) [7f470209] | (i) as above; or (R5_sigma) | (i) the only non-exact jet input; (R5_sigma): S3, S4 Killing, S2 finite, S1 open at codimension >= 3 (M136, CLAIM) | M136 REVIEW Next steps 1-5; ST2 (65537), S1R3 running; LANES Next lanes "(R5_sigma)" |
| (N) [2f15dd88] | (R5) [4033d044] | (b) settled, ACCEPTED [c398917b]; (a) = (T) [a6f912ca]: generic-constant evidence (X78 C2, C6); (c) untouched | (T): X78 add., open questions 1-6, Next steps 1-4 (exceptional constants: open question 3, Next steps 2); polar points: X75 Next steps 4, M137 Next steps 2; (c): X75 open question 3 |
| A_p [190c9e49], ACCEPTED | (AX_p) [5120c321] | unchanged; on regular Euclidean shells with F != 0 and |B| nonconstant on a dense set of tori, A_p's conclusion is equivalent to the area condition K(|K|^2) = 0 (X77 v2; [6628b8e7]; open: [5c4e1065]) | X77 open question 1, Next steps 1-2; the symmetric pressure census (LANES Next lanes); a(p) against X76's identity (5) (X76 Next steps) |
| Q6 [f67de93b], tokamak item | exceptional members of T [cb872ec6] | exceptional iff a non-Killing V(B) germ, stage 15 enough (X79 v4; [54ffed61]); Solov'ev regular (v9; [b7775a90]) | X79 open questions 1-5 ([c3599c9c]), Next steps 1-3; straight-isotropic subfamily CLAIM (v8, v10; [5362666b]) |
| neighbourhoods | [0b1d2410] | every positive Solov'ev tokamak covered (X79 v9; [b7775a90]) | [95164b5b] supersedes [fc7022a9]; X72 open questions |
| A0 [881d8f5d] | (AX0)(i) on D(h, s) = 0 | unchanged | `rounds/R11/RESULTS.md` Sec. 1.3 |

## 3. Observations across lanes

1. **Each route reduced Killing to one scalar, and closed the case where it is stationary (for k also every algebraic
   orbit, X75).** (Unexplained.) The scalars: the curvature k (X73 [90f798f4]; (R5) iff k constant), the slope a at a
   symmetry point (M136 S3, S4), and |K|^2 along K-orbits on flat shells (X77 v2); X78 excludes stationary centres at
   logarithmically regular polar primes with h_F != 0 (C8, CLAIM). The open case is the moving one each time: varying
   k on transcendental orbits, S1 with Da != 0, the area condition, the varying-centre wall (X78 add., open question
   5). M136's open question 3, a pointwise lemma of X73's stationary-slope type, might link the first two.
2. **Generic constants are cheap; uniformity is the work, and samples miss the special data.**
   - Sampled sections answer in a minute (X78 C2). The top or universal systems of the open cases ended at memory caps
     without an answer: ST1, ST2 (out of memory on 380G jobs, peak 398 GB each), SHU1/2 (348 GB); M132's rung 3 needs
     about 20 TB (v14, heuristic), M138's universal block at least 2.5 TB (unrefereed).
   - The statements at all constants came from leading parts with the constants symbolic or absent: X75's pole
     exclusions, M137's faces, X78's residue argument, X79's symbol count.
   - Premises read off samples failed at special data: the random-line scans of X79's brief writer could not see a
     drop family fixed by data of degrees 5-8 (v5; its referee asks that scan-based hypotheses be stated as
     hypotheses), and M136's input was degenerate on D a = 0 (KC1 = 0; v1). This continues R14's observations 1 and 6.
3. **Exceptional data are finite on lines, and three lanes want the same tool.** X78's exceptional profiles form a
   proper closed set; its referee proposes an eliminant along a symbolic line of profiles (Next steps 2). X79 bounds the
   exceptional settings on each real Cauchy line at degree >= 10 by 330 (v11, in outline). M136's S2 is a finite set,
   and coordinate slices were its cheapest certificate (Tools 3). One "eliminant along a line" step would serve all.
4. **More equations made eliminations cheaper.** M136's level-5 rung 2 took 20-23 GB, M132's level-4 rung 2 268-290 GB
   (different systems, M136 v9); a longer row list made S1R2 2.9 times faster at 65537 (its two inputs built by
   different code paths), ST3 not (326 s against 358 s, the same memory) (EQX, JOBS 10:08, 10:13). Adding X78's Lie
   towers took a five-dimensional section from 14 GB (TP21, guarded, balanced) or no answer at 112 GB (SL21) to a
   minute under 1.3 GB, for a narrower question (X78 add., C1-C2, Tools). So the dead tops ST1 and ST2 may want more
   equations, not memory (level-6 rows for S1, M136 Next steps 2); for SHU X79's referee asks for a reformulation that
   changes the size (the lane's ell = 1, S2 = g c; X79 Next steps 5).
5. **Q = 0 stays the chart boundary, untouched.** Item (c) of [4033d044] (K Kb = 0; one-sided Q = 0 on transcendental
   orbits) lies outside X75, M137 and X78 (X75 open question 3; X78 add., What it answers (c)). M136 and M132 work at
   bet != 0, i.e. Q != 0 at the symmetry point, as (R5_sigma) assumes; Q = 0 at both symmetry points is not closed
   (M132 v11). This continues R14's observation 7.
6. **Three reviews name the same next step: transcendental approach to polar points.** X75's referee: extend v8's
   argument to alternatives 1 and 3 (Next steps 4). M137's referee: rerun its certificates with real exponents, listing
   the balances a transcendental orbit can approach (Next steps 2). X78's first referee: angle 1, which X78 did not
   attempt (Next steps). M137's list and X75's argument would fit one task.
7. **An area excess: positive off Killing, zero forces Killing.** The fibre-averaged metric has volume >= mu, with
   equality iff K is Killing (X76 v9); an analytic Euclidean counterexample with F(0) != 0 has A(I) > 0 on all small
   tori, and zero excess with flatness forces Killing (X77 v6, v1); in vacuum X65's limiting excess is positive for a
   non-Killing (N)-germ (X77, What it answers). Showing that flatness forces zero excess is (N) in vacuum and X77's
   open question 1 with pressure.

## 4. Also in this round

- **Process.** The user set the aim (3 Dec). Astra ran X75, X77, X78, X79 in the repository and X76 independently on
  the user's prompt; Opus ran M136, M137, M138; M132 resumed for 10 min and ended. X76, X75, M137 and X77 ended by
  themselves after 16-105 min, X78 with 1 h 50 unused; M136 ran its 4 h; X79 ended at 18:22 (2 h 13 active, across
  the suspend); M138 paused at 14:52. A suspend and an outage cut X78's and X79's referees: C7 and C8 are the
  referee's reading of its sub-agents' scripts (X78 add., top). New: `statements/KNOWN_THEOREMS.md` (b7b0bb6);
  `PROBLEM_STATEMENT.md` restated by the user (131e2f4).
- **Carried into R16.** M138 PAUSED (2 h 50 left; HPROBESEQ, PLANESEQ resubmitted after node faults). Late referees
  before a merge uses them: M136's ST2 (65537) and S1R3; M132's C53t and C61t (`survivors_indep.py`, M132 add. 3 Next
  steps). Lane candidates: `rounds/R15/LANES.md`, Next lanes.
- **Notes from the reviews.** CERT21F's 34.1 GB certificate, the only copy of the evidence when reviewed (M120 add.,
  Important 3), is kept on the cluster scratch and in the pool (JOBS 13:44); refcheck.py needs about 5 times the
  file's memory. `census_merge.py` should assert one twist flag per directory; gen_solve should print answer hashes
  (M132 add. 3). The cluster scratch has a file-count limit (JOBS 15:29).
