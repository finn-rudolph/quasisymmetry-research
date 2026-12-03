# X78 brief notes (brief writer, 3 Dec)

**Closest earlier work.**
- X75 (`swarm/X75/result.md`, `orbit_closure.md`, `REVIEW.md`):
  - it closed algebraic (R5) with nonconstant curvature (accepted in outline);
  - for transcendental orbits it proved restrictions, not emptiness: 2 <= dim S <= 3, upper values of
    dimension <= 1, degree <= 23 over the positions, invariance of every polar divisor of k (all CLAIM);
  - it excluded trajectories that approach the principal balance (CLAIM).
- X73 (`fibers.md`) defined E_6 and proved algebraicity off E_6.
- M136 attacks the stellarator-symmetric (R5_sigma) by elimination at a symmetry point. A jet ladder covers algebraic
  and transcendental germs alike, so a top rung [1] there would settle the symmetric case of this problem by another
  method. It does not touch the general case.
- M137 upgrades X75's inputs to ACCEPTED; no overlap.

**What is new.**
1. The angle "can S avoid k = infinity; then k is bounded and a maximum principle might finish" is (T) itself. On a
   normal proper model, a nonconstant rational function has a nonempty polar divisor. So the task is to exclude
   invariant polar divisors; no maximum principle enters.
2. The polar-point route (verdict 8 extended to alternatives 1 and 3) excludes leaves that converge to a balance. It
   does not by itself exclude invariant polar divisors:
   - near a general point of an invariant divisor the foliation is a product, so leaves keep their distance;
   - leaves can only meet the divisor near singular points of the foliation on it, and pass by Siegel-type points
     without converging;
   - a singularity-free compact polar leaf (dim S = 2) is approached only through its holonomy.

   The brief states this missing step. It also adds the algebraic form of the route: invariant divisors as
   D-invariant valuations, whose residue fields carry the leading equations. X75's own ideas 1-2 (the zero-sum
   family, the irregular divisors over t = 0) live there.
3. Level 6 exists now (first test), with a structural surprise, below.

**First test** (about 6 min of runs on cores 12-15; scripts and transcripts in `brief/`; mod p, internally
checked, unrefereed).
- `export_L6.py`: the level-6 rows from M126's engine. It uses transverse degree 5 and solves the sextupole from W_4
  (coefficient -60 i Kb^2). The Taylor coefficients of h to order 5 come from h_G = G (log w)_F + h (log w)_G,
  derived by sympy.
  - Runs in 139 s with 0.4 GB.
  - Controls:
    - the h formulas agree with export_L5's at orders <= 4;
    - the rebuilt level-4/5 rows equal `res_L45.json` term by term.
  - Rows in `swarm/X78/scratch/res_L6.json` (6.4 MB, not in git, sha256 c691f0f3..., identical on two runs).
  - New constants: h_FFFFF and n_FFFF..n_GGGG, all linear. The nine rows have coefficient rank 6 at three random
    points mod 2147483029. The level-5 control gives rank 5 for 7 rows, matching X73's lemma.
- `level6_consistency.py`, at random complex points of the chart: ten points, at 67108837 and 67108709. The upper
  constants are frozen at (Xi_4, M, L)(x) by X73's recipe.
  - Control: all seven level-5 rows vanish at x (X73's pointwise consistency).
  - The three mixed quartic W rows with their first derivatives give six equations in the five n's:
    coefficient rank 5, augmented rank 6 at every point.
  - Reason (my derivation): D n(A,A,B,B) contains only mixed components. Hence (Dn)(A,A,B,B) = Psi is a first-order
    function of the state, and it is nonzero on the chart.
  - In general, level n adds n - 5 such first-order conditions: the derivatives of the inner mixed rows.
- Consequence for counts: at levels <= 6 the first-derivative locus has 8 equations on the 7-dimensional fixed-w_0
  chart, against 4 at level 5. It is expected empty at fixed generic constants, before any invariance is used.
- **Not measured:**
  - whether Psi vanishes on V(G), the level-5 first-derivative locus. If it did, level 6 would add only first
    integrals there;
  - any dimension at random constants;
  - the h_FFFFF row's role.
- The order-5 h formulas are checked only through the engine's internal consistency, not by an independent
  derivation.

**Likely failure point.**
- *Uniformity in the constants.* Any invariant-locus or face argument must hold at all constants. The weights that
  describe polar divisors have mixed signs: t -> 0 together with velocities -> infinity, as at the principal balance.
  For such weights the leading parts need not be free of the lower constants, unlike X73's all-positive scaling.
  This is where X75 stopped, at bounds rather than emptiness.
- *The forcing step of the polar-point route.* There may be no local reason that a leaf converges. The algebraic form
  then has to carry the argument, and that is an open-ended valuation classification, which X75 estimated at a day
  for its first symbolic face classification.
- A realistic 4-hour outcome is partial:
  - the polar-point extension;
  - one case excluded uniformly (dim S = 3, or S dominating the positions);
  - or the problem decided at level 6 for some class.

**Recommendation: launch.**

What the brief changed against the problem as given:
1. The maximum-principle angle became "exclude invariant polar divisors", for the reason in What is new, item 1.
2. The polar-point angle is stated with its missing step. Its algebraic form is added, which brings X75's referee's
   Next steps 2-3 (zero-sum family, irregular divisors) inside this lane's scope. Those two lines in WORKING_MEM's
   recommendations are therefore covered by X78; do not launch them separately while X78 runs.
3. The target allows (R6) in place of (R5), since (R6) suffices for (N) (M126 Cor. 3.1).
   - The user should know: a result at level 6 proves (R6) and (N), and leaves (R5) open in the transcendental case.
   - Level 6 is cheap now (rows in 2 min). Psi gives it a pointwise bite that level 5 lacks.

For the referee:
- the first test is mod p and internally checked;
- the structural reason for Psi and the count "n - 5 conditions at level n" are my derivations;
- the remarks on foliations (product structure, Siegel points, holonomy) are standard facts, applied without proof
  to this setting.

**Outside the task.** M136's brief asks to test any non-Killing point of V5 at level 6; the rows now exist
(`swarm/X78/brief/export_L6.py`, 2 min).
