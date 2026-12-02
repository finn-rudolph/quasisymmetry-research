# X67: closure of the axis in R^3 at finite W

Brief by the brief writer of the R14 panel lanes. The user chose this lane from the round-14 strategy panel on 2 Dec:
`rounds/R14/strategy/astra.md` proposal 2 together with `rounds/R14/strategy/opus.md` P3.

## The problem

**(N)** [2f15dd88], stated cleanly in `statements/N_closed_axis.md`: for every closed embedded curve Gamma in R^3 and
every QS vacuum germ along Gamma (with W != 0 on Gamma), h_F >= 0, i.e. the axis is not elliptic. It is proved only
on classes: near Killing jets, near the circle, Q = 0, spherical and some planar axes (the graph lists them under
2f15dd88); the limit system as W -> 0 is settled in one sector (X62), with no passage to finite W (X63). **For |W|
bounded away from 0 and axes far from these classes nothing applies.** This lane works there.

**The filter.** Two panelists found independently (`opus.md` Sec. 1 item 4, `fable.md` Sec. 1 point 1) that an
elliptic helical Killing vacuum field, taken modulo one period, is an exact QS vacuum field on R^2 x S^1 with a
closed elliptic axis and h_F < 0 (M126 Cor. 3.1: elliptic Killing axes are helices; X64's control datum has
h_F = -4/5). The cylinder is locally R^3. So **every argument that uses only the local equations along the axis and
periodicity of the axis data fails.** That covers the loop identities (S4.1) and (LM), the mean identities of
M126 Sec. 7c, and the level-2 and level-3 sign criteria away from W -> 0. A proof must use that Gamma closes in
R^3 itself. So far only two arguments do: "a closed orbit of a Euclidean Killing field is a circle", and X65's three
closure moments (first order near planar curves, `swarm/X65/REVIEW.md`). Test every candidate argument against the
helix on R^2 x S^1 before investing in it.

**The question.** Is there an identity or inequality along a closed axis, built from levels <= 4 together with the
closure of Gamma in R^3 (or from a global vacuum identity on a closed flux tube), that forces h_F >= 0 at every
value of the seven constants and of W? Or, precisely, why not.

Three entry points from the panel and from the first test. They are starting points, not a procedure.

1. **A signed tangent projection** (`astra.md` proposal 2). In M126's Bishop notation put w = W|_Gamma/4 =
   Im(conj(K) g) and A = (|g|^2 - h_F |K|^2)/(2w). By M126 Thm 3(b),(d), A = Omega cosh d = (1/2) T.curl(u) on the
   axis, so on an elliptic axis |A| >= |Omega| > 0 with a fixed sign. If a constant vector P has P.T = A along the
   axis, closure gives 0 = P.(Gamma(L) - Gamma(0)) = integral of A ds, impossible. For a Killing u, P = curl(u)/2.
   P exists iff P(s) = A T + (A'/kappa) N + (U/tau) b is constant, U = (A'/kappa)' + kappa A, which is one scalar
   condition R = 0 (on tau != 0). R uses levels <= 3 only. The helix on R^2 x S^1 passes R = 0 but has
   P.(Gamma(L) - Gamma(0)) != 0, so this mechanism does see closure.
   **First test (brief writer, exact mod 65537, one random constant point; `brief/projection_test.py`, output
   `brief/projection_test.txt`):** R is *not* a consequence of the first three or four prolongations of Xi_4. On
   X64's slices, N_1..N_3 cut 69 points on the (u, v, j) slice and N_1..N_4 cut 654 points on the (a, u, v, j) slice;
   R vanishes at none of them (unit ideal after adding R). R vanishes on the Killing family, trivially, since the
   quotient flow is stationary there. So if level 4 forces P.T = A, it does so either because the level-4 solutions
   are Killing ((R4) itself, at least as hard) or for a structural reason invisible in low prolongations: a
   conserved vector, not a short identity in X Xi_4, X^2 Xi_4, X^3 Xi_4.
2. **The closure functionals** (`opus.md` P3). The closure map (kappa, tau) -> SE(3) gives six conditions with no
   constants. Every level-3 and level-4 identity is affine in seven constants without a sign (M126 Sec. 7c, S5). Can
   pairing the level identities (with the level-4 reality square M126 Sec. 7c S4(3), and (S4.1)) against the six
   closure functionals eliminate the constants and leave a signed, constant-free relation at finite W? X65 did this
   for level 3 alone, with three functionals, in the planar limit; its rank is lost on curves with a rotational
   symmetry of order >= 2 and on curves of constant width. Decide by a count before computing.
3. **Where closure in R^3 enters globally** (a pointer by the brief writer; standard facts, not checked against the
   hierarchy). For a vacuum field the Maxwell stress sigma = B (x) B - |B|^2 I/2 is divergence-free, so div(sigma xi)
   = 0 for each of the six Euclidean Killing fields xi; on a closed flux surface Sigma (B.n = 0) this gives
   the integral over Sigma of |B|^2 xi.n dA = 0 (net force and torque of the magnetic pressure vanish). On R^2 x S^1
   only the Killing fields that commute with the deck transformation survive (for the quotient of the helical field
   by one period, a translation: the three translations and the rotation about the helix axis; the two transverse
   torques are lost). For a QS pair, sigma u = (u.B) B - |B|^2 u/2 is divergence-free as well (div sigma = 0,
   [u, B] = 0, u(F) = 0 and div u = 0 give sigma : grad u = 0). Near the axis these become
   loop integrals of the near-axis data with Gamma's position in them.

**The negative.** If no combination can remove the constants, say exactly why (a count, an obstruction of X63's
type), and what this means: then levels <= 4 plus closure cannot prove (N), and any proof needs (R4) itself or
level >= 5. A closed curve in R^3 carrying real periodic non-Killing level-<=4 data with h_F < 0 would show the same
and more; finding one is not expected in 4 hours (it would refute (R4)).

## The critic's test (`rounds/R14/critic.md`), answered in advance

- If a closure-based identity proves h_F >= 0 at every constant and W != 0: (N) holds. A counterexample to the
  original problem could then live only with W = 0 on the axis (Theorem B's territory), with pressure or a
  force-free current, or under weak QS. Write in `result.md` which hypotheses of `statements/N_closed_axis.md` your
  argument used.
- If it works off a set where the closure functionals lose rank: (N) holds off that set, and the set must be named
  explicitly (in X65's planar limit: rotational symmetry of order >= 2, constant width). Say what is known about it.
- If it fails: state the exact scope of the failure (which constants cannot be eliminated, at which order), so the
  next lane does not repeat it.
Avoid any result that holds only near a special shape or at generic constants: it does not answer the test.

## What is known (pointers; do not re-derive)

- **The hierarchy:** `swarm/M126/lane/result.md` Sec. 4.2 (Thm 3: level 2, the hyperbolic form, the strain,
  Delta psi = -B.curl u = -2 Omega cosh d), Sec. 5 (levels 3-4, the constants), Sec. 7 (Prop. 7.1: levels <= 4 are
  a flow X on 9 dimensions with one conserved Xi_4 = h_FFF; fact 7f4c1a9f), Sec. 7c (natural variables, loop
  identities S4, the level-4 reality square S4(3), "what is missing" S5). Review: `swarm/M126/REVIEW.md`.
  Operator form of levels 3-4: `reports/geometric.tex` (Theorem levels34).
- **Exact level-4 polynomials and the quotient coordinates** (t = 1/|K|^2, a, c, d, u, v, j; W free):
  `swarm/X64/lane/r4_mod.py` and `swarm/X64/lane/result.md` (ACCEPTED as input, `swarm/X64/REVIEW.md` verdict 1).
- **What a proof must use** (accepted negatives): the definiteness of the metric (M126 Thm 2, fact 1120cdc4: a
  Killing pair with a closed elliptic axis exists in R^{2,1}); more than the scalar Bochner identity (X65's curved
  tube, `swarm/X65/lane/result.md` (3)); levels >= 3 (M126 Thm 4); no finite-order first integral of level 3 at
  W != 0 (X63, fact 7fe43306); and closure in R^3 (the filter above).
- **Closure so far:** X65's closure moments and planar test, `swarm/X65/lane/result.md`, `swarm/X65/REVIEW.md`.
- **A control at finite W:** X31's closed embedded nonplanar curve with Q = 0 passes levels 2-3 with h_F = -1 and is
  excluded by level 4 (M126 Thm 6; `astra.md` proposal 2; `swarm/X31/closure_proof.md`). Any mechanism must exclude
  it, and must not exclude the helix on R^2 x S^1 by a local argument.
- **(R4)** [da2ce361] is open; X64 bounds dim V between 2 and 6 at fixed constants and found only Killing points
  over F_13 and F_17 (`swarm/X64/REVIEW.md`).

## How to work

Geometry first: closure in R^3, Euclidean holonomy, Noether currents, signs. Computer algebra only for exact checks
(the quotient model of X64 gives any level-<=4 quantity in seconds). No Taylor patchwork, no neighbourhoods of
special shapes, no results at sampled constants presented as more than a check.

## Setup

- Agent: astra (gpt-6.2-astra), effort max, in the repository. Rules: `rules/LANE.md` and `rules/COMMON.md`.
- Cores 0-3 (`swarm/sw run X67 ...` pins them). Memory 2 GB (`SW_MEM_GB=2`).
- Time limit: 4 hours from the start (the orchestrator adds the start time below).
- The cluster is available through `swarm/sw ask` (`rules/LANE.md`).
- `result.md`: statements with complete proofs, or the precise negative; the critic's test answered as above.

## Reading

`rounds/R14/critic.md`; `statements/N_closed_axis.md`; `rounds/R14/strategy/astra.md` proposal 2 and
`rounds/R14/strategy/opus.md` Sec. 1 item 4 and P3; M126 `result.md` Sec. 4.2, 5, 7, 7c; X65 `result.md` and the
summary of its `REVIEW.md`; this lane's `brief/projection_test.py`.
