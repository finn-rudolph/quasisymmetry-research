Last updated 2026-11-27 15:42 by the referee of X55 (Claude Opus 5.5)

# Knowledge base: mathematics (approaches and their limits)

Full entries; the one-line index with scopes is `knowledge/INDEX.md`, the ledger of attempts per open statement is
`knowledge/attempts.md`. Format and rules: `INDEX.md` header. "referee_round3" = `swarm/ORCH/referee_round3.md`.
Rewrite an entry when its lesson changes; do not append updates.

## Near symmetry, class (b), the general case

### K1. Near symmetry everything is rigid
- Lesson: Perturbative, continuation and bifurcation searches from a symmetric QS equilibrium return a symmetric one;
  near regular symmetric data rigidity is proved (rank criterion (R_L) + implicit function), and the exceptional
  symmetric data found so far carry no compact nested tori. Do not plan deformation searches from symmetric seeds.
- Scope: formal counts at Solov'ev, helical and other seeds (float); P1 Thm A; Thm C (M12, X2); X15 (vacuum), X18
  (MHS); exceptional data X17, X19, X20, X22, X23; X25 (Solov'ev), X26 (tokamak-like seeds). Open and relevant to tori:
  axisymmetric equilibria with pressure in X26's exceptional set E113 = 0; isodynamic seeds; X22's hyperboloidal
  pressure seed. The linear one-torus test at symmetric tori (K48) fits the same picture.
- Evidence: ACCEPTED: X15 and X18 Theorem 1 ((R_L) exact over Q at three vacuum and four MHS seeds, L = 9-11), X25's
  global corollary and Solov'ev c = 2, X26's global theorem for seeds outside E113 = 0. In outline: formal germs (X15),
  all Solov'ev c > 0 (X25), genericity of the seeds (X26) (referee_round3; the X21 audit found no error). Source: P1
  `theoremA.md`; X15, X18, X25, X26 `theorem.md`; `reports/quasisymmetry.tex`;
  added 2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-20 by the round-8 knowledge review
- Reopen if: an equilibrium with nested compact tori in an exceptional set.

### K2. Measure non-symmetry by the right quantity, on U
- Lesson: "u not Killing" does not mean "B non-symmetric": exact all-order germs with u not Killing and B Euclidean-
  symmetric exist (X4, X7). Pose local questions on U = {G != 0, dF ^ dG != 0}, where magnetic symmetry forces u
  Killing; measure non-symmetry by the low part of the jet (base-point strain, Killing minors of the 4-jet; with
  pressure the strain of u/a(p)), since jets non-symmetric only in their top two levels exist arbitrarily close to
  symmetry (X15). Zero strain at a point cannot be excluded pointwise; it needs propagation along a curve (M22 Lemma 1).
- Scope: vacuum and MHS class (b); X10 for the rank-one stratum (regular axis, analytic).
- Evidence: exact + proved. Source: X4, X7, X10, X15 `result.md`; M22 `theorem.md`; referee X5, X7, X10;
  added 2026-11-18 (extraction from rounds 1-7)

### K3. Class (b) is the whole non-symmetric problem
- Lesson: There is no hidden scalar condition to extract: the failure set of P1's rank route contains every
  non-symmetric solution automatically. Attack class (b) through the original system (witness system with force
  balance), not through det O_2.
- Evidence: proved in outline + exact mod p. Source: M8, M9 `result.md`; referee M8, M9;
  added 2026-11-18 (extraction from rounds 1-7)

### K4. The general case far from symmetry: every route met the same core
- Lesson: Exact elimination (M18, X13), the structure of the stage-10 conditions (M21), frames / Cartan-Kähler (M20),
  near-symmetry (X15), non-isometric invariance (X16), restriction to curves, exterior differential systems, special
  strata and torus identities (M28) all lead back to the finite stage-10/11 core; the blocker is the nonlinear part at
  levels 3-5 (the 14-dim family of 3-jets reaching stage 9 has no parametrisation; from level 6 on everything is linear
  with explicit pivots). A new lane on Q5 must say how it handles that core.
- Scope: vacuum class (b) on U, formal jets; route assessments are heuristic, not impossibility proofs. The linear
  one-torus test was tried (K48: not a route). Untested: the Newton form as a jet engine (M28 `result.md` 2b).
- Evidence: reductions proved or accepted in outline. Source: M21, M20, M18, M28 `result.md`;
  `swarm/ORCH/vacuum_U_background.md`;
  added 2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-20 by the round-8 knowledge review
- Reopen if: a parametrisation of the 3-jet family or of its real points; a positivity tied to the strain / umbilic
  discriminants; an argument using torus topology at the depth where flatness enters.

### K14. Without force balance nothing forces symmetry
- Lesson: Non-Killing strong quasisymmetries exist locally without force balance (C4 families; M14 refutes Conjecture
  T). A rigidity proof must use force balance; globally, on nested tori, frame symmetries of B/|B| are multiples of u
  (M14 Lemma F).
- Evidence: exact + proved. Source: C4 `NOTES.md`; M14 `result.md`, `lemma_tori.md`;
  added 2026-11-18 (extraction from rounds 1-7)

### K15. Integral identities and low-order sign arguments
- Lesson: A flux-torus identity valid for all deformations is pointwise modulo a divergence and adds nothing at
  symmetric seeds; no identity of differential order <= 2 in u gives a sign (the obstruction sits at about the 8-jet).
  Only geometric scalars are periodic on a torus (quantities built from x_psi are quasi-periodic).
- Scope: M4 (proved; exact mod p on 9 seeds), P2, C6. Not shown: nonlinear identities on class-(b) backgrounds.
- Evidence: proved + record of failures. Source: M4 `identity.md`; P2 `identities.md`;
  added 2026-11-18 (extraction from rounds 1-7)
- Reopen if: an identity built for class-(b) jets, or a multiplier search at order >= 8.

### K16. Ansätze invariant under non-isometric groups give no tori
- Lesson: Solutions equivariant under a homothety, spiral similarity, or an isometry with chi-scaling have no compact
  regular flux surface (X16 Thm 9); such ansätze can only serve the local germ question.
- Evidence: proved. Source: X16 `theorem.md`, `result.md` Sec. 5; added 2026-11-18 (extraction from rounds 1-7)
- Reopen if: only for Q5: translation germs with kappa != 0 (X16 Thm 12).

### K48. One flux torus: the linearised first neighbourhood is not rigid at symmetric tori, the second is overdetermined
- Lesson: M28's one-torus system (G7) linearised at an axisymmetric torus is, per toroidal mode, a regular 5-dim ODE on
  the poloidal circuit (kernel = ker(M_k - 1)). Up-down symmetry makes kernels a codimension-one event: exceptional
  tori with a non-Killing kernel exist for every k = 2..6 tested. None extends to the second neighbourhood (10
  equations for 9 functions), which is the known overdetermined Cauchy problem (M4's "5 for 4") again. No one-torus
  argument can rest on the linearised first-order system; G7 adds no new global input to Q5.
- Scope: linear, up-down-symmetric axisymmetric Solov'ev tori (c = 1/2, 1, 2, 4; psi + d z without reflection: the
  k = 2 kernel is gone). Kernel 0 at s = 1/4 (c = 2) for 2 <= k <= 9 (numerical: k = 2, 3 reproduced, 4-9 float64),
  hence no mode-k element of V(B) on any shell for those k (referee's corollary, in outline; no axis needed: in these
  modes, at the linear level, this removes X25's full-axis hypothesis, M45 REVIEW verdict 12); for all k open and
  doubtful (density heuristic). Not shown: nonlinear non-symmetric first-order one-torus solutions (bifurcation at the
  exceptional tori open, small divisors); anything at non-axisymmetric tori; second-order rigidity for all k (M45
  Conjecture R2); anything about QS fields far from symmetry.
- Evidence: Lemmas 1-4 ACCEPTED; exceptional torus k = 2 numerical to 1e-31 (three engines, one the referee's); the
  26 exceptional tori and their second-order failure float64 CLAIM. Source: M45 `theorem.md`, `result.md`,
  `swarm/M45/REVIEW.md` (verdicts 5-12, Errors 1-3);
  added 2026-11-19 by the referee of M45; rewritten 2026-11-20 by the round-8 knowledge review
- Reopen if: a one-torus argument that uses the nonlinear structure, or a non-symmetric nonlinear one-torus
  solution that extends to the second neighbourhood.

## Stage counts, exceptional parameters, reality

### K7. A stage-L statement fails at exceptional parameters where stage L+1 holds: plan stage L+1
- Lesson: In every case examined (Scope), a finite statement that held on random slices at the first deciding stage L
  failed for some parameters at stage L (a finite set, a curve, or with pressure almost a whole line) and held at
  stage L+1 at every parameter tested; the L+1 run was also cheaper than eliminating to the exceptional set at L. State
  theorems and plan symbolic runs at L+1 from the start (Theorem 1 accepts any finite stage, K6). Appending the stage-L
  eliminant before stage L+1 (K19 (3)) works only when the stage-L failure set is finite.
- Scope (mod p unless said):
  - finite sets: (AX)(ii-b) on 16 h0 + g0 = 0 (<= 248 values at stage 9); (AX0)(ii) (1554 values of h at stage 9,
    32003); (AX_p)(ii-b) (16 values of p0 on a line); (AX)(ii-a) on h0 = 0 (census hits at 8 of 15 primes 211-283,
    +- pairs, one jet each; an eliminant of degree 2632 in g0 over the closure at 65521, 32003 and 65519 (CEN3) whose
    F_p-roots are exactly the census hits at 229 and 251; stage 10 holds at the 57 census primes and over the closure
    at those three); X29's umbilic guards (M26).
  - curves: (AX0)(i) in (h, s) (a stage-9 hit on every line s = 1, 2, 3 mod 101 and 103, 14 hits in 16 rows mod 101;
    stage 10 holds on the lines s = 1, 2, h = 0, 1 and at every F_p-point of 5 primes); (AX)(i) on h0 = 0, apparently a
    curve (vdim-1 points at about 1/p of sampled points, 7 of 11 primes; stage 10 holds at every F_p-point of 11
    primes); M40's (R_B) on a curve E_q (degree 336 on g0 = 6) and (R_A) on E_T (mod 53 at (1, 3, 39); over R a real
    curve through a certified jet in D_ell where stage 10 excludes the jet, exact, M65; K28, K66); (AX)(ii-a) in M52's
    chart L = 0: stage-9 jets over a curve C_B of degree >= 1124 (1124 points on g0 = 5 and on g0 = 6, 837 on h0 = 2 at
    65521; F_p-points at 103-131 and 65521), stage 10 empty on the whole plane (two primes; `swarm/M52/REVIEW.md`
    verdicts 4-6).
  - generic: with pressure, chart B of (ii-a) at stage 9 is non-unit at 100 of 101 F_101-points of an h^-line (the
    profile tails add unknowns); stage 10 holds at every point of F_101 and F_103 and on the whole line over the closure
    (PB plus its pivot points, 65521). For pressure plan chart B at stage 10 directly.
  - cost only: on 8 h0 + g0 = 0 (stage 10 holds there, AXP2b and X37's chart, CLAIM) X37's chart decided the first
    target of (ii-a) at stage 11 about 6 times faster than at stage 10; most of the gain over the native run is the
    chart (K43).
  - Why stage 10 (heuristic, M64; `rounds/R9/IDEAS.md` U2): an expected-dimension count (K9): stages 5-8 impose
    nothing on the low jets, stage 9 is square (five level-5 equations on five free unknowns: a finite cover, or a set
    of dimension d - 1 on a stratum with one more function), stage 10 is the first with excess. It says where to plan
    the statement, not why the stage-10 set is empty. With pressure the same count (K92, M100) makes stage 11 the
    first excess stage for (i) and (ii-a). It reproduces both pressure cases above: chart B fails everywhere at stage
    9, and (ii-b) fails on a hypersurface once its forced s1 = 0 is imposed.
  - Not shown: that L+1 always suffices; the emptiness at stage L+1; that every statement has a stage-L failure:
    (AX0_2)(i) shows no stage-9 curve on random lines (`swarm/M59/REVIEW.md` verdict 7, CLAIM, one prime; isolated
    points not excluded).
- Evidence: CLAIM mod p (cases; E_T(R) exact); the pattern is heuristic. Source: referee_round3 M31, M34 addenda 2-3;
  M35 `result.md` 4.2; M26 A5; `swarm/M40/REVIEW.md`, `swarm/M41/REVIEW.md` (verdict 5, Open ends),
  `swarm/M47/REVIEW.md`, `swarm/M48/REVIEW.md`, `swarm/X37/REVIEW.md`, `swarm/M52/REVIEW.md` (verdicts 4-6, 13,
  Addendum 2026-11-21), `swarm/M64/REVIEW.md` (verdict 11), `swarm/M65/REVIEW.md` (verdicts 4-5);
  added 2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-22 by the round-9 knowledge review
- Reopen if: a lemma needs the lowest stage: then eliminate to the parameters and certify the exceptional set (K23,
  K65).

### K8. Exceptional loci without real points are common: plan the real step
- Lesson: Several statements fail over C only on loci without real points (4h^2 + k^2 = 0 and similar), so a non-unit
  ideal over Q or F_p is often no counterexample. Plan from the start: eliminate to the parameters and show the
  eliminant has no real zero, or guard the positive form and prove the statement on the complement. Where reality is
  used, a purely complex-algebraic proof cannot exist.
- Scope: M18 (transfer rank), M22 R(9), M24 (B), X23, M26 (S0). Not seen for (AX)(i): its degeneracy loci are real
  planes, and its sub-systems have real points where Theorem 1 needs it (M65's isotropy audit, heuristic; K66).
- Evidence: exact (two primes; X23 over Q). Source: M18, M22, M24, X23 `result.md`; referee M22, X23;
  `swarm/M65/REVIEW.md` (verdict 8); added 2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-22 by the
  referee of M65

### K9. Counts of conditions against unknowns are heuristic
- Lesson: "Overdetermined by k" and "a zero set of dimension d is expected" were wrong or unexplained in at least eight
  cases: conditions become dependent on special strata (symmetric jets, G = 0, W = 0, planar strata) or factor through
  few parameters. Every known zero of the vacuum stage-10 conditions lies on such a locus, so a rigidity proof must use
  the open conditions that exclude them (at least G != 0). Use counts to choose the first stage worth running (after
  linear elimination; profile tails count as unknowns, so pressure needs one stage more: one effective unknown per
  stage, K92); compute the actual rank on the solution stratum, and impose forced zeros (rows c x) before resting a
  lane on a count. Krull counts bound dimension from below only.
- A count that worked (M64, the (AX) line system): the T-D syzygy ([[d3987f71|T and D as residuals of the slaved
  field u = N/W, and their syzygy (M64)]]) makes about half of the raw rows of every stage redundant modulo the lower
  stages (the rows R = 2(k+1) T[i,j,k+1] + (j+1) D[i,j+1,k]), so the independent rows of stage w are the
  floor((w-3)/2)^2 z-type rows of Phi. Subtract the unit (parameter-only) pivots recounted on the stratum with M43's
  rule (`swarm/M64/strata.py L h0 g0 s0 p0 [guard]`, seconds, Krull dimensions mod p) and take the first stage where
  the cumulative functions exceed unknowns + parameter dimension. It reproduced every stage-9 set tested (s0 = 0: first
  function at stage 8, 338 jets; h0 = 0: functions from stage 7, empty over a generic point; the (ii-b) line;
  h0 = s0 = 0: pivot count only), and none was larger than counted. Run it before stating a new finite statement; it
  predicts expected dimensions, never emptiness (K63, K71).
- Scope: L2/M7 vs X1 (closed lines), M3 vs M10, M16, M15, M19, X33, M32 vs M36; at the first zero-dimensional stage
  real solutions were present in every case examined (e.g. (AX)(i) at stage 9: degree 536 over a generic slice, 55
  real of the 535 points at (1, 6, 1), CLAIM). M64's count: invariant (AX) strata only (dimensions CLAIM, two primes;
  the count itself heuristic). M100's (AX_p) count (K92) was pessimistic twice in parts (ii). For (ii-b) at stage 9
  the forced zero was missing, in vacuum too. For chart B at stage 10 the planes and h^ = 0 are clean; unexplained.
- Evidence: record (refereed). Source: referee M3, M10, M15, M16, M18, X1, X8, M32, M36; M31, M35 `result.md`;
  `swarm/M64/REVIEW.md` (verdicts 5, 11); added 2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-22 by the
  round-9 knowledge review

### K5. Axis points without symmetry: stage >= 10, and the statement the theorem needs
- Lesson: In the general vacuum case no pointwise statement at stage <= 9 at an axis point can hold: real stage-9 jets
  with strain and W != 0 exist (M36, certified), and Theorem G*'s hypothesis with weight 1 fails at L <= 9 on
  half-turn-invariant jets. Plan at stage >= 10 or use information along the axis, and brief the finite statement the
  theorem uses: Theorem G needs [[1da07e86|(AXG'_L)]] (strain with (P, u11) != 0), whose scope contains no invariant
  jet and so not (AX)(i); [[2d14d9a0|(AXG_10)]] adds (AX)(i) and the non-invariant jets of symmetric type, which
  Theorem G does not need. Theorem G* with weight 1 needs (A*_L), which contains (AX)(i); with an odd weight
  exp(a x~) its hypothesis has no invariant jet. For arcs only real-analytic curves of jets with strain must be
  excluded (M37 T.2, M66 Prop. Z): an isolated real stage-10 jet is harmless there. Prop. Z's input is exactly that
  the second-jet image of the guarded set E_L is finite (Nash cells), and at stage 9 it is not: it has dimension 3 at
  M36's certified jets, also inside a level set of the first integral c = d^3/W^2. So the curve form gives nothing
  below stage 10 either, nor does fixing c alone; with M37 Prop. F's four integrals the fibres were 0-dimensional at
  16 jets (float, untested exactly).
- Scope: refuted (AXG'_L) for 3 <= L <= 9 (also for elliptic second jets), its curve form
  [[395fa4f1|(AXG'_9) for curves]] for 3 <= L <= 9 (exact, interval minors of the IFT tangent at M36's two jets, two
  engines), and (A*_9) (every real invariant stage-9 jet with s0 != 0 has A = 0, and such jets exist: M32's 55,
  certified in M56); open (AXG'_10), (AXG_10), (A*_10), the
  odd-weight (A^a_10), M37's Prop. F / Cor. F'. Stage 10 on M36's Y': exact only at two points
  ([[cdb49a21|The 6-jets of M36's certified real stage-9 jets do not extend to stage 10 (M66)]]), float elsewhere;
  what blocks more is that the non-invariant real components have no exact or certified description (TS10e did not
  finish), not the margin (14 functions on a 3-fold, [[eed8cb38|Stage-10 obstruction at general axis-type jets: nine
  directions, complex pivots, 14 functionals (M66)]]).
- Evidence: proved (computer-assisted). Source: M32 `theorem.md` Sec. 3 (Remark 2), M36, M37 `result.md`;
  referee_round3 M32, M36, M37 ((a), (c)); `rounds/R8/RESULTS_REVIEW.md` item 10; `swarm/M66/REVIEW.md` (verdicts 6,
  12, 13); `swarm/X55/REVIEW.md` (verdicts 1-2); added 2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-22
  by the round-9 knowledge review; curve form at stage 9 added 2026-11-27 by the referee of X55

## The stellarator-symmetric reduction

### K6. Lemma F: unique continuation at the crossing point
- Lesson: Where the axis crosses a symmetry line the line ODEs have a regular singular point; its indicial analysis
  replaced statements on whole lines with many parameters by ONE pointwise statement with fewer parameters. The most
  productive structural step of rounds 5-7; it carried over to zeros of W on the line and to pressure (same indicial
  factors). When a statement on a curve has too many parameters, look for such a point first. State a finite statement
  with the scope its theorem uses: the theorems apply it only to the jets of an analytic solution, so any finite
  stage serves, chosen per part and per parameter point, and so does the analytic version ([[c288533e|Theorem 1]]);
  and only the real parameters a field with that axis can have. Theorem 1: (i) on D_ell = {g s != 0,
  g (g - 4h + 4s) > 0}, (ii) on g (g - 4h) > 0 ([[6394de0d|Scope of (AX) in Theorem 1: the elliptic region D_ell
  (M65)]]). Theorem A_p: p0 != 0, (i) on g0 (g0 - 4h^ + 4s0) > 0, (ii) on g0 (g0 - 4h^) > 0 ([[4b2a142b|Scope of
  (AX_p) in Theorem A_p: the elliptic pressure region (X53)]]). Theorem A0 at a nested axis: (i) only on h != s
  (X53 REVIEW verdict 5). Plan stage 11 or 12 where it is cheaper (K7), and combine stages across regions.
- Scope: stellarator-symmetric case only (needs the line and its parity). The finite-stage reading was checked for
  Theorem 1 (X40) and for A_p (X53); for A0 it is the same argument. The analytic version replaces (AX) as a whole
  (analytic (i) alone does not suffice). With pressure the profile tails add unknowns: (AX_p) is stated at stage 11
  for (i) and (ii-a) (M35 REVIEW); (ii-b) and chart B of (ii-a) are decided at stage 10 on whole (c0, p0)-planes at
  fixed (h^, g0) (M47, CLAIM mod p; K61). Not covered: zero order M >= 6, h(x0) = 0 with M >= 2, g == 0 near x0; a
  statement for all M is impossible (helicoid fields, M34). The real scopes are for the axis theorems (definite
  Hessian; a strict-extremum axis adds v = 0); Theorem A at a general axis point needs all real parameters. The
  witness needs only C^1 in Theorems 1, A0, B ([[e3a277c0|C^1 normalised vacuum witnesses are analytic where W is not
  the zero germ (X53)]]; B with a strict extremum set and no regular levels).
- Evidence: proved for vacuum: Theorem 1 and Theorems A0, A0^(2), A0^(M) ACCEPTED as implications once M25's part
  was proved (M71 REVIEW verdicts 11-13); indicial tables machine-checked; the finite-stage reading ACCEPTED as an
  implication (X40 REVIEW verdicts 11, 13); the D_ell scope ACCEPTED (M65 REVIEW verdict 1); the pressure scope, h != s
  and the C^1 witness ACCEPTED (X53 REVIEW verdicts 1-6; pressure on M35's footing, in outline). With pressure in
  outline (M35's line system). Source: M25, M27, M34, M35, M71 `theorem.md`; referee_round3 M27, M34;
  `swarm/M35/REVIEW.md`; `swarm/X40/REVIEW.md`; `swarm/M65/scope.md`, `REVIEW.md`; `swarm/M71/REVIEW.md`;
  `swarm/X53/REVIEW.md`; added 2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-27 by the referee of X53

### K63. (AX)(i) for all parameters: 3 GB and DRL were the wall; weighted F4 on the cluster decides stage 11 mod p
- Lesson: Locally no plane of (AX)(i) fits in 3 GB in any direct-F4 form tried, while lines are cheap: equation
  subsets, partial eliminations, substituting s1v, sign charts, an LP rescaling of the unknowns, chart Q = 0, eight
  stage-11 formulations (weighted degree 17-19, ~30k pairs pending at 3 GB). That wall was the budget and the order,
  not the problem; do not brief DRL runs of the full system or of a plane. On the cluster M60's stage-11 core in a covering weighted order (K70), msolve master, `-m 300`,
  decided the plane h0 = 3 in 3-6 min at 5 GB, the plane s0 = 2 in 5-7 min, and all three parameters at once in one
  run per prime (guards h0 g0 s0 only: the 22 pivots are monomials): 14 h 08 and 27 h 33 at 161 GiB, 104-186 core-h
  ([[0ff527cf|(AX)(i) at stage 11 on h0 g0 s0 != 0 (M88)]], CLAIM mod 65521, 65519). The price of a parameter
  direction, measured once: line -> plane 60-90x in time and 20-40x in memory; plane -> volume 400-1000x in time
  (node-dependent: the identical F4 run took 14 h on an EPYC 9474F, 28 h on a Xeon 8580) and 50x in memory. The price
  depends on the system: on (AX0)(i)'s model-J chart AN (three parameters, weighted (3, 2, 4) with guard weight 16;
  M106) line -> generic plane cost about 35x in wall time and plane -> volume 21x in CPU, 10x each in memory, and the
  volume closed on the workstation in 3.5 min / 4.1 GB per prime. Measure plane -> volume per system. The guard
  plane h0 = 0 needs its own core (the h0 != 0 core's pivots carry h0): core60 on (0, g0, s0) leaves 70 rows in 14
  unknowns with monomial pivots (guards g0 s0), and a level-weighted plane closed locally in 2.5-4 min at 1.8 GB at
  both primes (the referee of M88, R11 I95; regenerated and rerun by a fresh checker:
  [[d8c90967|(AX)(i) at stage 11 on the plane h0 = 0 (M88 referee, confirmed)]], CLAIM), so mod p (i) holds at
  stage 11 on all of g0 s0 != 0. Reducing (i) to its container E_T does not help: E_T has more than 10^4
  points over h = 1 ([[902f1626|E_T has more than 10^4 points over h = 1 (M79)]]; K79), and its F4 forms gave no
  answer even on a line on the cluster; weights do not change this, since a weighting shortens F4's path to a `[1]`
  but never shrinks a zero-dimensional ideal (a plane section of E_T), and as a route to characteristic 0 E_T only
  moves the work to its ends, about as many as a plane section's points (heuristic; at h = ∞ at least 10^4 counted
  with multiplicity) and lying over M93's edges (X42; `attempts.md`); on h = 0 E_T (ET0) splits into small charts by
  e3_3 (M88), whose generic chart carries the cost. One plane was also decided by another route: line certificates
  interpolated to the plane, their finite residual closed by F4 on a curve (X38: h0 = 3 at stage 11, mod two 31-bit
  primes, about 100 core-h; K67).
- Scope: locally msolve 0.11 and master, 3 GB, 65521 / 65519; stage-12 export of a plane > 3 GB (K31). On the cluster,
  undecided: round 7's unsplit symbolic DRL runs (M25 AX, M27 AXP1: 22-24 h at up to 380 GB), E_T's forms (M70: the kernel and chart forms died at 3 GB on an s-line mod
  43 in F4 degree 13-14; no weight vector covers every unknown; components through the known F_p-points of degree
  >= 126, [[29d8475f|E_T mod 43, 53: smooth points on components of degree >= 126 (M70)]]; on the cluster two lines no
  answer at 80000 s in F4 degree 13, 75-92 GB, the plane h = 23 mod 43 out of memory at 398 GB in F4 degree 36, the
  plane h = 1 mod 2^31 - 1 cancelled; X42, locally: the s-line (3, 7, t) mod 65521 unfinished under seven Kummer
  weightings at 2.6 GB (scale 1-2, guard weight 1-8, jet weights) and three at 4.5 GB with `-m 300`, pairs still
  growing in weighted degree 20), ET0 in DRL (M70/ET_H0, 22 h; M88's generic line
  OOM at 190 GB after 10 h 52 where the weighted form took 340 s). Decided: M88's weighted stage-11 runs above (16-32
  threads, `OMP_WAIT_POLICY=PASSIVE`, K89; the volume under DMTCP, Slurm peak 380 GiB, K82); M48's C10SYM chart AN of
  (AX0)(i), undecided in DRL on the cluster (84000 s cap, 46 GB, F4 degree 21), weighted on the workstation (master,
  4 threads, 4.8 GB cap; M106, rerun by its referee; [[ec049f39|(AX0)(i), chart Q != 0, all (h, s, g_1)]]). Not tried: stage 10 on
  a plane in a weighted order on the cluster (CORE10; finite stages suffice for Theorem 1, X40 verdict 13); a fourth
  parameter direction (none exists in (i); (AX_p) is the candidate, at 230-460 days and ~9 TB if the factors stayed
  constant, heuristic; first calibrate the guard weight, R11 I93).
- Evidence: measured (job logs, cluster-result checked). Source: M51 `result.md`, `swarm/M51/REVIEW.md`; M60
  `result.md`, `swarm/M60/REVIEW.md`; `swarm/M48/REVIEW.md` (Addendum 2026-11-20); `swarm/X38/REVIEW.md` (verdict 11);
  `swarm/M70/REVIEW.md` (verdicts 6-7); `swarm/M79/REVIEW.md` (verdicts 1-4); `swarm/M88/result.md` Sec. 2-3,
  `swarm/M88/REVIEW.md` (verdicts 1-5, 11, Open ends 2); `rounds/R11/JOBS.md` (M88/W11H3, W11S2, W11ALL, ET0L);
  `swarm/X42/PRIOR_ART.md` Sec. 0, 5, `swarm/X42/REVIEW.md` (verdicts 1-5); added 2026-11-19 by the referee of M51;
  rewritten 2026-11-24 by the round-10 close review and 2026-11-26 by the referee of M88; E_T clauses by the short
  referee of X42 (26 Nov); `swarm/M106/PRIOR_ART.md` Sec. 4, 6, `swarm/M106/REVIEW.md` (verdicts 3, 9): (AX0)(i)'s
  chart AN and its price, by the referee of M106 (26 Nov)
- Reopen if: the guard plane h0 = 0 at stage 11 fails to close at a second prime or on the cluster (I95), or ET0 does
  not close (then (i) on h0 = 0 rests on stage 11 alone); a fourth-parameter run is planned (price it on a line and a
  plane first, as here).

### K66. (AX)(i) over R: no real mechanism; reality enters Theorem 1 only through the scope D_ell
- Lesson: Inside the region Theorem 1 uses (D_ell = {g s != 0, g (g - 4h + 4s) > 0}, K6), (i) over R has the
  incidence structure it has over C: det S takes both signs on real invariant stage-9 jets; E_T(R) (real jets with v in
  Pi, where M40's re-centring test is silent) is a non-empty real curve ([[45dd7b17|(R_A) over R]] refuted) with
  at least 1464 certified points over h = 1, and stage 10 excludes every one of them with all five informative rows
  non-zero ([[b439afee|Stage 10 excludes the 1464 certified real E_T jets over h = 1 (M81)]]); on them each row takes
  both signs, all 32 sign patterns occur, and no row's sign follows the signs of g, s, g - 4h + 4s, q, r; two triples
  of the informative rows have certified real common zeros ([[d3459ac5|Real common zeros of three stage-10 rows in
  D_ell (M65)]]). So no sign, rigidity or (R_A) statement, and no criterion from those two triples, gives (i) over R
  on D_ell. Do not brief another real-mechanism lane for (i); use D_ell as the domain of real or certified-numerical
  methods (a sample of E_T(R), however large, decides nothing without completeness: Route B's wall).
- Scope: det S: (h, g) = (1, 6), two certified zeros (M56). E_T(R): 1464 certified points over h = 1, 572 in D_ell,
  stage 10 decided at each and at 23 arc points (M79, M81, exact); numerical arcs through all 1127 of M79's points in
  both directions (up to 20000 steps, h in [0.0002, 108], 63 entering D_ell from outside; cluster M81/ARCS): every row
  changes sign, and the five rows have no common near-zero away from g s ~ 0 and h ~ 0 (the ten smallest arc minima
  certified non-zero; near g ~ 0 the rows are small by CORE10's factor g h^a s^b, not by a near-zero, K91); M65's arc h in [0.405, 1.807]. Triples (core[8], core[6], core[5]) and (core[8], core[17],
  core[6]) at one point each, pairs on h = 1, single rows (core[9] only by a parity argument, CLAIM); the LP at 12
  rational points: no row and no constant combination of rows has a sign on a real fibre (CLAIM: msolve's real boxes).
  Not tested over R: other triples (those with core[9] among them), the general family (`rounds/R9/IDEAS.md` I30),
  E_T(R)'s components that meet h = 1 in none of the 1464 points. The quadruple core[5, 6, 8, 9] (= span F1..F4) has
  no common zero over any F_p-point with h g s != 0 at 21 primes 29-113 ([[09dced9c|F1..F4 have no common zero on the
  stage-9 cover (M67)]], census, CLAIM). Isotropy audit (no positive definite form among the loci of (i) except
  kappa^2 + 4h^2, which has no real point and no known exception): heuristic.
- Evidence: exact (Krawczyk on M40's model over Q and on CORE10, rerun; an independent interval engine in mpmath;
  a parametric CORE10 transport matching the jet to 361 digits; at the 1464 points a parametric Krawczyk in arb,
  rerun in the referee's code) + second engine (JetSys, numerical). Source: `swarm/M56/result.md`, `REVIEW.md`;
  `swarm/M65/result.md`, `scope.md`, `REVIEW.md` (verdicts 1-5, 8, Errors 1); `swarm/M81/result.md`, `REVIEW.md`
  (verdicts 1, 4, 6, cluster-result check); added 2026-11-19 by the referee of M56; rewritten 2026-11-24 by the
  cluster-result checker of M81/ARCS
- Reopen if: a jet-dependent (Positivstellensatz-type) identity is in hand, or a real structure of the general
  family appears (`rounds/R9/IDEAS.md` I30).

### K71. The stage-10 obstruction of (AX)(i) is explicit at every stage; its identities decide (i) off E_T, not on it
- Lesson: At invariant crossing jets the stage-L conditions are triangular in the z-exponent, and stage 10 is exactly
  five explicit functions on the 536-sheet stage-9 cover, four with jet-independent coefficients
  ([[f306189d|Stage-10 obstruction at invariant crossing jets: five functionals (M63)]]); the image is explicit at
  every stage ([[eaaacfba|Fibre image at invariant crossing jets, every stage L >= 9 (X39)]]), and at general
  axis-type jets the same structure holds with complex constants (pivots W0, sigma, eta, sigma eta; 14 functionals;
  [[eed8cb38|Stage-10 obstruction at general axis-type jets: nine directions, complex pivots, 14 functionals
  (M66)]]). Five ways to turn the structure into a decision failed, and a sixth decides everything off E_T:
  - the functions (M63): each of CORE10's five informative stage-10 rows (F1, F2 among them) vanishes somewhere on
    the cover (F_p census), so (i) stays the emptiness of a common zero set on a 3-fold: the K63 elimination;
  - the tower (X39): d_x transfers all but one functional off two planes ([[7ba570a5|Line and axis lifts of the frozen
    obstruction tower (X39)]]), and the tower is finitely generated over constant-coefficient operators off h = s, not
    on it ([[97381efd|Finite generation of the frozen obstruction tower, and its failure on h = s (X39)]]); but lifts
    at a frozen jet omit the affine source and the motion of the image (which jumps at a = 0), and a generator count
    bounds no deciding stage (t' = 1 with t^N = 0 fails only at order N);
  - transport off the crossing (X40): every sheet of a smooth crossing fibre is a bounded limit of stage-9 jets with
    a != 0 ([[e6dbe69f|Bounded stage-9 continuation at smooth crossing fibres (X40)]]; K72), so closure excludes
    nothing; the image jump persists on an actual stage-9 arc; F5 is no single residue; the contact derivative of the
    level-5 functions is again stage 10;
  - general jets (M66): no identity among the 14 functions, and those odd under the half-turn or y -> -y change sign
    on the symmetric real set, so only functionals invariant under both can carry a sign;
  - one stage up (M74's prior-art check): the odd stage-10 block of M40's model is overdetermined by nine (M66's nine
    odd functionals) and has no jet-independent row in (dP, du11) ([[049269e1|Odd stage-10 block of M40's model
    (M74)]], CLAIM mod p): rank C <= 26 has no stage-10 analogue, so (i) at stage 11 by an identity is closed; what
    remains is "v in Pi10" over E_T, a 9 x 2 affine system per E_T point (inconsistent at both known ones);
  - the re-centring identity read on the left kernel of C (M96): one identity S v = L F among v(y) and F1..F4, the same
    on every stratum, with no inverse of M and no rank assumption ([[6cde18ab|Stratified Cramer rule at invariant
    stage-9 jets (M96)]]); F5 never enters, because the top odd level fills the z-free stage-9 rows
    ([[75e0c575|Odd system at invariant stage-9 jets: level-8 block, free family through Z (M96)]]). Basis-free it is
    one map lambda: coker A -> coker C with lambda(o) = S v, of rank dim coker C - dim coker C_8 (standard linear
    algebra: induced map on cokernels, snake lemma), so rank L = 2 is "C_8 onto" where rank C = 26
    ([[684e7444|Stage-10 transfer at invariant stage-9 jets: lambda(o) = S v, image ker(Q_9 -> coker C_8) (X52)]]).
    It proves that
    common zeros of F1..F4 lie in E_T ([[2755f7f2|Common zeros of F1..F4 on the stage-9 cover lie in E_T (M96)]]) and
    makes (i) at stage 10 three functions on the curve E_T (two combinations of F1..F4 and F5; where rank L = 2). On
    E_T it gives nothing more, and no third identity is known: the residue looks generic (heuristic; three exact E_T
    jets, M81's sign patterns). So an identity-type proof of (i) stops at E_T; E_T is where computation decides.
  Use the structure for meaning, small necessary subsystems ((ii-a): five constant-coefficient functionals at every
  s = 0 jet; (i): the four constant-coefficient ones, censused by M67, `attempts.md`), certified pointwise exclusions
  (K21) and counts (K9), not as a decision route. Tools: columns at one stage in seconds
  (`swarm/M63/review/ref_engine.py`; general jets `swarm/M66/m66lib.py`); all stages with the degree symbolic
  (`swarm/X39/allstage_symbolic.py`, 9 s); image and fibre together without naming directions
  (`swarm/X39/review/ref_pooled.py`, exact to L = 31 in seconds; general jets `swarm/M66/prior/general_pooled.py`).
- Scope: invariant jets at the crossing (M63: stages 9-11, h g s != 0, s = 0 off Omega_0 = 0; X39: every L >= 9,
  h g != 0, one frozen low jet, sliding fibres over fixed levels <= L-4); census mod 43, 47; the jump at a = 0 on
  three sample families and one actual arc at (3, 5, 7) mod 65521; X40's closure at fixed (h, g, s), five reduced
  fibres mod 65521; general axis jets with W0 sigma eta != 0, stages 9-11 (M66; strata at points). Not examined:
  pressure, h = 0, the redundancy of CORE10's 14 rows (Lq, Lq'), the contact derivative with the affine source kept
  (I26); closure at singular fibres only at stage 9 (no condition where the crossing locus has its expected
  dimension: K72). M96's identity: all jets with h g s != 0 (exact), and on s = 0 with h g != 0, where F4 and F5 drop
  out off Omega_0 = 0 ([[634ee970|Odd system and Cramer rule on the face s = 0 (M101)]], exact); on g = 0 with h s != 0
  as w S (1, -1)^T = L F, w = q + 4hs, so common zeros of F1..F4 there lie in V cup P ([[53994033|Cramer rule on the
  wall g = 0; Z_0 lies in V cup P (M103)]], exact); the E_T verdict at three exact points (mod 43, 53, 11) and M81's
  real points.
- Evidence: exact (identities over Q in two or three engines: M63 REVIEW verdicts 4-7, X39 REVIEW verdicts 1-6, M66
  REVIEW verdicts 3-4, M96 REVIEW verdicts 1-6, M103 REVIEW verdicts 1-3); proved (the closure lemma, X40 REVIEW
  verdict 1); heuristic (M96's
  "no third layer on E_T", verdict 10); CLAIM (census, engine matches, the jump, the fibres: M63 verdicts 8-11, X39
  verdict 13, X40 verdicts 2, 6, 7; the odd block one stage up: CHECKS_REVIEW verdicts 1-3). Source:
  `swarm/M63/REVIEW.md` (Errors 3), `swarm/X39/REVIEW.md`, `swarm/X40/REVIEW.md`, `swarm/M66/REVIEW.md` (verdicts 3, 4,
  7), `swarm/M74/PRIOR_ART.md`, `rounds/R10/CHECKS_REVIEW.md` (verdicts 1-3), `swarm/M96/REVIEW.md`,
  `swarm/M101/REVIEW.md` (verdicts 1-6), `swarm/M103/REVIEW.md` (verdicts 1-3), `swarm/X52/REVIEW.md` (verdict 1);
  added 2026-11-21 by the referee of M63; rewritten 2026-11-26 by the referee of M96 (one clause of Scope each by the
  short referees of M101 and M103; the basis-free sentence by the referee of X52, 27 Nov)
- Reopen if: a relation among the three residual functions on E_T (M96), e.g. a common zero of two of them that recurs
  across primes; a grading from the (transversal degree, z-exponent)
  structure that lowers the elimination degree on planes (`rounds/R9/IDEAS.md` I18); a source-preserving contact
  computation that isolates F5 off the crossing (I26); a closure exclusion at stage >= 10 at a non-symmetric jet that
  every computed stage admits (K72).

### K88. The (ii-a) restricted container E_A is E_T's trace on s = 0, not a small set
- Lesson: Theorem 1 needs the (ii-a) first target only over pi(E_A(R)) cap D_ell,0, but this does not reduce it to a
  few pointwise tests. Where the stage-9 cover is smooth, rank C = 26 and E_A is finite modulo the free directions, E_A
  is exactly the closure of E_T on {s = 0, g q != 0}; at a regular real point of E_A two real half-arcs of E_T(R) end.
  So E_A is about as large as E_T's plane sections, with real points in D_ell,0, and a complete list of pi(E_A(R)) is
  the same wall as E_T on a plane (K63, K79). Do not brief "compute E_A" (or a census of it) as a small finite job;
  stage 10 at sample points of E_A(R) decides nothing for Theorem 1 without completeness (as for E_T, K66).
- Scope: M40's model (M56's Q-model), invariant stage 9, s = 0 in the chart that holds e7_0 (K45). One real point in
  D_ell,0 certified, and the s -> 0 end of a real arc of E_T(R) ([[5b284e96|E_A(R) meets D_ell,0: a certified real E_A
  jet, end of a real arc of E_T(R) (M92)]]); the trace statement accepted in outline (its hypotheses checked at that
  point only). Size: of 120 witness points of E_T over h = 1 tracked to s = 0, 41 ended in E_A (35 converged there,
  all non-real), 44 on Gamma = {s = 0, q = 0}, 2 at g = 0, 33 unclassified; extrapolated to 183889 points, about 5e4
  points of E_A on M65's component (heuristic). Not shown: a count, an upper bound, how many real points lie in
  D_ell,0 (25 candidate arc ends, heuristic), stage 10 at any E_A jet. The s = 0 Cramer rule sharpens the target
  but not the listing: F1 = F2 = F3 = 0 with q != 0 forces E_A, and where Omega_0 != 0 and rank L' = 2 the first target
  over E_A is three functions on E_A ([[634ee970|Odd system and Cramer rule on the face s = 0 (M101)]]; outline, M101
  REVIEW verdict 9), as (i) is three functions on E_T.
- Evidence: exact (the point and its arc), accepted in outline (the trace), heuristic (the size). Source:
  `swarm/M92/PRIOR_ART.md`, `swarm/M92/prior/`, `swarm/M92/REVIEW.md` (verdicts 1-3), `swarm/M101/REVIEW.md` (verdict
  9); added 2026-11-25 by the short referee of M92's prior-art check; one sentence of Scope by the short referee of
  M101 (26 Nov)
- Reopen if: a completeness argument for E_T's plane sections appears (an upper bound or a trace test, K79), or a
  structure confines pi(E_A(R)) cap D_ell,0 to an enumerable set.

### K91. The wall g0 -> 0 of E_T(R): CORE10's rows carry g h^a s^b, the jet escapes along the shear chain, F5 sees it
- Lesson: CORE10's stage-10 rows are g h^a s^b times M63's jet functionals F_i (core[8] = -30720 g h^4 s^3 F1,
  core[5] = -24576 g h^5 s^4 F2, core[9], core[6] with F1, F2 admixtures:
  [[9c93afb9|CORE10's rows carry the factor g h^a s^b (M94)]]). So small rows near g, h, s = 0 (M81's N = |row|/f_abs,
  the "g^2/|h|" trend) are this factor, not closeness to a failure of (i): divide by g h^a s^b, or compute the F_i,
  before any bound, statistic or near-failure search (Route B). At the wall g0 -> 0 the stage-9 jet of E_T(R) escapes
  only along the shear of u on the symmetry line (e7_1 and e6_2 with their compensations k0, k1), because g is the
  coefficient with which the conditions see that shear ([[68342c39|Shear chain of M40's stage-9 model at g = 0
  (M94)]]); with bounded low jet and h s g'(x0) != 0 the pole has order <= 2 and g^2 e7_1 has a limit
  ([[0d44ccda|Escape of the stage-9 jet at the wall g = 0 (M94 Lemma L, Proposition P)]]: a 13-column Schur chart
  reduces the escape to g^2 e7_1 r(g) = -bbar(g), and M94's non-degeneracy (N) is r(0) != 0, which X45's exact Schur
  residual (the constant 60) makes automatic there; X52 REVIEW verdict 4). The ends are of two kinds:
  real (AX0) stage-9 jets (pole 1; F1..F5 finite) or points satisfying 14 of the 15 (AX0) conditions (pole 2; F1..F4
  finite, F5 simple pole) ([[b5b9aa4b|E_T(R) at the wall g = 0: two kinds of ends (M94)]]). Stage 10 sees the wall at
  leading order only through F5 and one row of Phi_6: k0 is invisible to all l_i at g = 0, the chain's first-order
  footprint on the read rows is x^3 y^2 z alone, and Res F5 = 2240 h s rho C on class 2, F5 -> F5(y0) + 2240 h s rho c'
  on class 1 ([[d6cc5cff|F5 at the wall g = 0 of E_T(R): residue 2240 h s rho C on class 2, F5(y0) + 2240 h s rho c'
  on class 1 (M99)]]). So a near-failure at this wall needs a common zero of F1..F4 on (AX0)'s stage-9 jets (Z_0,
  `rounds/R11/IDEAS.md` I82) where rho != 0; {rho = 0} and the pole-3 ends are that reduction's exceptional sets. Plan
  the edge through (AX0), not through more arcs.
- Pitfall (M99's referee): along an arc into the wall, compare a limit with the reference object at the end, its
  parameters followed along the arc, never with the object at the last point's parameters. (h, s) still move at
  |g| ~ 1e-5 and the (AX0) jet's F_i depend steeply on h (dF4/dh about -1.7e3, dF5/dh about -2e9 at 50437+): the jet
  at the last point's h faked "F4 has not converged" (M94's referee) and "1 - ratio about 1e3 |g|" (M99); with the jet
  followed to the end, F1..F5 agree to 1e-5..1e-3. For the odd sector (M, S, Pi) the reference object at a class-1 end
  is y0 + t k1, t = -30 c'/kappa_6, not y0: the escape's k0 part moves M on row 500 only, its finite k1 part moves M
  off Z (M103, numerical at four ends; U37's small q + 4hs marks ends with y0 in V).
- Scope: M40's model (M56's Q-model, free coordinates 0), invariant stage 9; the factor exact mod p at three parameter
  points (CLAIM for all), core[17] not examined; the shear chain exact; the escape structure proved under its
  hypotheses; the two kinds numerical on 21 + 28 half-arcs of M81/ARCS with bounded kernel-form point (19 + 26 distinct
  ends, 20 unresolved), F_i at 5 arcs and 17 class-1 half-arcs; the residue numerical at four class-2 ends, the class-1
  limit at two, rho != 0 at seven (no closed form); the pole-3 end not covered. Why the chain's footprint is one row
  (U35) is exact over Q ([[13108f34|The shear chain on the stage-10 rows: O(g^2) on the rows of F1..F4, 3600 g P5 on
  x^3 y^2 z (M97)]]). Not shown: an ideal-level statement at g0 = 0, the edges s, h -> 0 (I84), kappa_6 -> 0 over R,
  the 28 stretches whose kernel-form point grows.
- Evidence: exact (shear chain, two certified real (AX0) stage-9 jets with s != 0, U35), proved (escape structure
  where h s kappa_6 != 0: X52's Schur chart, ACCEPTED, with (N) from X45's exact residual, the referee's finding),
  CLAIM mod p (the factor), numerical (the classes, the F_i, the residue: two routes, 4e-7 and 3e-11 at two ends).
  Source: `swarm/M94/result.md`, `theorem.md`, `swarm/M94/REVIEW.md` (verdicts 1-12), `swarm/M99/PRIOR_ART.md`,
  `swarm/M99/REVIEW.md` (verdicts 1-7, Errors 1-2), `swarm/M103/REVIEW.md` (verdict 8), `swarm/X52/REVIEW.md`
  (verdict 4);
  added 2026-11-26 by the referee of M94, rewritten 2026-11-26 by the referee of M98 and M99; odd-sector pitfall
  added 2026-11-26 by the short referee of M103; (N) and U35 updated 2026-11-27 by the referee of X52

## Constructions, closed lines, near-axis

### K10. Porting vacuum statements and mechanisms to pressure
- Lesson:
  - Statements: with pressure the conclusion is axisymmetry, not nonexistence; two-generation finite type fails with
    free profiles; isodynamic jets satisfy the conditions to high order. Before a cluster campaign on a ported
    statement, search for exact low-stage counterexamples and add an isodynamic guard.
  - Mechanisms at the crossing: the odd sector keeps vacuum's shape and the profiles enter only through even
    coordinates ([[67e22ac9|Odd sector of the pressure jet system at the crossing has vacuum's shape (X46 check)]]),
    but the even side moves: the profile tails p1, l1, p2, l2 enter below stage 10. M96's re-centring container
    {S_L v = 0} is expected to localise (non-empty, with proper image in the d parameters) only at a stage where
    f < k <= f + d (f: fibre of the even cover; k = f + d gives a finite set). Here k is the odd cokernel relative to
    stage L - 1 (a stage-L jet already has v in Pi_(L-1)), and it is a codimension only if S_L v has full-rank
    differential at its zeros: generic rank S_L = 2 alone does not give it (S = diag(a, 1), v = (1, 0) imposes only
    a = 0). In vacuum that is stage 9 (f = 0, k = 2, d = 3: the curve E_T). With pressure stage 9 has f = 4 (the
    container is dominant) and stage 10 has f = 0 and k >= 8 > d = 5 where rank C9^p >= 26 (expected empty): the top
    odd block at the crossing is z-free, so rank C10^p <= 34 and coker C10^p >= 10. So the Cramer rule gives (AX_p) no
    container and no fewer parameters: do not launch it to lower A_p's price. Even in vacuum the container did not
    make (i) cheaper (K63, K71).
- Scope: statements: X36 (exact counterexamples to (B_p) below stage 9 and to vacuum-form (R*_p) at stage 14), X24.
  Not needed for (AX_p): an isodynamic jet has F = F(psi), so F'(x0) = 0 at the crossing (a = 0) and
  K(x0) = F'(x0)/(2F) = 0, which its normalisation K(x0) = 1 excludes (Theorem A_p assumes F'(x0) != 0; proved, one
  line, M100 REVIEW verdict 11). Mechanisms: R11 I102 for (i) and the (ii-a) first target (chart B and (ii-b) have
  v = 0, so re-centring is silent there). For a fixed profile 2-jet a stage-9 container of dimension 3 exists, but no statement of the
  project fixes the profile, and stage 10 fails there on a curve anyway. The pressure Lemma 1 has vacuum's form
  (v_P + v_u = g0 s0, so v^p != 0 on (i)'s scope; [[6770bf8b|Velocity of the odd second jet with pressure: M40's
  Lemma 1 in vacuum form (X46 referee)]], exact, one engine). Not shown: the pressure odd ranks beyond the top block
  (no engine), generic Pi10^p = 0 (it follows if rank C10^p = 33, vacuum's value), the pressure Theorem 2 (sketched
  in outline by X52, `mechanism.md` Sec. 6; the pcross dictionary unchecked).
- Evidence: statements exact over Q. Mechanisms: heuristic count; the shape is accepted in outline (from M19's Lemma
  1), the tail counts CLAIM (mod p at three primes, pcross over dual numbers), the pressure Lemma 1 exact (sympy, the
  referee's own), the top block and the count criterion accepted in outline (a hand computation; X52 REVIEW verdicts
  8-9). Source: X24, X32, X36 `result.md`; M24 Lemma 1G; `swarm/M100/REVIEW.md` (verdict 11);
  `swarm/X46/PRIOR_ART.md`, `swarm/X46/REVIEW.md` (verdicts 1-5, 12); `swarm/X52/REVIEW.md` (verdicts 7-9); added
  2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-26 by the referee of M100 and 2026-11-27 by the referees
  of X46 and X52
- Reopen if: a pressure odd engine shows generic Pi10^p != 0 (rank C10^p = 34, the top block's maximum, with
  rank M10^p <= rank C10^p + 1, so that E_10 has codimension <= 1).

### K11. Near-axis expansions: floors and orders
- Lesson: Exact vacuum fields optimised near precise QA stall at a floor scaling with the minor radius (about rho^3 to
  rho^4): the Garren-Boozer obstruction, not an optimiser limit; more "make it exact" runs in these basins measure the
  same floor. In the formal expansion about closed axes, third order is no obstruction with pressure (certified closed
  non-planar axes pass it); known explicit families die at order 4-5, family by family; no global sign / Fredholm
  argument was found.
- Scope: one stellarator-symmetric QA basin (L1, M5, M13; QH not validated); X28's hierarchy (regular closed axis);
  vacuum third order on closed axes open (periodic orbits of M23's 7-number flow).
- Evidence: numerical (floors); certified / exact over Q (X31, X30, X34). Source: L1, M5, M13, M23, X28, X31 `result.md`;
  added 2026-11-18 (extraction from rounds 1-7)
- Reopen if: a basin where the floor decays with resolution at fixed radius; a structural argument at order >= 4.

### K12. On closed-line surfaces weak QS (W) is not Boozer QS
- Lesson: When all lines of a surface close, the definitions split: (W) triple product < (B) Boozer < (S) one-system.
  The closed-toroidal-line branch around a regular axis with |B| varying on the axis exists only in (W): Boozer QS needs
  |B| constant on a regular axis. Five lanes (L2, M7, X1, X14, M44) worked on this branch.
- Scope: definitions and axis condition proved (C1, L4 Lemma 2); finite closed-line zeros certified (X1, X14), no
  periodic axis. M44: the B_phi = 0 symmetric corner is obstructed at r^5 (K50); M7's planar S4 number is not a
  floor (K24).
- Evidence: proved + computer-assisted. Source: C1 `NOTES.md` R2, R8; L2, M7, X1, X14 `result.md`;
  added 2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-20 by the round-8 knowledge review
- Reopen if: aiming at a (W)-only example (the user, 18 Nov: interesting, though not an answer; nonexistence is
  wanted for (B), `PROBLEM_STATEMENT.md`); a non-resonant closed-line branch in form (B).

### K13. Constructions: published families, ansätze and brute force gave only symmetric solutions
- Lesson: Every published exact non-symmetric equilibrium tested is not QS, in the Boozer form AND in the weak form
  (W); simple geometric ansätze reduce to symmetry by short exact arguments; enumerating finite ansätze with LM +
  deflation returned only symmetric or isodynamic solutions. Do not rescan these, in either form. A new ansatz must
  exclude symmetric solutions by construction and be calibrated (K24). Cheap first screens: for (B), |B| constant on a
  regular axis; for (W), B0 constant, or B0 varying with lines closing after one turn and curvature 0 at the extrema
  of B0; with all lines closed, every line of a surface has the same max and min of |B| (and Bmax - Bmin is a flux
  function).
- Scope: Landreman, Issan et al. (two papers), López, Sengupta families; affine u, planar lines, gluing, central-force
  orbits, Salat-Kaiser seeds; C3-C5 brute force (float64). (W) was tested too: López for any surfaces (C7 Lemma 3),
  Landreman iota = 2 and Issan family 1 (round 1: (W) forces axisymmetry), Issan's N-period families (Bmax - Bmin not
  a flux function), GLT's class (C1 R4). The round-1 rejections by "|B| not constant on the axis" were Boozer tests.
- Evidence: numerical + proved by hand. Source: `reports/quasisymmetry.tex`, `reports/quasisymmetric_search.tex`; C3,
  C4, C5 `NOTES.md`; C7 `harmonic_morphism_class.md`; the (W) audit in `swarm/M44/PRIOR_ART.md` (prior-art check);
  added 2026-11-18 (extraction from rounds 1-7); rewritten 2026-11-20 by the round-8 knowledge review
- Reopen if: a new published exact family (screen it first with `qslib.acceptance`, reading `triple` for (W)).

### K17. Degenerate branches are closed except at named gaps
- Lesson: Isodynamic-type and degenerate branches are closed by proofs (|B| constant along closed lines with grad p !=
  0; B.grad B = 0 with closed curved lines; vacuum with B.grad|B| = 0; non-degenerate zero-field axis; rank-one
  stratum; gluing). Lanes there should aim only at the gaps: degenerate axis B = O(r^m), smooth non-analytic fields,
  shells without axis, flat or rank-zero cores.
- Evidence: proved (refereed). Source: `reports/quasisymmetry.tex` "Branches closed by proof"; C1-C3, C7, C8, X10;
  added 2026-11-18 (extraction from rounds 1-7)

### K50. The symmetric corner of the closed-line (W) branch is obstructed at r^5
- Lesson: L2's (W) branch (B0 varying, closed lines) does not bifurcate by a first-order bending from an
  axisymmetric B_phi = 0 bumpy cylinder whose B0 is non-constant with a critical point (every periodic B0): the
  r^5 conditions have no common zero at any extremum. Perturbing mirror fields this way gives no (W)-only example.
- Scope: bending leading term (m = 1, A0 != 0), through r^5. Exact at extrema, mod p at inflection points.
  Monopole profile B0 ~ (z - z0)^-2 passes r^5. NOT shown: g'g'' != 0 throughout, constant B0, B_phi != 0 bases,
  A0 = 0 or m >= 2 leading terms, finite c_a, any torus at finite N (c_a -> 0 is impossible for a closed axis at
  fixed N).
- Evidence: proved, computer-assisted (referee ACCEPTED). Source: M44 `theorem.md`, `REVIEW.md`; added 2026-11-19
- Reopen if: a straight-axis symmetric base with B_phi != 0 (shear-free integer rotation per period), or a
  non-axisymmetric straight-axis (W) limit.
