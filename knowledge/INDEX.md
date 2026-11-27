Last updated 2026-11-27 16:22 by the referee of X56 (Claude Opus 5.5): K67 (X56)

# Knowledge base: index (read by every agent at start)

Lessons that should change a future decision (approaches that failed, with their scope; methods that worked; tool
and process pitfalls) and a ledger of attempts per open statement. Lessons and attempts only, never results: results
and their grades live in the fact graph (`knowledge/graph/`; `swarm/sw facts render --index`, `show <id>`); the
knowledge files point to facts as [[id|title]]. History in git, the lanes' `result.md` /
`REVIEW.md`, `rounds/R1-R7/`, `swarm/ORCH/referee_round*.md`.

Use: read this index. Before relying on a lesson or planning against it, open its entry (scope, evidence, sources,
"Reopen if"). Before writing or checking a brief, read the statement's section of `attempts.md`; a brief names the
entries its lane must read in full. Files: `mathematics.md`, `methods.md` (Gröbner bases, msolve, charts,
certificates over Q, numerics, censuses, the cluster), `process.md`, `attempts.md`, `review_log.md` (knowledge
reviews; one row per entry kept, rewritten, merged or removed, with the reason).

Entry format in the topic files (omit "Reopen if" when it does not apply):

    ### K<n>. <title in a few words>
    - Lesson: <one to three sentences>
    - Scope: <exactly what was shown, under which conditions; what was NOT shown>
    - Evidence: <proved / exact / CLAIM mod p / numerical / heuristic>. Source: <lanes, files>; added <date> by <agent>
    - Reopen if: <what would make the approach worth trying again>

Rules: rewrite, do not append (no "Update" bullets; history is in git); change the index line with the entry; a new
entry only when none fits (next free K93); superseded entries are deleted, with a row in `review_log.md` (reason, what
superseded them, the commit that still holds the text); every index line states its scope. Tags: [AX] (AX)-family incl.
(AX0), (AX_p); [Q5] general case; [sym]; [W] closed lines; [constr]; [real]; [pressure]; [GB] Gröbner/F4; [msolve];
[cert] over Q; [num]; [census]; [engine] second engines; [cluster]; [tool]; [brief]; [review]; [git].

## Tool pitfalls that can silently falsify a result

- msolve 0.11 misreads at least 15 input forms SILENTLY (exit 0, plausible answer, often a wrong `[1]`): a number not
  first in its term (`z*16*x` -> `z*x`), a zero coefficient not first (`y-1+0*x` -> `y-1+x`), fractions in
  characteristic p, parentheses (also a hand-written guard `zg*(x+y)-1`), `**`, like terms, a variable twice in a
  term, `+-` (adds a constant 1), `2x`, `1.5*x`, `1e3*x`, `2*-x`, undeclared variables, coefficients >= 2^31 (first)
  or >= 2^63, exponents >= 65536, blank or comment lines, a non-prime characteristic, `x/2` in characteristic 0. Write
  inputs with `qslib.msolve.write_input`; lint every other input, hand-written referee legs included
  (`python -m qslib.msolve lint`; table in `qslib/README.md`). msolve master 0ae16f24 refuses 20 of these forms but
  still misreads like terms, a zero coefficient not first (also in characteristic 0, new), coefficients >= 2^31 /
  2^63, exponents >= 65536 and a non-prime characteristic (pinned by the master suite, M91): lint for both builds.
  The linter cannot see a generator bug that is valid syntax (a truncated file; a missing comma before a negative
  term is only a warning). K39, K40.
- msolve `-S` (F4SAT; 0.11.0 and master) does not reliably saturate: with exit 0 it returns the basis of the first
  k-1 polynomials on some inputs, the saturation on others, so a non-unit `-S` answer says nothing. Saturate with an
  explicit inverse (Rabinowitsch). K44.
- msolve `-l 44` is probabilistic: a `[1]` is sound, a non-unit answer is not; below 2^15 it silently becomes `-l 2`.
  Its log is block-buffered even under `stdbuf -oL`: a healthy run looks frozen (judge by CPU time). K60.
- A rerun of the same exporter and elimination is not a second engine; a row check "through the generator path" that
  calls the same build function checks only serialisation; two checkers that share the code producing the certified
  polynomials are one engine; two legs that both write, run and read msolve through `qslib` share its bugs. An export
  comparison must cover every polynomial the statement uses (guards, targets) and every export (fixed-parameter ones
  such as h = 0 included), at two primes, against the original script (skipped once in round 8, M55); a stage-(L-1)
  system that stands in for stage L must be a subset of it; compare independent pipelines after giving the second the
  first's pivot labels, polynomial by polynomial (exact, M62), else at the ideal level (equal vdim is no test: a
  one-coefficient fault kept vdim 536); a matcher that compares polynomials as a set passes a swap across stages.
  K57, K23, K40.
- Checkers that pass faulty input: Singular reading stdin continues after an error and still prints VERIFIED (read the
  full output; fault-inject every checker); Singular reads `x^2/3` as `x^(2/3)`, reads a ring variable G in `ideal G =
  ...` as the new empty ideal (`ideal I = I - 1` is (-1)) and replaces a non-prime characteristic by 32003 with a
  warning only (`qslib.singular`'s `ring` / `ideal` refuse both; hand-written script text is not checked); `cleardenom`
  removes non-monomial content silently (each one is a guard unless the quotient is already a row). Faults a test cannot
  see: +1 on a monomial that lies in the ideal, SLP steps off the claims' dependency path, x_i * (free monomial) under a
  closedness test. Every checker prints the content hash of the file it read. K23, K31, K58, K57, K56, K65.
- Controls and guards: a stage-L polynomial added to a stage-(L-1) control must lie outside I_(L-1) (CORE10's
  core[14] = (2h0 - g0) core[2] made a curve); a planted point checks only the writer, the guard and the parser; a
  factor shared by two orders' denominators can be an order artefact (decide it by an elimination). Every
  non-constant pivot is a guard: record it and saturate it; its locus is a separate statement. Split charts cover
  only if they split on the same factor: a chart rebuilt at a point or on a line can pick another factor by its size
  rule (M52's `chart.py --spec`); specialise the symbolic charts (`--at`) and compare the printed factors. K64, K19,
  K58, K59.
- Evidence that git ignores: `*.out`, `*.log` (and `*.pkl` under `swarm/`) are git-ignored and `git add <dir>` skips
  them silently. Cited evidence goes to `.txt` or is force-added; what a cited run reads (inputs, cluster helpers) must
  be in git too, or, over 2 MB, regenerable from git with a recorded sha256; referees check cited files with
  `git ls-files`. K69.
- Cluster jobs: "COMPLETED" can hold empty answers (internal timeouts, drivers that go on after an OOM, a wrapper that
  swallows the exit status); check a driver's target list against the statement; a job chained with `afterany` on a
  check also runs when the check failed (test for "CHECK OK"). Which engine computed: msolve master answers `-V` with
  0.11.0 (record build and binary: `Run.summary()`). msolve's `-P 1`
  output has a minus sign, reordered and added variables, and the radical's eliminant: `Answer.parametrization()`
  (K85). The checkpoint driver refuses another command on an existing `<outdir>/<tag>` (exit 4), but a directory
  started before 11-23 21:31 restores the old run whatever input, options or build a resubmission gives (one tag per
  command; since 25 Nov it refuses such a directory unless `MSOLVE_VER` is given). A run with every core busy can
  still be 12-22x slower than it should be: msolve master at 16 threads spin-waits on AMD EPYC 7352 nodes unless
  `OMP_WAIT_POLICY=PASSIVE` (qslib and the drivers set it since 25 Nov; jobs submitted before keep their
  environment), and runs into its time limit. `swarm/sw run` sets a HARD memory limit that a script cannot lift
  (`_nolimit` fails silently). K37, K62, K31, K81, K82, K85, K89.
- Workstation: `from <other lane's module> import *` rebinds module-level paths; `pkill -f` / `pgrep -f` match their
  own command line (kill by PID; wait loops: `rules/COMMON.md`, Setup); msolve called directly under `ulimit -v`
  without `OMP_NUM_THREADS` crashes at start, and python-flint under `ulimit -v` fails at a third or less of the
  limit in resident memory: both look like a memory wall but are not one (`swarm/sw run` caps resident memory by
  cgroup since 23 Nov; older "fails at N GB" under `ulimit -v` are not memory measurements). K31.
- Mod p: small rationals (1/1000) are arbitrary field elements; positive quantities (|B|^2) can vanish at small
  primes; an engine that divides by g0 cannot be used at g = 0; a claim about stage L needs a stage-L export. K22, K29.
- Sampling: slices, F_p statistics and Krull counts see only dominant components, and a `[1]` decides only its slice.
  A census is evidence, never proof. K20, K54.
- Reading jets: a truncated jet looks non-symmetric (free top coefficients; test degrees <= n-2); a solution "point"
  of a reduced jet model can be an affine family (repeat tests at random free coordinates; on a guard locus the family
  can grow: h = 0 of M40's engine, or change: on s = 0 e7_0 replaces e7_4, so every model that holds e7_4 = 0, i.e.
  M56's Q-model as in M65's 'ET' and M79's evaluators, and M70's cores, is singular on s = 0 without an error: solve
  or track to s = 0 only in a chart that holds e7_0, M92); "the largest root" at one
  eps can be a static root, not an escaping one. K26, K45, K47. Closure lemmas: tangent cones compared after
  dehomogenising miss a common tangent along an axis; use Newton polygons. K67.
- Numerics: float64 at real invariant stage-9 jets gives wrong ranks and spurious sign changes (coefficients up to
  3e100); rounded arb midpoints broke rank identities; a pseudo-arclength tracker jumped sheets near folds; a stall or
  a least-squares "floor" read as an obstruction was withdrawn about ten times (check the Jacobian spectrum,
  calibrate); Python's max() and < do not order arb balls; a Jacobian error shows as linear Newton convergence and a
  failing Krawczyk at a correct zero (test J against central differences); a point certified at the midpoint
  parameters says nothing for the rest of the parameter ball (put the parameters in the box). Only certificates
  count. K46, K24.

## Mathematics (`mathematics.md`)

- K1 [sym] Near regular symmetric data QS solutions are symmetric (X15, X18; global X25, X26; partly in outline):
  deformation searches from symmetric seeds return symmetric ones. Open: E113 = 0, isodynamic seeds.
- K2 [Q5] "u not Killing" is not "B non-symmetric": work on U, read non-symmetry from the low jet (class (b); exact).
- K3 [Q5] Class (b) contains every non-symmetric solution: use the witness system, not det O_2 (M8, M9; outline).
- K4 [Q5] Far from symmetry every route met the stage-10/11 core, nonlinear at levels 3-5 (vacuum, formal; heuristic):
  a Q5 lane must say how it handles that core.
- K5 [AX] General vacuum case: at axis points without symmetry no pointwise statement at stage <= 9 holds (M36,
  M37; proved, computer-assisted), nor its curve form (second-jet image 3-dimensional, also at fixed c; X55): plan
  stage >= 10, and brief (AXG'_10) for Theorem G (no invariant jet in its scope, so not (AX)(i)), not (AXG_10); G*
  with an odd weight avoids (AX)(i) too; for arcs only curves matter (finite second-jet image).
- K6 [AX] Lemma F: the crossing of axis and symmetry line turns line statements into ONE pointwise statement
  (stellarator-symmetric; W-zeros of order <= 5; with pressure (i), (ii-a) at stage 11); Theorem 1 needs it at some
  finite stage per part and parameter point (or the analytic version of all of (AX); X40) and only where the flux
  Hessian at the crossing is definite: (i) on D_ell, (ii) on g (g - 4h) > 0 (M65); A_p only for p0 != 0 on the
  pressure analogue g0 (g0 - 4h^ + 4s0) > 0, A0 at a nested axis only on h != s (X53); a C^1 witness suffices.
- K7 [AX] Stage-L statements fail at exceptional parameters (finite sets, curves, almost a line with pressure) where
  stage L+1 holds everywhere tested: plan L+1 (mod p; pattern heuristic; an expected-dimension count says why stage
  10 is the first with excess, not why it is empty, M64; with pressure stage 11 for (i), (ii-a), K92).
- K8 [real] Exceptional loci often have no real points (M18-M26, X23): a non-unit ideal is no counterexample; plan the
  real step (not seen for (AX)(i): K66).
- K9 [GB] Counts of conditions against unknowns were wrong >= 8 times (rounds 1-7): compute the rank on the stratum;
  for the (AX) line system count z-type rows (labels overcount by the T-D syzygy) minus unit pivots recounted on the
  stratum (`swarm/M64/strata.py`, seconds; M64); impose forced zeros (rows c x) first; (AX_p): K92, pessimistic
  twice in parts (ii).
- K10 [pressure] Ported to pressure the conclusion is axisymmetry: seek exact low-stage counterexamples and add an
  isodynamic guard before a campaign (X24, X32, X36); (AX_p) needs none: K(x0) = 1 excludes isodynamic jets (M100).
  Mechanisms: the odd sector keeps vacuum's shape (outline), but the profile tails fill stage 9 and stage 10's new odd
  conditions are >= 8 (top block z-free, X52, outline), so M96's re-centring container gives (AX_p) no container and
  no fewer parameters (heuristic, X46); a container needs f < k <= f + d with k a true codimension at the zeros.
- K11 [constr] Optimised QA fields stall at a near-axis floor scaling with the radius (one basin); explicit near-axis
  families die at order 4-5; no global sign argument found.
- K12 [W] With all lines closed (W) < (B) < (S); the closed-line branch with |B| varying on a regular axis is (W) only
  (proved; L2, M7, X1, X14, M44).
- K13 [constr] Published exact families fail QS in (B) AND (W); ansätze and brute force gave only symmetric or
  isodynamic fields: do not rescan (screens in the entry).
- K14 [Q5] Without force balance non-Killing strong quasisymmetries exist locally (C4, M14): a proof must use it.
- K15 [Q5] Flux-torus identities add nothing at symmetric seeds; none of order <= 2 in u gives a sign (M4, P2, C6).
- K16 [Q5] Equivariance under non-isometric groups excludes compact regular flux surfaces (X16, proved): germs only.
- K17 [constr] Isodynamic and degenerate branches are closed by proofs (rounds 1-3); work only at the named gaps.
- K48 [Q5] Linearised one-torus test at symmetric Solov'ev tori: kernels on codimension-one tori, dead at second order
  (numerical): not a route to Q5; nonlinear and non-axisymmetric cases open.
- K50 [W] L2's (W) branch does not bifurcate by first-order bending from a B_phi = 0 cylinder whose B0 has a critical
  point (r^5, ACCEPTED); other bases, finite c_a open.
- K63 [AX][GB] (AX)(i): no plane fits in 3 GB locally and DRL runs on the cluster are closed, but weighted F4 with
  master on the cluster decided stage 11 mod p: planes in 3-7 min at 5 GB, all of h0 g0 s0 != 0 in one run per prime
  (14-28 h, 161 GiB; M88, checked); per direction line -> plane 60-90x, plane -> volume 400-1000x in time on M60's
  core, 35x and 21x on (AX0)(i)'s chart AN, whose volume closed locally in 3.5 min (M106): measure per system; h0 = 0
  needs its own core (14 unknowns; its plane closed locally in minutes, confirmed by a fresh checker, R11 I95), so mod
  p (i) holds at stage 11 on all of g0 s0 != 0. E_T does not help (10^4 points over h = 1; M70, M79), weighted or as
  a route to characteristic 0 (X42). One plane (h0 = 3) also by certificates (K67, X38).
- K66 [AX][real] (AX)(i) over R: no real mechanism inside D_ell: det S changes sign, E_T(R) is not empty (1464
  certified points over h = 1, all excluded by stage 10, every row taking both signs: M81), two triples of stage-10 rows
  vanish at real points (certified); reality enters Theorem 1 only through the scope D_ell.
- K71 [AX] Stage 10 of (AX)(i) is five explicit functions on the stage-9 cover (M63), explicit at every stage (X39) and
  at general axis jets with complex constants (M66; exact); no single row is a unit, frozen lifts and generator
  counts bound no deciding stage (X39), closure off the crossing excludes nothing (X40), odd functionals carry no sign
  (M66), the odd block one stage up has no identity (M74); the re-centring identity S v = L F (M96, exact, h g s != 0;
  on g = 0 it puts Z_0 into V cup P, M103) puts every common zero of F1..F4 into E_T and leaves three functions on the
  curve E_T, with no further identity
  known there (heuristic): use the structure for meaning, subsystems and counts, not as a route to (i) on E_T.
- K88 [AX][real] The (ii-a) restricted container E_A is E_T's trace on s = 0 (outline): real points in D_ell,0 (one
  certified, the end of a real arc of E_T(R)), about 5e4 complex points on M65's component (heuristic); listing
  pi(E_A(R)) is E_T's plane-section wall: not a small finite job (M92).
- K91 [AX][real][num] At the wall g0 -> 0 of E_T(R) CORE10's rows are small by their factor g h^a s^b (CLAIM mod p):
  divide it out (or use M63's F_i) before any bound or statistic; the stage-9 jet escapes only along the shear chain
  (exact; pole <= 2 proved where h s kappa_6 != 0, (N) automatic there), and the ends are real (AX0) stage-9 jets or 14-of-15 points (numerical, 49
  half-arcs); stage 10 sees the wall only through F5, Res F5 = 2240 h s rho C (numerical): plan the edge through
  (AX0) (Z_0) where rho != 0, not more arcs; compare arc limits with the end's (AX0) jet, not the last point's, and
  odd-sector limits (S, Pi) with y0 + t k1, not y0 (M94, M99, M103).

## Methods and tools (`methods.md`)

- K18 [GB][cluster] Structure first: unreduced multi-parameter runs stayed undecided at 128-380 GB for 11-48 h;
  after a structural reduction the cluster decided (CORE10, C10SYM chart B, M52's plane chart B); the generic chart of
  both split cores did not in DRL (no answer at 84000 s); both did in a weighted order ((ii-a)'s plane: 23-37 h at two
  primes, master 6-7 h; (AX0)(i)'s three-parameter chart AN: 3.5 min per prime on the workstation, M106; checked), and
  so did (i)'s three-parameter stage-11 core (14-28 h, M88): reformulate, do not resubmit. Brief formulation first.
- K19 [GB] Formulation rules for exact parametric runs: fraction-free linear elimination with constant pivots, no dense
  cores, append proven targets, one-parameter lines first (measured, M27-M36); no row subsets chosen at points, send
  the full chart (dimension count; one measurement, M52).
- K20 [GB][census] Slices, samples and counts miss components over images of codim >= 1 (Y'); a `[1]` decides only
  its slice (proved by example).
- K21 [num][real] Real points: Gauss-Newton on the unreduced coefficient system, Krawczyk for single points (M36, 706
  unknowns); the certified Jacobian block also gives the local branch by the IFT and, with interval minors, the local
  rank of any projection (X55, seconds); a patch needs a parametric inclusion; a certified point's non-extension one
  stage up by fibre-constant coefficients, seconds (M66; build the fibre block at an exact solution of levels <= 4).
- K22 [cert] Exact rank at a rational point: a minor mod p below, a solution family above; mod p ignores positivity.
- K23 [cert] Whole-system Singular lifts over Q time out: reduce first, then certify (subsets, SLPs, resultants,
  restricted supports, minors; rounds 3-8).
- K24 [num] Calibrate numerics: planted solutions, coverage, per-plant hit rates (5 of 20 never hit in M38), the
  Jacobian spectrum at a "floor" (M7's S4 floor was not one).
- K25 [num][Q5] Searches at the first overdetermined stage drift to degenerate loci; about 370k runs found no zero and
  exclude no isolated zero: another such search is unlikely to decide.
- K26 [num] A truncated jet looks non-symmetric until about the 10-jet at generic symmetric seeds (pitfalls above).
- K27 [Q5] Level-L conditions on Z_(L-1) are Taylor coefficients of one function, linear in the strain (vacuum M18,
  MHS M19; proved).
- K28 [AX] Re-centring: with the whole re-centring vector xi, stage L+1 is stage L prolonged along xi at every
  axis-type jet and stage (M63 invariant, M66 general; proved). M40's second-jet test (v in Pi) for (i) and the
  nr2-half of (ii-a) takes seconds per slice but fails at exceptional parameters (over R on a real curve, M65): a
  filter, not an all-parameter route.
- K29 [engine] Cross-check exporters by F_p spans per stage at random parameters, not by an expected linear ideal at
  a point (referee findings, M31, M34).
- K30 [num] The surface-free test T is a necessary filter for fields without flux label; never minimise it (L1, L4).
- K31 [tool] Workstation pitfalls: Singular under ulimit and its syntax traps (silent: an identifier that shadows a
  ring variable, an invalid characteristic replaced by 32003; run it through `qslib.singular.run`), msolve under
  `ulimit -v` without `OMP_NUM_THREADS` (start-up SIGSEGV), FLINT under `ulimit -v` (fails at 0.8-1.3 GB resident;
  `swarm/sw run` caps resident memory by cgroup since 23 Nov), JAX / numpy caps, `pkill -f`, `import *`; the
  workstation suspends (wall clock jumps; report CPU time).
- K38 [engine] Cheap second engine: Cartesian PDE residuals of a normal-form engine's fields (M35; M50's e50);
  symbolic when it is parametrised by the line functions ((L13) in 0.2 s, M71); per-variable fraction-free
  multipliers leave spurious complex factors.
- K39 [msolve] Whitelist-lint every msolve input (pitfalls above; msolve 0.11.0; master still misreads 13 forms,
  pinned by the master suite).
- K40 [msolve][engine] A shared library is a common mode: keep one leg off `qslib` (msolve, and Singular's converters
  and `check_basis` since M90; the runner alone is allowed), and lint that leg too.
- K85 [msolve] msolve `-P 1`: x_i = -v_i(theta)/(c_i den(theta)), reordered variables, an added variable `A`, w of
  the radical (deg w = distinct points): read with `Answer.parametrization()`, check with `galois_orbits(check=)`
  (0.11.0, 2-3 variables; exact, pinned by tests).
- K42 [AX][GB] (AX)(i) eliminates with constant x monomial pivots through stage 10 (CORE10; M50's pipeline gives it
  exactly, M62): the symbolic core (113 s) and lines are cheap and exact; specialise the core for families. Why: the
  per-stage blocks have single 2-jet leading entries (M64); other pivot rows meet g0 + 8m(h0+s0)-type guards. M40's
  engine too, both sectors (M70: exact 5-unknown even core, 6 x 6 odd core, about 3 min).
- K43 [AX][GB] Charts on the non-zero normal coordinate remove the symmetric component without saturation ((ii-a)'s
  second target in 155 s; the first chart did not decide planes, but decided the guard line 8h0 + g0 = 0 at stage 10
  in 12 min where the native run took 7.7 h / 172 GB).
- K44 [msolve] msolve `-S` does not reliably saturate (0.11.0 and master 0ae16f24 alike: unsaturated on some toys,
  saturated on another, exit 0); `-q 1` (signatures) refuses inhomogeneous input and segfaults on a homogeneous toy
  (0.11.0; pitfalls above; master's `-q` untested).
- K45 [AX] A solution "point" of a reduced jet model can be an affine family (pitfalls above); at invariant stage 9:
  four level-8 directions of ker T_9 and one level-7 direction (M63, exact); Pi and E_T do not depend on them on
  h g s != 0 (M70, exact; the reason: the family moves M only by columns that C contains, M96), on s = 0 with
  h g != 0 (M101, exact) and on g = 0 with h s != 0, where k0 joins (M103, exact); at h = 0 a sixth (e7_5) enters the
  odd core and, at h = g = 0, F4 and F5 (X45, exact); on s = 0 e7_0 replaces e7_4, and models that hold e7_4 = 0 are
  singular there (M92, CLAIM). A new wall: re-check with the definition engines on the wall, seconds over Q (M101,
  M103).
- K46 [num][real] Real invariant stage-9 jets: exact Q-models at multiprecision points, Krawczyk at 2000 bits (M56);
  a second model by a parametric Krawczyk (parameters in the box, not at the midpoint) with exact invariants matched
  (M65); over C float64 in M70's kernel form (raw system: column scaling, fails near s = 0), complex Krawczyk at 400
  bits, 2 s a point (M79); CORE10's point by elimination in 1 s, uniqueness of the (nr2, ni2) match checked in arb,
  never in float64 (M81).
- K47 [num] A large root is not an escaping root: follow one root across >= 3 eps (M42, M43, M46).
- K49 [num] Periodic linear problems: monodromy of the index-reduced ODE; find the codimension of kernels (M45).
- K53 [AX][cert] Escape to a boundary point uniformly in p by one embedded length L(p) >= L(p0); no weights; cleared
  infinity over p0 for (AX)(i), relative to qexp and CORE10.
- K84 [AX][cert][GB] From a mod-p UNIT to characteristic 0 at one prime ((ii-a) on g0 = 6, M83, M85, M86):
  non-integral zeros reduce to chart boundaries; the exact condition at a centre q is q off V(I : (p theta)^oo)
  (u (p theta)^N in I; a surviving closed centre on an exact chart is a number-field point; X50); the tools here are
  sufficient tests of it, (T2) is not necessary. The main test is a thick-boundary Nakayama step: (T1) mod p by a
  D(t)-certificate, (T2) in family form (t a ring variable: one basis over Q, or at the associated primes of the
  special fibre: bases over Q(t) for the dominating ones, transfer for the vertical ones), which leaves no exceptional
  class but the roots of D (theta = product at corners, Proposition K); no block-order reconstructions; every residue
  class counts.
  Where the escape is linear (an affine chain), a pointwise valuation argument needs no (T2): divided coordinates with
  a unit minor, exact chain identities, a residue unit mod p (X45: W11ALL's g0-edge with bounded low jet; the integral
  h0-edge); a surviving residue family by an exact graph, an exact first-order identity and an order-two obstruction
  mod p, rank drops by an exact common linear row and a binary pencil, the pencil's zeros by a twice-normalized chart
  (X48: kappa_6 = W2 = 0 and the single e5_1 pole); a lost pole unit by integral pole coordinates t = 1/z, Z = g z
  (X51: kappa_6 in m with the pole, so M93's finite g0-edge); core poles still need charts.
  (T2) without a basis over Q: theta-adic pieces whose coefficient ideals are complete intersections of full residue
  height (Koszul lifting); walls by integral ratios and relative (T1) (X47: (AX0)(i)'s s- and h-edges, jet infinity
  and the rank-two g_1-sheet at 65521). A free top-level direction breaks a raw graph argument: exact quotient
  coordinates first (X49: the raw (h, s) corner of model J); one unbounded raw unknown closes by a chain of graph
  comparisons, several do not (the lift stopped there); pitfall: simultaneous `compose` leaves h in substituted
  values (a false rank 14).
- K54 [census] F_p census of every point at 15-25 primes with a positive control locates exceptional parameters
  (a known non-empty finite set showed points at 7 of 21 primes); evidence only, blind to rarely-fixed Galois orbits,
  counts about one point per Q-component whatever the degree (never a size);
  at p = 43, 47 a third of CORE10's stage-9 fibres degenerate (escape cone, branch locus; monodromy S_536 if the
  generic degree is 536, which no specialisation bounds from above; M68, X54).
- K55 [AX] (AX) is odd-even symmetric in (h0, g0, s0) (exact): the mirror z -> -z; +- pairs, even line eliminants.
- K56 [cert] Generic lower bound of a local length: a rational dual basis verified as identities (M49).
- K58 [GB] Monomial pivots: eliminate in Singular over `ring (0,h0,g0,s0)`, log every cleardenom content as a guard
  (unless its quotient is already a row).
- K59 [AX][GB] Promote a guarded coordinate to a parameter, eliminate top-down, specialise the core ((AX0)(i): 17
  equations in 3 unknowns where M34's form timed out; weighted (K70), both full charts close in minutes locally, M106);
  specialise split charts too, never rebuild them at a point (the split factor can change).
- K60 [msolve] Dense cores: `-m 300`; at plane size the cap cost time (IIA10W: 23 h with it, 6.4 h without, more
  memory; node timings vary 1.6x; checked job logs); judge by CPU time; second prime in (2^15, 2^16) for `-l 44`.
- K81 [msolve][cluster] msolve master 0ae16f24: the same F4 run 4-6x faster on two lines, 3-6x on the IIA10W plane (two
  primes, checked), +30-65 % memory (symbolic preprocessing 19-25x); outranks the trace and a fork; `-V` says 0.11.0;
  `--elim-drl` on for `-e` (`run_msolve(elim_drl=0)`); record the build with `Run.summary()`. The default build of
  qslib and the drivers, fail-closed: a binary runs only if its fingerprint (with libneogb, flint, gmp, mpfr) passed
  M91's master suite (small inputs, whole bases; 4 builds; `python -m qslib.msolve which`); rerun it after a rebuild
  or library update.
- K82 [msolve][cluster] DMTCP checkpoints restore msolve exactly (2 tests, 4 threads, 0.11.0), same CPU type only;
  one `<tag>` per command (refused otherwise, except in directories older than 11-23 21:31, which need `MSOLVE_VER`
  since master became the default); images as large as msolve's memory, counted in Slurm's peak (129 GB msolve ->
  343 GB on IIA10W; 161 GiB -> 380 GiB, the request, on M88's W11ALL): request 2.4-2.7x msolve's peak; master ran
  under it for 28 h without a restore.
- K89 [msolve][cluster] OpenMP spin-wait: msolve master at 16 threads on AMD EPYC 7352 nodes 12-22x slower (pair
  update 84-93 % of the run) without `OMP_WAIT_POLICY=PASSIVE`, which qslib and the drivers set since 25 Nov (one line
  input, two nodes; spr nodes unaffected; 0.11.0, 32 threads and other AMD types not measured).
- K90 [cluster] Scratch has a 1 TB per-user quota that `df` does not show; a DMTCP checkpoint needs room for a second
  image, and a failed write stops msolve (Q2PLANE 65519, 25 Nov); `dmtcp_command --interval` does not change a
  running computation's interval (4.2); pool (`~/orcd/pool`, 1 TB more) takes images; delete `<tag>.ckpt/` when a run
  ends.
- K83 [GB][engine] Groebner.jl trace learn/apply: no gain on the h0 = 1 line; traces from 16-bit primes replay at no
  other prime, 31-bit to 31-bit yes; its plain F4 is a second engine for lines.
- K61 [AX][pressure] (AX_p) in h^, c0: whole (c0, p0)-planes with numeric pivots in 30 s; the h^ direction is the wall.
- K62 [GB][cluster] Exports by interpolation of numeric runs: measure the degree, check off the grid ((AX_p); CLAIM).
- K92 [AX][pressure][engine] Which stage to target: run the exporter over dual numbers (value + gradient mod p, exact)
  for the Jacobian at a random point in seconds; failure dimension d - (R - r_c), after imposing forced zeros (rows c
  x). (AX_p): (i), (ii-a) expected empty from stage 11 (margins 6, 8), (ii-b) from 10; pessimistic twice in parts (ii)
  (chart B at stage 10 unexplained); heuristic reading (M100).
- K64 [GB] Positive control for a `[1]` on a line: stage L-1, or it plus ONE polynomial outside I_(L-1); may not exist;
  a factor shared by two orders' denominators can be an artefact of one syzygy (X38's quadric cone, M69).
- K65 [cert] One parameter over Q: fixed-support certificates, several column orders, chains, per-entry
  reconstruction (to 981 x 981 locally; larger on the cluster); the support sets the size, a rescaling cannot; Pade
  projections need independent weights; denominators carry no locus of the cover beyond the eliminant and V(J_S)
  ((i): only linear forms and an order artefact shared, not pi(H); M102, CLAIM); root tests at p <= 53 read only
  "regular at the point".
- K67 [cert] Two parameters over Q: three bivariate certificates + exact local intersection bounds + one resultant
  gcd mod p (3.5-6 core-h per plane); mod p only: L + a complete line identities are a plane certificate, two
  resultants + a fibre bound + F4 on the residual curve (X38, (AX)(i) on h0 = 3, ~100 core-h); three parameters:
  no complete method over Q; mod p one weighted-F4 run decided (i) at stage 11 (M88, K63). A plane may reduce to a
  line (X47: (AX0)(i) on h = 0 by two K65 certificates); a Cramer circuit with exact left relations confines
  (AX0)(i) to a curve D(h, s) = 0 (X47); its det vanishes on every zero family with g_1 != 0 (a parameter power in
  the target cancels): at (AX0)(i)'s corner s divides every det, strip h^a s^b first (X56, proved).
- K70 [msolve][GB] Weighted F4 by Kummer substitution (sound for any variable, guards included): decided planes DRL
  could not ((ii-a)'s chart AN, Z_0), W11ALL and (AX0)(i)'s chart AN (three parameters; the latter in 3.5 min locally,
  M106). Weight the guard variables too: on three planes a guard weight g of 2-4 cut memory 1.4-15x and CPU 1.8-20x,
  partly a node factor ((ii-a): 21 min / 12 GB against 7 h / 184 GB); ET0's and M93's g0-edge lines the exceptions. Lines give the sign, not the size or the best g: g = 4 by
  default, overruled by the line check `python -m qslib.calibrate` (g = 1 against 4 on a generic line in the run's
  mode, any number of parameters; the median unknown weight is no rule, M105); a heavier g can win where lines cannot
  rank (M106: g = 16 3.8x faster than g = 4 on a plane, the only weight whose volume fit); same-job pairs when a
  gain's size matters; solve mode and non-unit controls (vdim x prod w: run them in DRL) not helped.
- K72 [AX][GB] Is a special-parameter jet a limit of regular ones? Bound the local generators (syzygy: 37 at stage 9,
  g0 != 0) and compare dimensions: an expected-dimensional crossing locus hides no condition, smooth or not; ask it of
  the total family, not a frozen slice (they differ on h0 = 0); do not saturate; for limits of images use the bounded
  input lattice, not output saturation (X40, M95; stage 9; silent at excess loci such as L and at stage >= 10).
- K73 [GB] A curve's degree without F4: Newton branch mod p at a smooth point (t^8192 in seconds) and the rank of the
  monomials of degree <= D on it (D <= 125 in 3 GB), with a planted-curve control; a lower bound (M70, E_T >= 126).
- K75 [GB][cert] Two parameters through a small finite fibre (X41, rank 9): guarded eliminations to a finite free
  algebra, then determinant-pencil norms, finite/proper models over Z_(p) (empty closed fibre; closed length bounds the
  generic count), Galois transport of a minor from one p-adic root: finiteness and an exact count 1612 on 4 cores where
  a line had died at 3 GB; nonzero-offset cases only bounded; not for the 536-sheet cover of (i).
- K77 [AX][cert] Injectivity at every background: linearise in (background monomial) x unknown; the unknowns in the
  row module = no kernel at any background; coprime contents of several fraction-free orders give the generic
  statement by gcds (M75, J11's v_s0 = 0 half, 2 min where msolve did not finish in 3 GB); Macaulay-linearise all
  parameters but one and the contents are univariate: exceptional sets exact by comparing factors, then number-field
  rank tests (M76: the five lines exact in seconds; the chart off finitely many points; the finite set by K80);
  sufficient only; not at stages 9-10.
- K80 [AX][cert] A finite exceptional set certified without locating it: exact generic rank, rank at a point >=
  rank at its reduction mod one prime, l-adic integrality by Newton polygons with unit coefficients plus local tests
  at the common branches, all reductions enumerated mod l (M80: the v_s0 = 0 half of J11 at M76's F, 5 min per
  prime); no resultant over Q; needs a rank criterion.
- K78 [AX][sym] Escape along L at stage 11: generator-level leading systems only exclude, with or without the
  quadratic terms (Lemma D, M78: N is dominated off explicit curves); raw face cones without torus zeros are
  exclusions, the rest needs the ideal level; M64's product coordinate turns a7-/a6-lowest escape into stage-10/9
  finite-background questions; a2..a5 lowest: open (M75).
- K86 [AX][GB] A decided plane's own leading-order systems say nothing at its edges (its ideal is (1) in the torus):
  test Route C's edges on the family with h0 - c a variable, at the ideal level; in equal characteristic (T1) is
  automatic, the content is (T2) with h0 symbolic (heuristic; M87's plane scan, stage 11, h0 = 3, mod 65521).
- K79 [num][cert] A large fibre from one regular point: numerical monodromy (fixed loops, every (point, loop) pair,
  conjugates) gives verified points fast, a complex Krawczyk in an independent model makes them exact (2 s each); the
  size only from cross-run overlaps and one orbit's saturation (within-run recaptures are structural); record detours
  (M79: E_T over h = 1, >= 183889 points, a few 1e5; HC.jl's symbolic build died at 2.5 GB).

## Process (`process.md`)

- K32 [review] Audits found no wrong refereed proof; errors were scope, readings of computations, solver inputs (R1-8).
- K33 [review] Reductions dropped cases (M26, M32, M34, M37): require a case table, implication directions, and tests
  on the known real jets.
- K34 [brief] Global questions briefed as searches ended undecided: a target lane needs a deliverable, a stop
  criterion and its allowed global hypotheses (exploration lanes: the hypotheses only).
- K35 [brief] Restartable `NOTES.md` let stopped lanes finish (X29, X30, M55); re-check copied claims after a restart.
- K36 [brief] Texts for outside readers: a fresh test reader per draft plus a fact check (one instance).
- K37 [cluster] Lane-written job wrappers: test on a tiny input, read every target's output (pitfalls above).
- K57 [engine][review] A rerun is not a second engine: independent exporter and elimination; give the second the
  first's pivot labels and compare polynomial by polynomial (exact; M62), else at the ideal level (pitfalls above).
- K68 [brief] Round 8: all 18 prior-art checks changed their brief, 5 briefs repeated earlier attempts; round 9: none
  repeated, 4 of 9 carried a wrong premise: let a check measure the first test, read `attempts.md` before drafting,
  and source every premise a brief states as fact.
- K74 [lane] Lane length (Codex lanes, rounds 9-10): early stops misread local limits as results, and a push to run
  long made X41 run 7.5 h past its answered question; depth pays: no time limit and no checkpoints (the user, 23 Nov),
  a lane stops when its question is answered, local-limit stops are unfinished runs, the referee at the end.
- K76 [lane][git] A Codex lane's artifacts and escalation (X41): 615 MB committed in parts below 2 MB, its own
  sub-agent audits called "independent", cluster requests that ran 5-26 s: regenerable outputs into the git-ignored
  `scratch/` (generator + hash committed); a lane's own checks are internal and never replace the referee's.
- K69 [git] Evidence that git ignores is not in the record, nor are the inputs and helpers of a cited run (pitfalls
  above).
- K87 [lane][git] A lane that edits shared code (qslib, drivers, `swarm/sw`) works in its own git worktree: in the
  shared working tree its uncommitted changes go live for every agent before review (M91, 25 Nov).

## Archived and merged numbers

- K41 (generic validity of (AX)(i) by weights / BKK / syzygies, blocked at O*): removed, superseded by K53, K56
  (text: `git show df8dad9:knowledge/archive.md`).
- K51 (certificates through minors) merged into K23 (f). K52 (M7's S4 "floor" not converged) merged into K24.
