Last updated 2026-11-28 20:12 by M117 (Claude Opus 5.5): replaces knowledge/INDEX.md and its five companion files

# Lessons

Lessons that would change a future decision: tool pitfalls, methods that worked or failed and why, mathematical
lessons that are not results (those live in the graph). Not repeated: `rules/COMMON.md`, `rules/CLUSTER.md`.
IDs point to `swarm/<ID>/` (`REVIEW.md`, `result.md`).

**Rewrite-only:** a new lesson replaces or edits a line; nobody appends. Lines keep their K numbers (next free K94).
The old knowledge base (full entries with scopes and sources, the ledger of attempts per open statement, the review
log) is in commit 1c3e235: `git show 1c3e235:knowledge/methods.md`, likewise `mathematics.md`, `process.md`,
`attempts.md`, `review_log.md`, `INDEX.md`.

## Tools

- K39, K44, K85. Beyond the lint rule: master still misreads a few forms, the linter cannot see a generator bug in
  valid syntax, `-q 1` crashes; read `-P 1` only through `Answer.parametrization()`. (M84, M91)
- K60, K81, K83, K89. `-m 300` removes stalls on dense cores but cost time on a plane; judge progress by CPU time
  (the log is block-buffered). Master is 3-6x faster, a constant that moves no wall; Groebner.jl traces did not pay.
  Direct calls need `OMP_WAIT_POLICY=PASSIVE` (12-22x slower on AMD nodes otherwise). (M48, M84, M91)
- K82, K90. DMTCP restores only on the same CPU type; request 2.4-2.7x msolve's peak and room for a second image;
  `--interval` cannot change a running job; reads from other nodes bump copied images' mtimes. (M84, M88)
- K31. Silent Singular traps: `x^2/3` is `x^(2/3)`, an ideal can shadow a ring variable. "Fails at N GB" under
  `ulimit -v` measures no memory; JAX needs `MALLOC_ARENA_MAX=2`; the workstation suspends: report CPU time. (M82, M90)
- K40. A shared library is a common mode: keep one leg of a decisive check off qslib. Fault-inject every checker
  (Singular on stdin prints VERIFIED after an error). (M39, M51, M90)
- K69, K37. `git add <dir>` skips ignored `*.out`, `*.log`; a cited run's inputs belong in git too. "COMPLETED" jobs
  can hold empty answers: read every target's output. (M52, X40)

## Formulation and Gröbner bases

- K18. Structure first: multi-parameter runs without a reduction stayed undecided at 128-380 GB for 11-48 h;
  reformulated (monomial pivots, split charts, weights) they took minutes to hours: reformulate, do not resubmit.
- K19. Eliminate fraction-free with constant pivots (others are guards); no dense cores; append proven targets
  (6-10 h became 1 s); lines before planes; never a row subset chosen at points. (M27, M35, M52)
- K42, K58, K59. Pick pivot rows by block structure so every pivot is a constant times a parameter monomial, promoting
  a guarded coordinate to a parameter; log each `cleardenom` content as a guard; specialise the symbolic core, never
  rebuild at a point (a rebuilt chart can split on another factor). (M48, M50, M52, M64)
- K43, K61. Adapted coordinates: charts on the non-zero normal coordinate drop the symmetric component without
  saturation (12 min against 7.7 h); for (AX_p), h^ and c0 make (c0, p0)-planes cost 30 s. (X37, M47)
- K70. Kummer weighting is sound for any variable and decided every plane DRL could not. A line gives the sign of the
  gain, not its size or the best guard weight; vdim scales by prod w: controls in DRL. (M60, M104-M106)
- K63. Price a parameter direction on a line and a plane first (60-90x, then 400-1000x on M60's core); DRL on (AX)(i)'s
  full system or a plane is closed. (M51, M88, M106)
- K64. Control for a `[1]` on a line: stage L-1, or it plus one polynomial outside I_(L-1); a planted point tests only
  input and output; a factor shared by two orders can be an artefact. (M51, M69)
- K62. Interpolated exports: measure the degree on a line moving every parameter; check off the grid. (M47)
- K9, K92. Counts choose the stage, never emptiness (wrong at least 8 times): count at a random point with the
  exporter over dual numbers, after imposing forced zeros. (M64, M100)
- K7. Finite statements holding on random slices at their first stage L failed at exceptional parameters where L+1
  held and was cheaper: plan L+1. ((AX) family; heuristic)

## Certificates and lifts

- K22, K23. An exact rank needs no Gröbner basis (a minor mod p below, a family above). Whole-system lifts over Q
  time out: reduce, then certify (unit subsets, SLPs, restricted supports, minors). (M43, M44)
- K65. One parameter over Q: fixed-support certificates, gcd over two column orders; orders of one family share
  factors; the support, not a rescaling, sets the size; Pade needs two independent weights. (M53-M55, X38)
- K67. Two parameters over Q: three bivariate certificates and local intersection bounds (M57, M59); mod p, line
  identities make a plane certificate (X38); three: no method over Q. A Cramer circuit's det vanishes on every zero
  family with theta != 0. (X47, X56)
- K75, K77, K80. Without a plane basis: pencil norms and proper models over Z_(p) (X41), background linearisation
  (M75, M76), l-adic Newton polygons for an unlocated finite set (M80). Sufficient only.
- K53, K56. Escape uniformly in parameters: compare one embedded length with its generic value, bounded below by a
  rational dual basis verified as identities. (M46, M49)
- K72, K78, K86. Generator-level leading systems only exclude (a decided plane's say nothing about its edges); escape
  and limits are ideal-level: bound local generators in the total family, not a frozen slice. (X40, M78, M87)
- K84, K93. A `[1]` mod p excludes only jets integral above p (exact condition: X50), tested by thick-boundary
  Nakayama in family form or pointwise where the escape is affine. Three-parameter thick units hit 380 GB; the
  pointwise route stops at several unbounded directions. (M83-M86, M93, X45-X51)

## Engines and jets

- K57, K29. A second engine needs an independent exporter and elimination; given the first's pivot labels, compare
  polynomial by polynomial; equal vdim is no test; a stage-L claim needs a stage-L export. (M49-M62)
- K38, K27. Cheapest second engine: Cartesian residuals of a normal-form engine (symbolic when parametrised by line
  functions); build exports on the conditions as Taylor coefficients of one function. (M18, M35, M71)
- K55. (AX) is odd-even symmetric in (h0, g0, s0): half a census, even line eliminants. (M41, S1)
- K45. A jet-model "point" can be an affine family, changing on guard loci; models holding e7_4 = 0 are silently
  singular on s = 0. (M63, M92, M96)
- K91. CORE10's rows carry g h^a s^b: divide it out before any bound; compare an arc's limit with the end's object.
  (M94, M99)

## Numerics and sampling

- K20, K54. Slices and F_p statistics see only dominant components; a census with a positive control locates
  exceptional parameters (15-25 primes) but counts about one point per Q-component: never a size. (M36, M41, M68)
- K21, K46. Real points: Gauss-Newton on the unreduced system, then Krawczyk (also local ranks); high-stage jets need
  >= 50 digits; arb balls are unordered; certify with the parameters in the box. (M36, M56, M65, X55)
- K24, K25. Calibrate first (planted solutions, coverage, the Jacobian spectrum at a "floor"): about ten floors were
  withdrawn; searches at the first overdetermined stage drift to guard loci. (M7, M38)
- K26, K47. Truncated jets look non-symmetric (test degrees <= n - 2); follow a root across >= 3 eps before calling
  it escaping. (C5, M46)
- K30, K49. The surface-free test T is a filter, never an objective (L4); periodic linear problems: monodromy of the
  index-reduced ODE, kernels' codimension first (M45).
- K73, K79. Sizing what F4 cannot: a Newton branch mod p bounds a curve's degree below (M70); numerical monodromy
  collects fibre points, sized only from independent runs' overlaps (M79).

## Mathematics

- K1, K14. Searches from symmetric seeds return symmetric solutions (rigidity proved; open: E113 = 0, isodynamic
  seeds); without force balance non-Killing quasisymmetries exist locally: a proof must use it. (X15-X26, M14)
- K2, K3. Read non-symmetry from the low jet on U ("u not Killing" is not "B non-symmetric"); attack class (b) by
  the witness system, not det O_2. (X4, X7, M8, M9)
- K4, K15, K16, K48. Far from symmetry every route met the stage-10/11 core, nonlinear at levels 3-5: a Q5 lane must
  say how it handles it. (M4, M18-M28, M45, X16)
- K5. Axis points without symmetry: nothing at stage <= 9, nor its curve form; Theorem G needs (AXG'_10), not
  (AXG_10). (M36, M66, X55)
- K6. Look for a regular singular point (Lemma F made line statements one pointwise one); state finite statements
  with the theorem's scope (any finite stage, D_ell). (M25-M35, M65, X40)
- K8. Exceptional loci often have no real points: plan the real step. (M18-M26, X23)
- K66, K88. (AX)(i) over R has no real mechanism in D_ell; samples of E_T(R), E_A(R) decide nothing without
  completeness, and E_A is not small. (M65, M81, M92)
- K71, K28. Identities decide (i) off E_T only; M40's second-jet test is a filter, not a route. (M40, M63, M96, X52)
- K10. With pressure the conclusion is axisymmetry: seek exact low-stage counterexamples, guard isodynamic jets;
  M96's container gives (AX_p) nothing. (X36, X46, X52)
- K11. Optimised QA fields stall at the Garren-Boozer floor; explicit near-axis families die at order 4-5. (L1, X31)
- K12, K13, K17, K50. Published families fail QS in (B) and (W); ansätze and brute force gave only symmetric or
  isodynamic fields; the closed-line branch is (W) only; degenerate branches are closed except named gaps. (C1-C8, M44)

## Process

- K32, K33. Review scope, readings of computations and solver inputs (audits found no wrong refereed proof); for a
  reduction demand a case table and tests on the known real jets. (M17, X21, M26-M37)
- K34, K68, K36. A brief needs a deliverable and the allowed global hypotheses, every premise sourced (4 of 9
  round-9 briefs had a wrong one); texts for outside readers: a fresh test reader per draft. (R1-R9, M30)
