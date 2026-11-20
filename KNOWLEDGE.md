Last updated 2026-11-20 11:04 by the orchestrator (Claude Opus 5.5)

# Knowledge base: lessons across all rounds

What earlier lanes learned that should change a future decision: approaches that failed (with the exact scope of the
failure), methods that worked, pitfalls of tools and process. Not a list of results (those are in
`rounds/<current>/STATUS.md`) and not a history (that is in git, the lanes' `result.md` / `REVIEW.md` and the archives
in `rounds/R1-R7/` and `swarm/ORCH/referee_round*.md`; "referee" below = `swarm/ORCH/referee_round3.md`). Keep it short:
an entry earns its place only if a future lane or brief would be planned differently because of it. Prune entries that
are superseded. msolve pitfalls: `rules/LANE.md`; cluster operations: `rules/CLUSTER.md`.

Entry format (omit "Reopen if" when it does not apply):

    ### K<n>. <title in a few words>
    - Lesson: <one to three sentences>
    - Scope: <exactly what was shown, under which conditions; what was NOT shown>
    - Evidence: <proved / exact / CLAIM mod p / numerical / heuristic>. Source: <lanes, files>; added <date> by <agent>
    - Reopen if: <what would make the approach worth trying again>

K1-K37: added 2026-11-18, extracted from rounds 1-7 by three agents and merged by the orchestrator.

## A. Mathematics: approaches and their limits

### K1. Near symmetry everything is rigid
- Lesson: Perturbative, continuation and bifurcation searches from a symmetric QS equilibrium return a symmetric one;
  near regular symmetric data rigidity is proved (rank criterion + implicit function), and the exceptional symmetric
  data found so far carry no compact nested tori. Do not plan deformation searches from symmetric seeds.
- Scope: formal counts at Solov'ev, helical and other seeds (float), P1 Thm A, Thm C (M12, X2); X15, X17-X20, X22, X25,
  X26 (vacuum and MHS, analytic or formal). Open and relevant to tori: axisymmetric equilibria with pressure in X26's
  exceptional set E113 = 0; isodynamic seeds; X22's hyperboloidal pressure seed.
- Evidence: proved (refereed; X21 audit). Source: P1 `theoremA.md`; X15, X25, X26 `theorem.md`; reports/quasisymmetry.tex
- Reopen if: an equilibrium with nested compact tori in an exceptional set.

### K2. Measure non-symmetry by the right quantity, on U
- Lesson: "u not Killing" does not mean "B non-symmetric": exact all-order germs with u not Killing and B Euclidean-
  symmetric exist (X4, X7). Pose local questions on U = {G != 0, dF ^ dG != 0}, where magnetic symmetry forces u
  Killing; measure non-symmetry by the low part of the jet (base-point strain, Killing minors of the 4-jet; with
  pressure the strain of u/a(p)), since jets non-symmetric only in their top two levels exist arbitrarily close to
  symmetry (X15). Zero strain at a point cannot be excluded pointwise; it needs propagation along a curve (M22 Lemma 1).
- Scope: vacuum and MHS class (b); X10 for the rank-one stratum (regular axis, analytic).
- Evidence: exact + proved. Source: X4, X7, X10, X15 `result.md`; M22 `theorem.md`; referee X5, X7, X10

### K3. Class (b) is the whole non-symmetric problem
- Lesson: There is no hidden scalar condition to extract: the failure set of P1's rank route contains every
  non-symmetric solution automatically. Attack class (b) through the original system (witness system with force
  balance), not through det O_2.
- Evidence: proved in outline + exact mod p. Source: M8, M9 `result.md`; referee M8, M9

### K4. The general case far from symmetry: every route met the same core
- Lesson: Exact elimination (M18, X13), the structure of the stage-10 conditions (M21), frames / Cartan-Kähler (M20),
  near-symmetry (X15), non-isometric invariance (X16), restriction to curves, exterior differential systems, special
  strata and torus identities (M28) all lead back to the finite stage-10/11 core; the blocker is the nonlinear part at
  levels 3-5 (the 14-dim family of 3-jets reaching stage 9 has no parametrisation; from level 6 on everything is linear
  with explicit pivots). A new lane on Q5 must say how it handles that core.
- Scope: vacuum class (b) on U, formal jets; route assessments are heuristic, not impossibility proofs. Untested: the
  Newton form as a jet engine, the one-torus Cauchy problem: see K48.
- Evidence: reductions proved or accepted in outline. Source: M21, M20, M18, M28 `result.md`;
  `swarm/ORCH/vacuum_U_background.md`
- Reopen if: a parametrisation of the 3-jet family or of its real points; a positivity tied to the strain / umbilic
  discriminants; an argument using torus topology at the depth where flatness enters.

### K5. Pointwise statements at axis points without symmetry need stage >= 10
- Lesson: In the general vacuum case no pointwise statement at stage <= 9 at an axis point can hold: real stage-9 jets
  with strain and W != 0 exist (M36, certified), and Theorem G*'s hypothesis fails at L <= 9 on half-turn-invariant
  jets. Plan at stage >= 10 or use information along the axis.
- Scope: refuted (AXG'_L) for L <= 9 and (A*_9); not refuted (AXG_10), (A*_10), M37's Prop. F / Cor. F'.
  Non-extension of Y' jets to stage 10 is float evidence only.
- Evidence: proved (computer-assisted). Source: M36, M37 `result.md`; referee M36, M37

### K6. Lemma F: unique continuation at the crossing point
- Lesson: Where the axis crosses a symmetry line the line ODEs have a regular singular point; its indicial analysis
  replaced statements on whole lines with many parameters by ONE pointwise statement with fewer parameters. The most
  productive structural step of rounds 5-7; it carried over to zeros of W on the line and to pressure (same indicial
  factors; the price with pressure is one stage: (AX_p) needs stage 11, M35 REVIEW). When a statement
  on a curve has too many parameters, look for such a point first.
- Scope: stellarator-symmetric case only (needs the line and its parity). Not covered: zero order M >= 6, h(x0) = 0
  with M >= 2, g == 0 near x0; a statement for all M is impossible (helicoid fields, M34).
- Evidence: proved in outline (indicial tables machine-checked). Source: M25, M27, M34, M35 `theorem.md`; referee M27, M34

### K7. Isolated exceptional parameters at the first deciding stage: plan stage L+1
- Lesson: In all four cases tested, a finite statement decided on slices at stage L failed for ALL parameters at
  stage L on a finite set of parameter values and held at stage L+1, and the L+1 run was cheaper. State theorems and
  plan symbolic runs at L+1 from the start.
- Scope: (AX)(ii-b) on 16 h0 + g0 = 0 (<= 248 values at stage 9); (AX0)(ii) (1554 values of h at stage 9); (AX_p)(ii-b)
  (16 values of p0); X29's umbilic guards (M26); (AX)(ii-a) first target on 8 h0 + g0 = 0: stage 11 in X37's chart
  `[1]` in 125 s / 1.5 GB, stage 10 native 7.7 h / 172 GB (cluster). All mod p. Not shown: that L+1 always suffices.
- Evidence: CLAIM mod p; the pattern is heuristic. Source: referee M31, M34 addenda 2-3; M35 `result.md` 4.2; M26 A5
- Reopen if: a lemma needs the lowest stage: then eliminate to the parameters and certify the exceptional set (K23).

- Update (M41, 19 Nov): (AX)(ii-a) on h0 = 0: finite exceptional set at stage 9 (census hits at 8 of 15 primes, +- pairs,
  one jet each), none at stage 10 at the 57 primes tested; (AX)(i) on h0 = 0: stage 9 fails on what looks like a curve
  (about 1/p of sampled points, 7 primes), stage 10 holds at every F_p-point of 11 primes (M41, referee of M41).
- Update (M48, 19 Nov): for (AX0)(i), stage 9 fails on a CURVE in (h, s), not at isolated values: a stage-9 hit on every
  line s = 1, 2, 3 mod 101 and 103, and 14 hits in 16 rows mod 101. Stage 10 holds on the lines s = 1, s = 2, h = 1, h = 0
  (two primes) and at every F_p-point at 5 primes. Plan L+1 worked; the word "isolated" in K7's title does not cover
  this case.
- Update (M47, 19 Nov): with pressure, chart B of (ii-a) at stage 9 is non-unit at 100 of 101 F_101-points of an h^-line: a generic failure (the profile tails add unknowns), not isolated values. Stage 10 holds at every point of F_101 and F_103 and on the whole line over the closure (PB plus its pivot points, 65521). For pressure, plan chart B at stage 10 directly; the K7 route of appending the stage-9 eliminant does not apply.

### K8. Exceptional loci without real points are common: plan the real step
- Lesson: Several statements fail over C only on loci without real points (4h^2 + k^2 = 0 and similar), so a non-unit
  ideal over Q or F_p is often no counterexample. Plan from the start: eliminate to the parameters and show the
  eliminant has no real zero, or guard the positive form and prove the statement on the complement. Where reality is
  used, a purely complex-algebraic proof cannot exist.
- Scope: M18 (transfer rank), M22 R(9), M24 (B), X23, M26 (S0).
- Evidence: exact (two primes; X23 over Q). Source: M18, M22, M24, X23 `result.md`; referee M22, X23

### K9. Counts of conditions against unknowns are heuristic
- Lesson: "Overdetermined by k" and "a zero set of dimension d is expected" were wrong or unexplained in at least eight
  cases: conditions become dependent on special strata (symmetric jets, G = 0, W = 0, planar strata) or factor through
  few parameters. Every known zero of the vacuum stage-10 conditions lies on such a locus, so a rigidity proof must use
  the open conditions that exclude them (at least G != 0). Use counts to choose the first stage worth running (after
  linear elimination; profile tails count as unknowns, so pressure needs one stage more); compute the actual rank on
  the solution stratum before resting a lane on a count. Krull counts bound dimension from below only.
- Scope: L2/M7 vs X1 (closed lines), M3 vs M10, M16, M15, M19, X33, M32 vs M36; at the first zero-dimensional stage
  real solutions were present in every case examined (e.g. 55 real of 536 for (AX)(i) at stage 9).
- Evidence: record (refereed). Source: referee M3, M10, M15, M16, M18, X1, X8, M32, M36; M31, M35 `result.md`

### K10. Porting vacuum statements to pressure
- Lesson: With pressure the conclusion is axisymmetry, not nonexistence; two-generation finite type fails with free
  profiles; isodynamic jets satisfy the conditions to high order. Before a cluster campaign on a ported statement,
  search for exact low-stage counterexamples and add an isodynamic guard.
- Scope: X36 (exact counterexamples to (B_p) below stage 9 and to vacuum-form (R*_p) at stage 14), X24.
- Evidence: exact over Q. Source: X24, X32, X36 `result.md`; M24 Lemma 1G

### K11. Near-axis expansions: floors and orders
- Lesson: Exact vacuum fields optimised near precise QA stall at a floor scaling with the minor radius (about rho^3 to
  rho^4): the Garren-Boozer obstruction, not an optimiser limit; more "make it exact" runs in these basins measure the
  same floor. In the formal expansion about closed axes, third order is no obstruction with pressure (certified closed
  non-planar axes pass it); known explicit families die at order 4-5, family by family; no global sign / Fredholm
  argument was found.
- Scope: one stellarator-symmetric QA basin (L1, M5, M13; QH not validated); X28's hierarchy (regular closed axis);
  vacuum third order on closed axes open (periodic orbits of M23's 7-number flow).
- Evidence: numerical (floors); certified / exact over Q (X31, X30, X34). Source: L1, M5, M13, M23, X28, X31 `result.md`
- Reopen if: a basin where the floor decays with resolution at fixed radius; a structural argument at order >= 4.

### K12. On closed-line surfaces weak QS (W) is not Boozer QS
- Lesson: When all lines of a surface close, the definitions split: (W) triple product < (B) Boozer < (S) one-system.
  The closed-toroidal-line branch around a regular axis with |B| varying on the axis exists only in (W): Boozer QS needs
  |B| constant on a regular axis. Four lanes (L2, M7, X1, X14) worked on this branch.
- Scope: definitions and axis condition proved (C1, L4 Lemma 2); finite closed-line zeros certified (X1, X14), no
  periodic axis. M44: the B_phi = 0 symmetric corner is obstructed at r^5 (K50); M7's planar S4 number is not a
  floor (K52).
- Evidence: proved + computer-assisted. Source: C1 `NOTES.md` R2, R8; L2, M7, X1, X14 `result.md`
- Reopen if: aiming at a (W)-only example (the user, 18 Nov: interesting, though not an answer; nonexistence is
  wanted for (B), `PROBLEM_STATEMENT.md`); a non-resonant closed-line branch in form (B).

### K13. Constructions: published families, ansätze and brute force gave only symmetric solutions
- Lesson: Every published exact non-symmetric equilibrium tested is not QS; simple geometric ansätze reduce to symmetry
  by short exact arguments; enumerating finite ansätze with LM + deflation returned only symmetric or isodynamic
  solutions. Do not rescan these. A new ansatz must exclude symmetric solutions by construction and be calibrated (K24).
  Cheap first screen for any candidate: |B| constant on a regular axis; with all lines closed, every line of a surface
  has the same max and min of |B|.
- Scope: Landreman, Issan et al. (two papers), López, Sengupta families; affine u, planar lines, gluing, central-force
  orbits, Salat-Kaiser seeds; C3-C5 brute force (float64).
- Evidence: numerical + proved by hand. Source: reports/quasisymmetry.tex, quasisymmetric_search.tex; C3, C4, C5 `NOTES.md`
- Reopen if: a new published exact family (screen it first with `src/qsdiag.py`).

### K14. Without force balance nothing forces symmetry
- Lesson: Non-Killing strong quasisymmetries exist locally without force balance (C4 families; M14 refutes Conjecture
  T). A rigidity proof must use force balance; globally, on nested tori, frame symmetries of B/|B| are multiples of u
  (M14 Lemma F).
- Evidence: exact + proved. Source: C4 `NOTES.md`; M14 `result.md`, `lemma_tori.md`

### K15. Integral identities and low-order sign arguments
- Lesson: A flux-torus identity valid for all deformations is pointwise modulo a divergence and adds nothing at
  symmetric seeds; no identity of differential order <= 2 in u gives a sign (the obstruction sits at about the 8-jet).
  Only geometric scalars are periodic on a torus (quantities built from x_psi are quasi-periodic).
- Scope: M4 (proved; exact mod p on 9 seeds), P2, C6. Not shown: nonlinear identities on class-(b) backgrounds.
- Evidence: proved + record of failures. Source: M4 `identity.md`; P2 `identities.md`
- Reopen if: an identity built for class-(b) jets, or a multiplier search at order >= 8.

### K16. Ansätze invariant under non-isometric groups give no tori
- Lesson: Solutions equivariant under a homothety, spiral similarity, or an isometry with chi-scaling have no compact
  regular flux surface (X16 Thm 9); such ansätze can only serve the local germ question.
- Evidence: proved. Source: X16 `theorem.md`, `result.md` Sec. 5
- Reopen if: only for Q5: translation germs with kappa != 0 (X16 Thm 12).

### K17. Degenerate branches are closed except at named gaps
- Lesson: Isodynamic-type and degenerate branches are closed by proofs (|B| constant along closed lines with grad p !=
  0; B.grad B = 0 with closed curved lines; vacuum with B.grad|B| = 0; non-degenerate zero-field axis; rank-one
  stratum; gluing). Lanes there should aim only at the gaps: degenerate axis B = O(r^m), smooth non-analytic fields,
  shells without axis, flat or rank-zero cores.
- Evidence: proved (refereed). Source: reports/quasisymmetry.tex "Branches closed by proof"; C1-C3, C7, C8, X10

### K41. Generic validity of (AX)(i) by properness at a slice: blocked at one orbit at infinity
- Lesson: "(i) off a proper algebraic set" follows from the exact slice p0 plus properness of the stage-10 family
  over p0 (M42 Lemma 1). That hypothesis is equivalent to "p0 is not in the closure of E", and checking it needs
  ideal elements polynomial in (h0, g0, s0). In the coordinates (s1, s2, nr2, nr3, ni2), the B-faces
  (B = (2, 4, 1, 3, 2)) of the core vanish on two 2-dimensional cones for every p. So weighted and toric (BKK) closures
  fail, and syzygy rounds at p0 leave one orbit O* (stage 10: two rounds). Do not brief more weight scans or MV
  reformulations. The live route is a local analysis at O* with p-dependence.
- Scope: the B-face structure is exact for all p; the weights {1..5}^5 (and {1..6}^5 with u = s1 + ni2) and the rounds
  are mod p at p0 (some at three more points). Not shown: that the closure of X10 (not X9) meets O* over p0.
- Evidence: exact (B-faces) / CLAIM mod p (rest). Source: M42 `theorem.md` Sec. 2-3, `REVIEW.md`; added 2026-11-18 by
  the referee of M42
- Update (M43, 19 Nov): the reduction to stage 9 (M43 Lemma 2) and an exact local residual lemma clear smooth persistent
  boundary curves (C5 in 10 s); round 1 fails at five pieces (z_axis, O*, z6, C1, z5), and O* is NOT the h0 = s0 sink (K47).
- Reopen if: the symbolic B-face decomposition shows that C2, C6, C3, C4 persist, and the local tests at the special points
  can be made uniform in p.

- Update (M46, 19 Nov): with the symbolic stage-10 core, everything at infinity over p0 except O* is cleared without
  weights (Lemmas R, E; ACCEPTED). At O*, (b10) is the single condition (O). Do not brief weighted regimes at O*. What
  remains is a generic lower bound of a local length (K53).
### K48. One flux torus: the first neighbourhood is not rigid at symmetric tori, the second is overdetermined
- Lesson: M28's one-torus system (G7) linearised at an axisymmetric torus is, per toroidal mode, a regular
  5-dim ODE on the poloidal circuit (kernel = ker(M_k - 1)). It is injective on generic Solov'ev tori (so V(B)
  has no mode-k element on any shell; the axis is not needed), but up-down symmetry makes kernels a codimension-
  one event: exceptional tori with a non-Killing kernel exist for every k = 2..6 tested. None extends to the
  second neighbourhood (10 equations for 9 functions), which is the known overdetermined Cauchy problem
  (M4's "5 for 4") again. No one-torus argument can rest on the linearised first-order system; G7 adds no new
  global input to Q5.
- Scope: linear, axisymmetric Solov'ev tori (c = 1/2, 1, 2, 4; psi + d z without reflection), k <= 6 for
  exceptional tori, k <= 9 at s = 1/4. Not shown: nonlinear non-symmetric first-order one-torus solutions
  (bifurcation at the exceptional tori open, small divisors); anything at non-axisymmetric tori; second-order
  rigidity for all k (M45 Conjecture R2).
- Evidence: Lemmas 1-4 ACCEPTED; exceptional torus k = 2 numerical to 1e-31 (three engines, one the referee's);
  the rest float64 CLAIM. Source: M45 `theorem.md`, `result.md`, `REVIEW.md`; added 2026-11-19 by the referee of M45
- Reopen if: a one-torus argument that uses the nonlinear structure, or a non-symmetric nonlinear one-torus
  solution that extends to the second neighbourhood.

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

### K63. (AX)(i) for all parameters by direct F4 on CORE10: the Q != 0 part is the wall
- Lesson: with Q the non-monomial factor of core[2]'s s2v-coefficient, chart Q = 0 decides coordinate lines in seconds
  and generic lines in minutes. But no plane fits in 3 GB, and the unsplit core (Q = 0 plus Q != 0) fails already on a
  coordinate line where Q = 0 takes 7 s. None of these lowered the F4 degree: equation subsets (stage 10 has rank 5
  modulo I_9), partial eliminations, substituting s1v, sign charts. A monomial rescaling of the unknowns, found by an
  LP on the Newton polytopes (x = m(h0, g0, s0) y on the torus), lowers the total degree from 27 to 21 and speeds a
  generic line 3x, but not the plane h0 = 3. Do not brief a cluster run of the full system or of a plane calibration;
  a successor needs a structural reduction of the Q != 0 part.
- Scope: msolve 0.11, 3 GB, 65521; the cluster was not tried. Same pattern as M48 (chart AN still running there, chart
  B 46 min) and M47 (plane 71 GB, no answer).
- Evidence: measured. Source: M51 `result.md`, `runs/results.jsonl`; `swarm/M51/REVIEW.md` item 8; added 2026-11-19
  by the referee of M51
- Reopen if: M48's chart AN (29629338) finishes and gives an AN/B cost ratio, or a formulation decides a plane of the
  Q != 0 part locally.
- Update (M60 referee, 19 Nov): the line failures were an artefact of DRL. In a weighted order (K70) the unsplit
  CORE10 decides (t, -7, 2) in 15 s and a generic line in 71 s. The plane wall stands: eight stage-11 formulations,
  DRL and weighted, at 3 GB (M60). Reopen criterion unchanged.

### K66. (AX)(i) over R: real transversal rigidity fails; only (R_A) is left, and it is not a sign statement
- Lesson: det S (2 x 2 Schur complement of M40's odd matrix) takes both signs on real invariant stage-9 jets with
  g s != 0, so no sign statement for det S on V_9(R) can give (i). M40's Theorem 2 needs only v not in Pi (R_A).
  Its failure set E_T(R) is cut out by two equations: proving it empty is a real-algebraic-curve problem with no
  known method (K18). Do not brief another rigidity or positivity probe for (i). E_T(R) can be searched by
  continuing det S = 0 in (h, g) and following sigma = det[v, k], but even its emptiness would not be provable.
- Scope: (h, g) = (1, 6), s in [3/5, 1]: two certified zeros (s = 0.97464, 0.81491), about 12 numerical crossings
  on 55 branches; v not in Pi at both (sin 0.20, 0.95). E_T(R) not searched. Supersedes "Real zeros of det M: open"
  in K28.
- Evidence: exact (interval arithmetic on M40's model over Q, rerun) + second engine (JetSys, 2000 bits). Source:
  `swarm/M56/result.md`, `REVIEW.md`; added 2026-11-19 by the referee of M56

## B. Methods and tools

### K18. Structure first, then computation
- Lesson: Every finite statement decided for all parameters was first made small by structure (Lemma F, adapted
  variables, the stage law K7) and then needed seconds to hours. Multi-parameter Gröbner runs submitted without such a
  reduction stayed undecided at 128-380 GB for 11-48 h, and more memory rescued none; what finished were
  reformulations (X35's toric form: 75 s / 1.7 GB instead of 34 min / 24 GB; M25's line variables). When a statement
  needs a run of (AX)(i) size with >= 2 symbolic parameters, brief a structural or formulation lane rather than adding
  cluster time; do not plan a proof whose last step is such a run.
- Scope: decided runs and undecided runs with sizes and times in `rounds/R1-R7/JOBS.md` (15-18 Nov). Fewer variables is
  not automatically smaller: degree and term count dominate (M21, M31).
- Evidence: job logs. Source: JOBS.md; referee cluster addenda; X35 `toric_equivalence.md`; M26, M27 `result.md`
- Reopen if: an F4 log shows convergence (degree stops growing, matrices shrink).

### K19. Formulation rules for exact parametric runs
- Lesson: (1) Generate the conditions without elimination, then eliminate linearly and fraction-free with constant
  pivots; pivots polynomial in one parameter only if recorded as guards and saturated. (2) Do not eliminate further
  into a dense core: few unknowns of high degree are worse than many of low degree. (3) Once a target is in the
  radical, append it as an equation before the next target (AXP2b: < 1 s instead of 6-10 h). (4) Before a
  multi-parameter job, run one-parameter lines locally to find the stage and any exceptional values
  (`swarm/M35/ax1.py --pelim 1`, eliminant via `--plast 1` and `msolve -e`; cross-check one root as a numeric slice).
- Evidence: measured. Source: M27 `result.md` Sec. 4 (`ax9_post.py`); M31, M36 `result.md`; M35 `ax1.py --pelim 1`

### K20. Sampling cannot exclude extra components
- Lesson: Random parameter samples, F_p-point statistics, fixed rational slices and Krull counts see only components
  that dominate the parameter space; a component over an image of codimension >= 1 is invisible, and a `[1]` decides
  only its slice. Test a pointwise statement with slices through a suspected component (>= 2 symbolic parameters), or
  search for components numerically first (K21).
- Scope: M32's evidence for (AXG'_9) (F_p statistics, slices G9c-e `[1]`) was consistent with a false statement: M36's
  real 3-fold Y' (image of codimension 2).
- Evidence: proved by example. Source: referee M32, M36, M37

### K21. Real points: Newton in coefficient space, then Krawczyk
- Lesson: To find real points of a jet variety, run Gauss-Newton on the unreduced bilinear system of Taylor
  coefficients from random starts, separate components by local nullity and the rank of the projection to the
  parameters, then certify a point by interval Newton / Krawczyk (Arb, mpmath). This gave a rigorous counterexample in
  one lane session where Gröbner bases were out of reach. Certificates prove one point or exclude one box, never a
  branch; full-row contraction fails where the Jacobian is rank-deficient at every zero.
- Scope: M36 (706 unknowns, 765 equations); X3, X12, X1, X14, M18, X27, X31 certificates. Homotopy continuation was
  incomplete (M31: 396 of 535 points).
- Evidence: proved (computer-assisted, refereed). Source: M36 `cert9.py`, `jetsys.py`; X3 `certify9.py`; X12, X14, M18

### K22. Exact ranks without Gröbner bases; what mod p cannot say
- Lesson: An exact rank at a rational point needs no Gröbner basis: a non-zero maximal minor mod one prime bounds the
  rank over Q from below, an explicit solution family from above; the gcd of two minors over Q locates exceptional
  parameters. Mod p, "small" rationals (1/1000) are arbitrary field elements (they say nothing about the limit), and
  positive quantities (|B|^2) can vanish at small primes.
- Evidence: exact. Source: X15 `certify_ranks.py`, X21, X23; referee M1, M12, X2

### K23. Exact certificates over Q: what worked
- Lesson: Whole-system Singular `lift` / `liftstd` over Q almost always timed out, and CRT reconstruction did not
  converge. What worked: (a) lift only a minimal generator subset that is already unit mod p (M34: 5 of 19, 97 s);
  (b) fraction-free elimination as a straight-line program, chart by chart, two independent checkers (M31); (c) exact
  resultants with degree bounds (X30); (d) for one parameter t, lifts over Q(t) in several variable orders, gcd of the
  targets (M22/X34: c(4k-13)^4); run time depends strongly on the order (M31 LD: 1.8 h vs > 11.5 h). Reduce first,
  certify after. (e) Restricted-support lift: cofactor supports from a Singular `lift` mod p, then the restricted linear
  system solved exactly over Q (flint, Dixon) and verified (M43: 18 polynomials in 5 variables at p0, 2913 x 3071, 70-160 s,
  where Singular `std` over Q gave nothing in 600 s). Checker pitfall: Singular reading stdin continues after an error and still prints VERIFIED; read the
  full output and test every checker by fault injection.
- Evidence: proved (certificates refereed). Source: M31 `theorem.md`, `result.md` Sec. 4; M34 `cert_subset.py`; X30
  `certificate.md`; X34 `result.md`; `swarm/M31/cluster/lineD_gcd.py`

### K24. Calibrate before reading a numerical result as evidence
- Lesson: About ten times in rounds 1-3 a stall was read as an obstruction (or a decrease as progress) and withdrawn.
  Before posting a floor or "no solution": run the solver on a planted or known solution of the same system, double
  resolution and validate on independent points, recompute projectors at each point, report the baseline hit rate.
  For multistart searches report coverage (Good-Turing f1/n, minima clustered modulo the full symmetry group) and
  calibrate with planted isolated and positive-dimensional zeros using the same objective, walls and start mode: hit
  rates differed more than 30x between plants, so a pooled rate overstates sensitivity. A "positive minimum" needs
  converged mixed-precision runs.
- Scope: L5, L1, P2, L4, M5, M13, M15, M16 corrections; M38 + MS10a (f1/n = 0.60; 5 of 17 isolated plants never hit).
- Evidence: record (referee-confirmed). Source: referee M2, M5, M13, M15, M16, M38 and its cluster addendum; M38 `result.md`

### K25. Numerical searches drift to the degenerate loci
- Lesson: Searches for non-symmetric jets at the first overdetermined stage (vacuum stage 10, MHS stage 11) all ended
  undecided: they land on the symmetric locus or drift to the guard boundaries (G = 0, dF ^ dG = 0, W = 0, magnetic
  symmetry, small strain), where residuals fall without a solution. Normalise grad p != 0, deflate isodynamic and
  Killing (up to a flux-function factor) solutions and magnetic symmetry, report the distance to each locus at every
  endpoint. Another search of this type is unlikely to decide: prefer exact elimination on slices, structure, or
  certified local exclusions.
- Scope: M16, X3, X12, M15, X5, X11, M18, M19, M38.
- Evidence: numerical. Source: those lanes' `result.md`; referee X7; reports/quasisymmetry.tex "Pitfalls met"
- Reopen if: a formulation where the guards are not attractors, with a calibration (K24).

### K26. Truncated jets look non-symmetric
- Lesson: A truncated jet solution is a symmetric solution plus free top-degree coefficients, so it looks
  non-symmetric (and rank counts look flexible) until the obstruction appears, at about the 10-jet of B at generic
  symmetric seeds. Test symmetry on degrees <= n - 2 only, promote candidates several degrees, prolong counts to N >= 10.
- Evidence: numerical + exact. Source: C5 `kill_by_degree.py`; C2 `NOTES.md`; reports/quasisymmetry.tex "Formal rigidity"

### K27. Stage conditions as Taylor coefficients of one function
- Lesson: On Z_{L-1} the genuine level-L conditions are the degree-(L-4) Taylor coefficients of one explicit function
  (vacuum: Delta(u.grad|grad chi|^2), M18 Lemma 1; MHS: M19 Lemma 1), linear in the strain (M21, X24). Build exports,
  objectives and searches on these instead of assembling and projecting the full system.
- Evidence: proved (accepted). Source: M18, M19, M21 `theorem.md`; X24 `strain_check.py`

### K28. Re-centring along the axis: stage L+1 tests from stage-L data
- Lesson: A stage-(L+1) jet re-centred along the axis gives a Zariski tangent vector of the stage-L variety (M32 Lemma
  5, M37 Prop. T). At the invariant jets of (AX) this is one test for (i) and for the nr2-half of (ii-a): the odd
  second-jet velocity (q + 4hs, -q + (g - 4h)s) must lie in Pi(y) = (dP, du11)(odd tangent space) (M40 Theorem 2).
  It decides a slice in seconds. Like any stage-L statement, it fails at exceptional parameters where stage L+1 still
  holds (K7). Use it as a pointwise filter or a support reduction, not as an all-parameter route. Only "stage L+1 =>
  test" is proved; re-centring along e_z sees 21 of the 28 stage-10 conditions.
- Scope: M40: (R) holds with every jet transversally rigid on 20 slices (two primes). (R_B) fails at stage 9 on a curve
  E_q (degree 336 on g0 = 6; two primes, two engines); (R_A) fails at (1,3,39) mod 53 (one small prime). Stage 10
  holds at every failure tested. Real zeros of det M: open.
- Evidence: proved (implications; M32, M37, M40 refereed); CLAIM mod p (rest). Source: M32, M37, M40 `theorem.md`,
  `swarm/M40/REVIEW.md`; updated 2026-11-19 by the referee of M40

### K29. Exporter cross-checks that discriminate
- Lesson: Comparing two exporters by the ideal at a point is weak when the expected ideal is linear. Compare the F_p
  span of each stage at random parameter values at two primes, and special exports (guard charts) with the symbolic
  export specialised. A claim about stage L needs an export of stage L alone (stage-(L+1) pivots relabel stage-L
  polynomials). Engines that divide by g0 cannot be used at g = 0.
- Evidence: referee findings. Source: referee M31; M34 `NOTES.md`

### K30. The surface-free test is a filter, not an objective
- Lesson: T = det(grad F, grad G, grad H) (F = |B|^2, G = B.grad F, H = B.grad G) is a cheap necessary test for
  fields without a flux label; normalise point by point (T scales like B^9) and check on independent points. Do not
  minimise it: lowering it raised the Boozer breaking eightfold.
- Evidence: proved + numerical. Source: L4 `lemma1_test_structure.md`; L1 `NOTES.md`; the round-1 screen `swarm/ORCH/screen.py` (removed 18 Nov, in git history)

### K31. Local tool pitfalls (beyond msolve)
- Lesson: Singular hangs under `ulimit -v` <= 2 GB (run it, like msolve, from the plain shell with an RSS watchdog,
  e.g. `msrun.sh` in M27/M35); JAX needs more than 2 GB of virtual memory; importing numpy before setting thread caps
  hangs multi-worker runs; `pkill -f <pattern>` kills the calling shell when the pattern is in its own command line
  (kill by PID); `from <other lane's module> import *` rebinds module-level paths; judge progress by CPU time.
  `swarm/sw run` sets a HARD memory limit (a script cannot lift it: M27's `_nolimit` fails silently); JAX on 4
  cores under 3 GiB aborts (4 of 4 runs in M39) unless malloc arenas are capped (`MALLOC_ARENA_MAX=2`;
  `qslib.acceptance` caps them itself); Singular reads `x^2/3` as `x^(2/3)`.
- Evidence: observed. Source: referee M32, M34; M27 `result.md` Sec. 4; M28, M35, M38 `NOTES.md`; M26 `result.md`
- Update (M50 referee, 19 Nov): Singular `continue` inside `for` skips the increment (endless loop); output redirected to a
  file is block-buffered (log with `write(":a file", ...)`); `division` by a non-monomial polynomial is quadratic in
  the dividend; `patch` is not installed on the workstation: use `git apply`.

### K38. A cheap second engine: Cartesian residuals of a normal-form engine
- Lesson: An engine that solves for normal Taylor coefficients in gauge-covariant variables can be checked at any level
  in seconds to minutes: rebuild polynomial fields from its coefficients, compute the PDE residuals in x, y, z and
  compare with the engine's conditions and line quantities (strain, witness). This is the second engine a one-engine
  `[1]` needs (`rules/COMMON.md`, Standards).
- Scope: identity at random rational sample points, not symbolic; done for M35's engine through level 10.
- Evidence: exact at sample points. Source: `swarm/M35/v3_cartesian.py`, `swarm/M35/review_checks/cart8.py`; added
  2026-11-18 by the referee of M35

### K39. Whitelist-lint every msolve input
- Lesson: msolve 0.11 silently misreads at least 15 input forms (table in `qslib/README.md`). A scan for known bad
  patterns (M31's `scan_ms.py`) missed three classes present in tracked files: fractions in characteristic p and
  parenthesised guards (X13), `+-` in characteristic 0 (X36: one extra constant 1 per `+-`). Write inputs with
  `qslib.msolve.write_input`, run them with `run_msolve` / `gen_solve.sh`, lint every other input before trusting it.
- Scope: msolve 0.11.0. The linter is conservative; it cannot see a generator bug that is valid syntax (a truncated
  file, a missing comma before a negative term: warnings only).
- Evidence: exact (probes pinned by tests; referee reran 30 probes and the full lint). Source: M39 `result.md` Sec. 2,
  `qslib/README.md`, `swarm/M39/REVIEW.md`; added 2026-11-18 by the referee of M39

### K40. A shared library is a common-mode failure
- Lesson: when two engines both write, run and read msolve through `qslib`, a bug in the writer, runner or parser
  confirms itself. For a decisive claim keep one leg off the library: solve at least one slice with Singular
  (`std` / `vdim`) from text written by other code.
- Evidence: heuristic (process). Source: `swarm/M39/REVIEW.md`; added 2026-11-18 by the referee of M39
- Update (M51 referee, 19 Nov): a leg written off the library still needs `qslib.msolve.lint_file` (K39). The referee
  of M51 wrote `zg*(guard)-1` by hand. msolve 0.11 read it silently and wrongly: `zg*(x+y)-1` with x = 2, y = 3 gave
  zg = 1. That gave one wrong `[1]` and one wrong non-unit before the lint caught it.

### K42. The (AX)(i) core eliminates with parameter-monomial pivots: lines through a slice are cheap and exact
- Lesson: through stage 9 every pivot of the elimination to (s1, s2, nr2, nr3, ni2) is a constant times a monomial in
  h0, g0, s0 (symbolic core in 8-16 s). The stage-10 unknowns a7v, ni7, nr7, s5v have pivots of the same kind on a
  random line. A full symbolic stage-10 core needs more than 3 GB; on a line through p0 the exact stage-10 core takes
  60 s. Use lines with exact elimination before planning symbolic jobs, and use the symbolic core (not slice
  polynomials) when a statement must hold for a family.
- Scope: (AX)(i), M31 exporter; stage 10 on one line only.
- Evidence: exact (stage 9), exact on one line (stage 10). Source: M42 `core_sym.py`, `REVIEW.md` (`core_line`);
  added 2026-11-18 by the referee of M42

### K43. Charts on the non-zero normal coordinate: the second target of (AX)(ii-a) in minutes
- Lesson: split a target pair by which coordinate is non-zero. On each chart, scale the non-symmetric jets by that
  coordinate and eliminate only with pivots that are monomials in the guarded variables. This removes the symmetric
  component without saturation.
  - For (ii-a) on r2 = 0, the coordinate is b1 = s1 + y2 ((16h + g) b1 = -g y2 at stage 5). The second target with
    (h0, g0) symbolic becomes 21 equations in 7 unknowns: [1] in 155 s / 1.15 GB.
  - The native system with nr2 appended timed out on one line (d23, 2.2 GB). Raw Singular on g0 = 6 gave nothing in
    10 min. On the h0 = 0 line the chart system lifts over Q in 44 s (9 multipliers).
- Scope: the second chart only. The first chart (r2 != 0, pivots g^k r2) did not decide g0 = 6 locally at stage 10 or
  11 (matrices < 5x smaller than native). It decided 8h0 + g0 = 0 at stage 11 in 125 s, where its stage-10 run gave no
  answer in 180 s.
- Evidence: CLAIM mod p (two primes, cross-checked); exact on h0 = 0. Source: X37 `second_chart_proof.md`,
  `generate.py`, `REVIEW.md`; added 2026-11-19 by the referee of X37
- Reopen if: the first chart is needed in another form (h0 = 0 with g0 symbolic, Open ends).

### K44. msolve 0.11 `-S` (F4SAT) does not saturate
- Lesson: with `-S` and `-g 1` or `-g 2`, msolve 0.11 returns the reduced basis of the first k-1 polynomials,
  unsaturated, with exit 0. Examples: (xy; x) -> (xy), (x^2 - x, y; x) -> (y, x^2 - x). With `-g 0` the output is
  empty. A non-unit `-S` answer says nothing about the saturation. Use an explicit inverse (Rabinowitsch).
- Scope: msolve 0.11.0 at 1073741827 and 2147483629, 4 toy ideals at both primes (X37) and 3 at 1073741827
  (referee). `-S` refuses 65521 and 32003. It segfaulted on both large (AX) inputs within 6 s.
- Evidence: exact (reproducible). Source: X37 `check_sat.py`, `runs/toy_saturation.txt`, `REVIEW.md`; added
  2026-11-19 by the referee of X37. Also belongs in the msolve pitfalls of `rules/LANE.md`.

### K45. In a reduced jet model a solution "point" can be a family
- Lesson: After constant-pivot elimination of the invariant stage-9 system, five even kernel coordinates of levels 7-8
  occur in no condition. Each solution "point" is therefore a 5-dimensional affine family of jets, and two of these
  coordinates enter the linearised odd matrix M. A pointwise test that sets them to 0 speaks for the family only after
  a check that the tested quantity does not depend on them. List the free coordinates, and repeat every pointwise rank
  test at random values of them.
- Scope: M40 `m40_point.full_point` (default 0), and likewise M32's det M. e7_4 and e8_6 enter the columns Pp, q11,
  o3_3. Independence of det M and Pi was checked at the orbits of 5 slices (mod 32003 and 53); it is not proved.
- Evidence: exact mod p at sample orbits. Source: `swarm/M40/REVIEW.md`; added 2026-11-19 by the referee of M40

### K46. Real invariant jets of high stage need exact or multiprecision arithmetic
- Lesson: The real invariant stage-9 jets of (AX)(i) are very badly scaled: the largest Taylor coefficient ranges from
  9e5 to 3e100 at (1,6,1). Float64 at them gives wrong ranks (27 for the exact 26) and spurious sign changes. Evaluate
  CRT-lifted rational models at 128-bit points or work at >= 50 digits. Follow an invariant quantity (the 2 x 2 Schur
  complement det S), not a determinant on columns chosen in float64: one such choice contained a column that is
  identically zero.
- Scope: M40's `m40_float.py`, `m40_real.py`, `t13_real.py` (float64) against `t17`, `t18` (exact, 50 digits) at
  (1,6,1) and (1,6,3/5).
- Evidence: exact against float comparison. Source: M40 `NOTES.md` (dead ends), `REVIEW.md`; added 2026-11-19 by the
  referee of M40
- Reopen if: a weighting of the jet coordinates by level brings the real jets to size O(1).
- Update (M56 referee, 19 Nov): what worked at real jets.
  - Tracking: exact evaluation of the Q-lifted model at dyadic points, arb at 400 bits.
  - Certificate: Krawczyk on X x T with T of width 1e-312 at 2000 bits, endpoint boxes inside X, the denominator
    bounded on X x T. At 400 bits the X x T version fails (cancellation in the monomial expansion).
  - Second engine: transport the jet by the model's parametrisation (lifted to Q) into M36's JetSys, check all
    residuals, recompute the determinant there (3.4 min for 7 points).
  - Choose pivots modulo p at the exact image of a rational point. Rounded arb midpoints broke the rank
    identities (rank 335 for 332), and arb_mat.det then returned only a bound with midpoint 0.
  - The interval version at 1e-301 boxes fails for the 334 x 334 full matrix, so use point evaluation there.
  - A pseudo-arclength tracker jumped sheets near folds: only certificates count.

### K47. A large root is not an escaping root
- Lesson: To find where solutions escape near a drop locus, follow one root across at least three eps and check that
  its B-norm grows like eps^-k. Taking "the largest root" at one eps can pick a static huge root. M42 did that: its
  "escape to O*" was a fixed root of B-norm 1.74e10; the real h0 = s0 escape goes to the orbit z5.
- Scope: stage-9 core of (AX)(i) on p = (1, -2, 1 + eps), eps = 1e-2 to 1e-4; other drop planes not tracked.
- Evidence: numerical (msolve roots, 60-digit Newton by the referee). Source: M43 `esc_num.py`, `esc_match.py`,
  `REVIEW.md`; added 2026-11-19 by the referee of M43
- Update (M46 Prop. 5, ACCEPTED, exact): sigma = (9g0 - 4h0)/(24 g0 h0^4)(s0 - h0)^2 + O((s0 - h0)^3), to the cusp z5 of
  the boundary cubic C2, for generic (h0, g0) on the plane, where the isolated orbit C3 merges. Stage 10 removes it at
  that order. Referee: 80-digit Newton at four points of the plane.

### K49. Periodic linear problems: kernel from the monodromy of the regular ODE; determine the codimension
- Lesson: Fourier collocation of the original index-2 DAE gave singular values drifting like 1/N (useless as a
  kernel test); the index-reduced regular ODE with a high-precision transfer-matrix monodromy converged to 26
  digits and located a kernel to 1e-45. A discrete symmetry combined with complex conjugation can make
  det(M - 1) real up to a known phase: kernels then come in codimension one (sign changes), not codimension two.
  Determine the codimension before reading "no kernel on a scan" as rigidity, or a found kernel as generic.
- Evidence: numerical, referee-reproduced. Source: M45 `onetorus.py`, `regular.py`, `hp.py`, `theorem.md`
  Lemma 3, `REVIEW.md`; added 2026-11-19 by the referee of M45

### K51. Certificates through minors when the system is affine in some unknowns
- Lesson: if E = M0(p) + M(p) o, a common zero puts (1, o) in ker M, so all maximal minors vanish. A Macaulay
  certificate sum c_S D_S^h = h^D in the few variables p (pivots mod a 62-bit prime, exact fmpz solve) took
  6-60 s where Singular std / modStd over Q gave nothing in 20 min. Two checkers that share the code producing
  the certified polynomials are one engine for that step: recompute the polynomials with another library.
- Evidence: exact (refereed). Source: M44 `corner/cert_minors.py`, `check_cert_sing.py`, `REVIEW.md`; adds to K23

### K52. Before quoting a least-squares floor, look at the Jacobian spectrum at the endpoint
- Lesson: M7's planar S4 "floor" 1.9e-6 on L2's branch was not converged: cond(J) about 1e11, 28 singular values
  below 1e-4, Gauss-Newton steps O(1) in them; a trust-region solver keeps lowering it (1.82e-6 -> 1.78e-6 in
  60 steps at M = 12, 9.0e-7 at M = 16). Planar S4 at finite c_a is undecided, leaning neither way.
- Evidence: numerical (float64), reproduced by the referee. Source: M44 `result.md` item 1, `spec.py`; adds to K24

### K53. Escape to a boundary point, uniformly in parameters: compare one embedded length with its generic value
- Lesson: At a boundary point z on persistent boundary curves, let L = length(c/I). Here c is the ideal of the
  reduced boundary curve germ (with tau) and I the chart equations.
  - If L(p0) is finite and L(p) >= L(p0) for generic p, no solution comes near (p0, z). Upper semicontinuity counts
    all branches and regimes at once, so no weights are needed.
  - L(p0) = 0, or L(p0) = 1 together with a rank bound valid for all p, settles the point outright.
  - L(p0) is cheap: exact rank A, truncated Macaulay dual spaces mod p (rigorous upper bounds, seconds) and Macaulay's
    bound. Local standard bases (Singular `std`, ordering ds) took more than 10 min even mod 32003.
  - The real cost is a LOWER bound of L at generic p, i.e. polynomial identities in p; sampling gives only evidence.
- Scope: (AX)(i) stage 10 over p0 = (1,-2,3/2): z5 (L = 0), z_axis, z6, C1 n C5 (L = 1) cleared. O* cleared (M49): L(O*(p0)) = 17 over Q, and an exact certificate
  dim D_7(I(p)) >= 38 over Q(h0, g0, s0) gives L >= 17 near p0. All of infinity over p0 is cleared, given (c).
  Positive control: L(z5) jumps 0 -> 2 on h0 = s0, where the stage-9 core escapes.
- Evidence: proved (M46 Lemma E, Theorem 1, ACCEPTED). Source: `swarm/M46/theorem.md` Sec. 2, 5, `REVIEW.md`; added
  2026-11-19 by the referee of M46

### K54. F_p census with a calibrated positive control: where a pointwise statement fails
- Lesson: To locate the exceptional parameters of a finite statement, test every F_p-point of the parameter space at
  many primes (stored symbolic export, mod-p pre-elimination with parameter pivots as guards, guard loci through the
  raw conditions: 0.2-1.3 s per point). A generic sign-symmetric Galois orbit shows F_p-points at 1 - e^(-1/2) = 39 %
  of primes (an S_n orbit at 63 %), so a negative needs 15-25 primes; components defined over Q give ~p^dim points.
- Scope: (AX)(ii-a) over F_p^2 at 25 primes and (i) over F_p^3 at 11 primes, stage 10 (2.2 M points, about 10^3
  core-h, no hit); controls (ii-b) stage 9 (56 of 143 primes) and (ii-a) stage 9 on h0 = 0 (8 of 15). Blind to orbits
  whose Galois group rarely fixes a point (regular action: 1/n per prime); a hit cannot be lifted pointwise (CRT works
  on a line eliminant). A census is evidence, never a proof.
- Evidence: CLAIM mod p (census), heuristic (reading). Source: M41 `result.md`, `census.py`, `REVIEW.md`; added
  2026-11-19 by the referee of M41

### K55. (AX) systems are odd-even symmetric in the parameters
- Lesson: M31's (AX) conditions are invariant up to sign under (h0, g0, s0) -> -(h0, g0, s0) with a_n, s_j, ni_n
  odd and nr_n even. Every exceptional set is symmetric (hits come in +- pairs), a census needs half the points, and
  an eliminant on a line through the origin is even (chart u = t^2 halves its degree).
- Scope: M31's exports (ii-a), (i), (ii-b) at stages 9-10; the u-chart did not make the h0 = 0 eliminant fit in 3 GB.
- Evidence: exact (supports; referee's evaluation check). Source: M41 `sign_symmetry.py`, `even_line.py`; added
  2026-11-19 by the referee of M41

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

### K58. Eliminations with parameter-monomial pivots: Singular over the parameter field
- Lesson: When every pivot is a constant times a parameter monomial, run the elimination in Singular with the
  parameters as the coefficient field, `ring (0,h0,g0,s0)`.
  - Substitute v = -rest/c exactly, then cleardenom after each step.
  - Log every non-monomial content that cleardenom removes; it removes such content silently, and each one is a guard.
  - Do not divide by non-monomial guards with t as a ring variable: that was far too slow.
- Scope: the full symbolic stage-10 core of (AX)(i) (55 c-jet-free rows, 18 pivots) took 113 s and 0.13 GB this way.
  The same core took 186 s and 1.8 GB with flint over Q[h0,g0,s0] on the cluster (CORE10), and more than 3 GB locally
  (K42). Not tried with non-monomial pivots.
- Evidence: exact (referee rerun, byte-identical core). Source: `swarm/M50/elim_line.py`, `REVIEW.md`; added
  2026-11-19 by the referee of M50

### K59. Promote a guarded coordinate to a parameter, eliminate top-down, specialise the symbolic core
- Lesson: if a guarded jet coordinate (here g_1, with hypothesis g_1 != 0) is affine in one unknown with a constant
  coefficient, add it as a parameter. The top-down linear elimination (M43's order) then needs only pivots of the form
  constant x parameter monomial.
  - (AX0)(i) at stage 10 became 17 equations in 3 unknowns, built in 85 s and 130 MB. In M34's formulation (g_1 free,
    with a Rabinowitsch guard) the same question timed out on the cluster at 11 h and 38 GB, and smallest-pivot-first
    did not finish in 595 s.
  - Decide lines by specialising the symbolic core, not by rebuilding with a parameter fixed. Fixing h first loses the
    monomial pivots: 5 unknowns, and chart Q != 0 undecided in 1700 s. The specialised core decides h = 1 in 33 s.
- Scope: (AX0)(i), model J, stage 10. The cost sits in h (h-degree up to 32): an h-line takes 30 s, an s-line 12-21 min
  and 2 GB, and the full chart Q = 0 took 46 min and 15 GB on 32 cores.
- Evidence: exact mod p (construction; the referee's rebuild is byte-identical); the `[1]`s are CLAIM. Source: M48
  `j48.py`, `theorem.md`, `REVIEW.md`; added 2026-11-19 by the referee of M48

### K60. msolve on dense cores: cap the pairs, do not trust a live log
- Lesson: on cores with dense rows, F4 rounds that select 1000+ pairs stall for minutes and gigabytes; `-m 300` removes
  the stall (chart Q != 0 of the line s = 1: `[1]` in 721 s, 2 GB).
  - msolve's log stays block-buffered even under `stdbuf -oL`. A healthy run that looked frozen for 9 min was killed.
    Judge progress by CPU time and read the log after the run.
  - For a second prime with `-l 44`, take one in (2^15, 2^16), such as 65519. Below 2^15 msolve silently uses `-l 2`,
    which was 3-4x slower here.
- Scope: msolve 0.11.0; M48's cores (stage 10, 5-7 variables).
- Evidence: measured (M48 `NOTES.md` 04:35 and 05:14-05:22). Source: M48; added 2026-11-19 by the referee of M48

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

### K64. Positive controls for a unit test on a line: stage L-1, or stage L-1 plus one polynomial outside I_(L-1)
- Lesson: the finite control for a stage-L `[1]` on a line is the stage-(L-1) core in the same chart, or that core plus
  ONE stage-L polynomial whose normal form modulo I_(L-1) is non-zero. Check membership first: CORE10's core[14] is
  (2h0 - g0) core[2], so "stage 9 + core[14]" is a curve, and it blew 2 GB. Run the control with the decided run's
  options. On (1, -2, t) both controls are finite and non-unit (1837 and 6024 points, 17 s and 214 s), where stage 10
  is `[1]`. A planted point (constants shifted) is solved in 0.05 s; it checks only the writer, the guard and the
  parser.
- Evidence: measured. Source: `swarm/M51/REVIEW.md` item 1; added 2026-11-19 by the referee of M51
- Update (M59 referee, 19 Nov): a stage-(L-1) control need not exist. For (AX0_2)(i) the stage-9 line systems already
  have no solution with g_M s != 0 (CLAIM, three lines mod one prime), so a factor shared by two orders' stage-9
  denominators was an order artefact, not an exceptional curve. Decide a shared factor by an elimination (seconds)
  before using it as a control.

### K65. One-parameter statements over Q: fixed-support certificates, two column orders, chains
- Lesson: a statement on a line (parameter t) that is `[1]` mod p lifts to Q cheaply as D(t) = sum C_i F_i in
  Q[t, x] (`swarm/M53/cert_line.py`):
  - cofactor support from one Singular `lift` mod p at a random t0;
  - pivot columns fixed by one RREF at a random t*;
  - the canonical solution as a power series mod 100-170 31-bit primes, then Pade and CRT;
  - exact checks (flint and Singular), then gcd(D_1, D_2) over two column orders.
  The identity is polynomial in t, so only the zeros of the gcd remain.
  - Column orders matter. Degree-ascending orders gave a D 2-3x smaller than the natural order. Non-guard factors
    can be shared by several orders (8t^2 - 7 by three, t^2 + 1 by five), so probe D mod one prime for several
    orders first (`order_probe.py`).
  - For several vanishing coordinates, certify them one at a time and set the proven ones to 0. The supports fell
    from 1295 to 120, 9, 3, 3, 3 unknowns.
  - Rational reconstruction with a common denominator L at 10^6 coefficients (L1CERT, 19 Nov): never recompute
    x L mod M over all entries when L grows (4 h timeout, > 150 GB RSS); go entry by entry, find new denominator
    factors by a bounded ratrec of y = x L (denominator <= 2^512, early-stopped Euclid), let only candidates that match
    the check prime enter L, and retry the entries that failed with the final L (a second pass). The true L can exceed
    half the modulus (5521 of 7409 bits, num + den up to 10304 bits): entries met before L is complete then fail, and
    balanced ratrec of x cannot recover them (all 21091 such candidates were wrong). With this, link 1 of (AX0)(ii)
    (1.4 M coefficients) took 16 min and 12.6 GB from 239 primes, and M53's largest link needs 28 primes instead of 45
    (same certificate hash). `swarm/M55/recon_fast.py` has it; M57's `recon_biv.py` has the old pattern (chunked, so
    milder).
- Scope: pivot systems up to 981 x 981. That is about 2 s per prime, certificates of about 90k rationals of about
  1000 bits, and 12 min and 0.5 GB on one core for both orders. The series files of such a link take about
  1 GB on disk, so delete them after recon. A first link of about 7000 unknowns ((AX0)(ii), M = 1)
  needs the cluster. Two parameters: K67.
- Evidence: exact (M53 Theorems 1 and 2, refereed). Source: `swarm/M53/result.md` "Method", `theorem.md`,
  `REVIEW.md`; added 2026-11-19 by the referee of M53; reconstruction item: measured (M53's link locally; L1CERT degasc
  on the cluster), added 2026-11-19 by the orchestrator (`rounds/R8/JOBS.md`, M55 rows)
- Update (M55 referee, 19 Nov): a third check of a cluster-sized certificate needs no cluster-sized tool: stream the
  JSON, recompute its content sha256 from the bytes, rebuild the rows from the export through the labels, and evaluate
  D rhs - sum C_i F_i at random points modulo fresh 62-bit primes (pure Python, about 1.5 min per 10^6 coefficients of
  10^4 bits; `swarm/M55/referee/ref_evalcert.py`). The gcd needs no factorisation: for monic D_1, D_2,
  gcd_Q = t^v exactly when v = min ord_t D_i and deg gcd(D_1, D_2 mod p) = v at one prime dividing no denominator.
  Every checker should print the content hash of the file it read.

### K67. Two-parameter statements over Q: bivariate certificates, closed by local bounds plus one resultant mod p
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
  - Pitfall: tangent cones compared after dehomogenising miss a common tangent along an axis; use Newton polygons.
    Parity (K55) makes face roots degenerate (strict transforms even in h).
- Scope: (AX)(ii-a) chart B, stage 10 (210 x 210 pivot systems); shared points: the origin, four points on
  g0 = 0, [0:1:0]. Two orders were not enough (29,110 common points mod p).
- Evidence: exact (M57 Theorems 1, 2, Lemma C; refereed). Source: `swarm/M57/theorem.md`, `REVIEW.md`; added
  2026-11-19 by the referee of M57

### K70. Weighted F4 by Kummer substitution: lines cheap, planes not
- Lesson: msolve has only DRL. Substituting x_j -> y_j^(w_j) for the unknowns gives F4 in a weighted order, and
  `[1]` is unchanged: K[y] is free over K[x], so J ∩ K[x] = I. Choose weights so that every unknown occurs in some
  weighted top form (`swarm/M60/wsearch60.py`).
  - On (AX)(i) it turned DRL failures at 3 GB into `[1]` in 5-70 s at about 0.2 GB on every line tried, at stages
    10-11, with three cores (M60's, CORE10, M50's).
  - It did not move planes (weighted degree 17-19, ~30k pairs at 3 GB). The in-plane generic line closes at the
    same degree in 9 s, so the plane's cost is the second parameter, not the order.
  - Controls: vdim is multiplied by exactly prod w_j. A K64 control at the decided weights is out of reach; use the
    vdim identity at small weights (CORE10 on (1, -2, t): 12048 = 2 x 6024).
- Scope: msolve 0.11, 3 GB, 65521/65519; (AX)(i) lines at stages 10-11. Not tried: Singular `std` in `wp` (slower on
  the h-line), the cluster.
- Evidence: soundness exact (algebra); runs CLAIM mod p. Source: `swarm/M60/result.md`, `REVIEW.md`; added
  2026-11-19 by the referee of M60
- Reopen if: a formulation removes the second parameter's cost (e.g. a generic-fibre certificate plus finitely many
  special lines, K65/K67), or a plane log converges.

## C. Process
- Update (M54 referee, 19 Nov): (AX)(ii-b) on 16 h0 + g0 = 0 was closed with the tool. Pivot system 581 x 581,
  0.65 s per prime; deg D 310 / 323; 34k / 59k rationals of up to 3700 bits; the whole proof reruns in 7 min.
  Lessons:
  - Probe the gcds of D mod p across order FAMILIES. All five degree-ascending orders shared a non-t factor of
    degree 88; degdesc and nat shared one of degree 224; degasc_rev with rev shared only t^7.
  - A reduced system taken from another lane needs its own reduction certificate. Replaying the generator inside
    M31's SLP class (guards = the pivots' parameters, claims = the other lane's strings) took 1 s, and M31's two
    checkers check it. With a guard on the target (s1), use it only inside the Rabinowitsch contradiction.
  - Calibrate the gcd test at stage L-1 (K64): on the stage-9 line system, the eliminant mod p (degree 248)
    divided both D.
- Update (M59 referee, 19 Nov): (AX0_2)(i) (45 equations, square 422) closed the whole (h, s)-plane locally in about
  6 core-h (three orders, 1.6-2.1e6 coefficients of <= 1060 bits, 47-60 primes). New closure techniques: a curve shared
  by every degree-ascending order (C7: two lines and a rational quintic) is stripped exactly and closed by
  one-parameter certificates on each component (for s = N(t)/Q(t) multiply each row by Q^(its s-degree), guard
  T2 (Q^B g_M) - 1, check that the parametrisation covers every affine point); shared singular points with a common
  tangent (i >= m m' + 1); face roots on edges with normal (k, 1) in the exchanged chart c = 1/tau; a third curve with a
  non-constant leading coefficient enters only through the gcd. Singular identity checkers on 0.4-0.6 GB scripts abort
  under `ulimit -v` 3 GB ("no more memory" at 0.3-0.4 GB RSS): run them with SW_MEM_GB=5.

### K32. Check scope and interpretation as hard as proofs
- Lesson: Two full second-referee audits (M17, X21) found no mathematical error in refereed proofs; the errors were
  overstated scope in summaries, briefs and slice reports, readings of computations ("these jets are class (b)",
  "never ends"), and solver-input defects. Spend review on hypotheses, scope sentences, the stratum a reading rests on,
  fixed or forced slice coordinates, and solver inputs; a second full audit of refereed proofs has low yield.
- Evidence: audit record. Source: M17 `audit.md`; X21 `result.md`; X9 `corrections.md`; referee M2, M9, M15, X5, X29

### K33. Reductions drop cases: case table and known real jets
- Lesson: Reductions replacing several finite statements by fewer ones repeatedly dropped a case or overstated an
  equivalence. With every reduction require (a) a table of all configurations and the statement covering each, (b) the
  direction of every implication between jet models and stages, (c) an evaluation of each new pointwise hypothesis on
  the known real jets before it is used (M32's invariant stage-9 jets, M36's certified jets, M18's stage-10 jets, X7's
  W = 0 family, helicoid fields).
- Scope: M26 (lost case "s = 0, g == 0" -> (S0)), M32 ("<=>" only "=>"), M37 (G* fails on M32's jets), M34.
- Evidence: refereed corrections. Source: M26 `result.md` Sec. 3; referee M32, M34, M37

### K34. A target lane needs a named deliverable and its allowed hypotheses
- Lesson: Lanes briefed to decide a global nonlinear question by search ("zero, positive minimum or degeneration")
  ended undecided (M15, M16, X3, X5, X11-X13); lanes with a named target (a lemma, a refutation, stated gaps)
  delivered. The decisive steps used global hypotheses that germs lack (compact regular flux surfaces,
  single-valuedness around the axis, closed u-orbits). A target lane needs a concrete deliverable, a stop criterion
  and the list of global hypotheses it may use.
- Scope: target lanes. Since 20 Nov (the user, `rules/ORCH.md`) a lane may also be an exploration lane with no
  required result; this lesson does not ask for a deliverable there, only that its brief says which hypotheses it may
  assume.
- Evidence: record. Source: `rounds/R1-R7/HISTORY.md`; X16, X19, X25, X26, M20 `result.md`

### K35. Restartable notes survive quota stops
- Lesson: Lanes stopped by usage limits finished after restarts from `NOTES.md` and committed files (X29, X30), and the
  restarts corrected earlier scope claims. Check quota before long lanes; re-check claims already copied elsewhere after
  a restart.
- Evidence: record. Source: `rounds/R1-R7/HISTORY.md` (X29, X30); referee X29, X30

### K36. Human-readable accounts: a fresh test reader per draft
- Lesson: For a text written for an outside reader, use a writer plus a test reader with only the target reader's
  background, a FRESH reader for each review, and a fact check against the referee reports; together they caught
  errors the writer and the first review missed.
- Evidence: one instance (M29, M30). Source: `swarm/ORCH/guide_factcheck.md`; M30 `review_2.md`

### K37. Keep lane-written job wrappers honest
- Lesson: Cluster jobs died on limits inside the lanes' own scripts (internal timeouts below the Slurm limit,
  `os.memfd_create` under the cluster's Python), and multi-target drivers carried on after an OOM, so "COMPLETED" jobs
  held empty answers. Run a wrapper once on a tiny input on the cluster, compare its internal limits with Slurm's, read
  every target's output, check the driver's target list against the statement, and record each generator's declared
  guards in the repository.
- Evidence: job logs. Source: `rounds/R1-R7/JOBS.md` (X32, X34, X36, AXP2b, UP rows); M26 `result.md` A5

### K57. A rerun of the same exporter is not a second engine
- Lesson: Recomputing a symbolic elimination on a line with the same exporter and elimination code (M49 for CORE10)
  guards only against a corrupted run. A second engine for a one-engine hypothesis needs three things:
  - an independently written exporter (K38 Cartesian residuals, or another model with a written map);
  - agreement of the raw ideals at sample points;
  - an independent elimination that checks the pivots.
  Brief for exactly that.
- Scope: hypothesis (c) of (AX)(i) (CORE10); M49's two-line comparison.
- Evidence: process record. Source: `swarm/M49/ccheck.py`, `core_line.py`, `REVIEW.md`; added 2026-11-19 by the
  referee of M49
- Update (M50, 19 Nov): done for CORE10 by M50 in about 1 h (a K38 exporter, its own c-jet elimination, then K58).
  Cores of independent eliminations are not proportional (2 of 19 here): compare them at the ideal level at random
  points mod p (std of the stage-9 parts; at stage 10 the span of the stage-10 polynomials modulo the stage-9 ideal).
  Equal vdim is no test: a one-coefficient fault kept vdim 536.
- Update (M53 referee, 19 Nov): two more forms of the same pitfall.
  - A row check "rebuilt through the generator path" that calls the same build function checks the
    serialisation, not the construction (`verify2_sing.py --x37` and `prior/build_q.py` both call X37
    `generate.build`).
  - "The exact export reduced mod p equals the mod-p export" must cover every polynomial the statement uses
    (guards, targets), at two primes, against the original script.
  A second engine on one slice took 1 min for (AX0_2) (M35 adapted variables + Singular).
- Update (M54 referee, 19 Nov): M50's e50 is a 1-second second engine for a qexp export at a point mod p: ideal
  equality at stage <= L-1 and <= L by Singular std, plus the statement itself (`swarm/M54/engine2_slice.py`).
  Faults must change what is tested:
  - +1 on a coefficient of a monomial that lies in the ideal is invisible; add a monomial outside it;
  - in an SLP, only steps on the claims' dependency path are tested (86 of 404 in M54's reduction).
- Update (M55 referee, 19 Nov): every export a statement uses needs its own comparison with the original script,
  fixed-parameter exports (h = 0) included (1 min there). When a stage-(L-1) system stands in for stage L, check that
  its equations are a subset of the stage-L ones.

### K68. A prior-art check that measures re-scopes most briefs
- Lesson: In round 8, 16 of about 20 orchestrator briefs were revised, re-targeted or re-ordered by their prior-art
  check, mostly because the checker measured sizes (support, degree, F4 wall, D) in under an hour: walled routes were
  dropped (M60: norms over the 536-cover, degree about 6000) and better leads found (M60: stage 11; M57: three
  certificates plus a closure lemma instead of the cluster). Treat a brief as a draft until its check has measured the
  first test; never skip the check for a new question. A fresh referee review that has just scoped a short follow-up
  served as its check (M49, M50, M54, M55).
- Evidence: record. Source: `rounds/R8/LANES.md` (rows M40-M60), `swarm/M4x-M6x/PRIOR_ART.md`; added 2026-11-19 by
  the orchestrator

### K69. Evidence that git ignores is not in the record
- Lesson: `*.out` and `*.log` are git-ignored (a LaTeX rule), and `git add` of a directory skips them silently. In round
  8, cited evidence existed only on the workstation: M55's Singular checks with fault controls (`runs/*.v2.out`), the
  L1CERT, OCERT and CORE10 cluster logs copied into `cluster_out/`, and M48/M50 logs named in NOTES and result files
  (23 cited files in all, 7 of them over 2 MB). Rule since 19 Nov (`rules/COMMON.md`): cited evidence goes to `.txt` or
  is force-added; `cluster_out/` logs are tracked. Referees: check with `git ls-files` that cited files are in git.
- Evidence: record (scan of ignored files named in tracked .md files, 19 Nov). Source: M55 finishing agent; ORCH
  commits; added 2026-11-19 by the orchestrator

