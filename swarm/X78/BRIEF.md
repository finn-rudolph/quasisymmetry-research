# X78: (R5) with nonconstant curvature, the transcendental case: orbit closures of dimension 2-3 in E_6

Brief by the brief writer (3 Dec). Problem from the user and the orchestrator: what X75 left of (R5) [4033d044],
with the angles of X75's referee (`swarm/X75/REVIEW.md`, Next steps 4 and 5): polar points of transcendental orbits,
and level 6 as a filter.

## The problem

Definitions: `statements/N_closed_axis.md` (QS germ, constants, "Level n"); M126 `lane/result.md` Sec. 4.1 and 7
(Prop. 7.1). A **solution of levels <= 5** is an orbit of M126's level-<=4 flow X on the guarded chart
K Kb Q Qb w_0 (Da)(Db) != 0 along which Phi = (w_0, Xi_4, M, L) is constant [d5aef20e]. Fix the seven lower constants
and w_0 != 0 (spatial dilation normalises w_0); the fixed-w_0 frame quotient is a smooth sevenfold with X64's
coordinates (t = 1/k, a, c, d, u, v, eta).

After X75 every algebraic orbit with nonconstant curvature k = K Kb is excluded, at all constants (accepted in
outline, X75 REVIEW verdict 1), and constant curvature gives Killing [90f798f4]. What is left of (R5) on this chart
is:

**(T)** For every choice of the lower constants and of w_0 != 0: there is no irreducible X-invariant subvariety S of
the fixed-w_0 chart with dim S >= 2 on which Phi is constant.

The Zariski closure of a transcendental level-5 orbit is such an S, and every orbit in such an S is a transcendental
level-5 orbit: an algebraic one with nonconstant k is excluded by X75, and one with constant k is Killing, off the
guard. In particular k is nonconstant on S. Real data are what (N) needs; (T) over C is the natural statement. The
complex strata K Kb = 0 and one-sided Q = 0 on transcendental orbits are not part of this lane.

## What is known (pointers; do not re-derive)

- **Restrictions on S** (X75 `orbit_closure.md`; CLAIM, X75 REVIEW verdict 9):
  - 2 <= dim S <= 3;
  - the upper values (Xi_4, M, L) of such S range over a set of dimension <= 1, finite when dim S = 3;
  - at least two of the positions t, c, d are algebraically independent on S;
  - if S dominates the positions, its degree over C(t, c, d) is <= 23 (21 if omega_F = 4) (`mixed_velocity.md`),
    and at every prime over the generic point of t = 0 one of Dt/t, Dc, Dd has a pole (`regular_position_prime.md`);
  - divisors over t = 0 on which D is logarithmically regular with c, d bounded: c + d has constant residue; an
    explicit zero-sum family (c + d = 0, c - d = X/sqrt(h_F - X^2), at the profiles listed there) survives the leading
    equations (`regular_position_prime.md`, last section).
- **Polar divisors are invariant** (`orbit_closure.md`, last section): on any smooth proper model of S resolving k,
  every prime divisor over k = infinity is invariant under the saturated foliation of D. A transverse divisor would
  give a Puiseux pole of k, and all three of X73's pole types [58f63063] are excluded at all constants by X75
  (alternative 2: `alt2.md`; alternative 1: `alt1.md`, `alt1_zero.md`, `alt1_half.md`, `alt1_rone.md`; alternative 3:
  `alt3.md`). X75 states that this also rules out every meromorphic separatrix through a polar point whose punctured
  germ enters the chart. The exclusions are computed on formal Puiseux series; whether they also cover formal
  (divergent) separatrices, such as the weak separatrix of a saddle-node, is unchecked.
- **S cannot avoid k = infinity.** On a normal proper model a nonconstant rational function has a nonempty polar
  divisor. So "S avoids k = infinity" is equivalent to k constant on S, which is (T) itself. No maximum principle is
  needed; the content is to exclude invariant polar divisors of k.
- **Approach to the principal balance** (`principal_asymptotic.md`, CLAIM, verdict 8; `principal_logs.md`, accepted
  in outline, verdict 7): no trajectory, algebraic or not, has the alternative-2 limit along an arclength ray. Inputs
  for alternatives 1 and 3: the indicial tables in `alt1.md` and `alt3.md`. In the brief writer's reading, the
  bounded-spin table of `alt1.md` admits no first exponent outside the even lattice, rational or not, and `alt3.md`
  gives the gcd of minors lambda - 5 at T = -9 and 1 at T = 583/5.
- **The first-derivative locus** (`orbit_closure.md`, "The equations defining the first-derivative locus"): by the
  cubic-recovery identities (DM)(A,A,B) = (DM)(A,B,B) = 0, {D Phi = 0} is cut out by the four functions
  G = (D Xi_4, U, V, DL), U = (DM)(A,A,A), V = (DM)(B,B,B). Every S lies in the D-invariant part of V(G).
- **Uniformity tools.** X73's state scaling, whose highest parts are free of the lower constants (`swarm/X73/fibers.md`,
  table of weights); X75's projective transfer of finite-prime lengths (valid for proper families only); the
  symbolic-corrections faces method (`swarm/X75/review/alt1_corner_faces.py`).
- **Machinery.** X64's universal generator in the quotient coordinates (`swarm/X64/lane/universal_r4.py`); X73's
  series evaluation of Phi and its differentials mod p (`swarm/X73/brief/rank_test.py`); the level-4/5 rows
  `swarm/X73/brief/res_L45.json`.
- **Level 6** (brief writer's first test, `brief/`; mod p, internally checked, unrefereed):
  - `brief/export_L6.py` builds the level-6 rows with M126's engine in about 2 min and 0.4 GB: transverse degree 5,
    the sextupole solved from W_4 (coefficient -60 i Kb^2), h's Taylor coefficients to order 5 from
    h_G = G (log w)_F + h (log w)_G. Control: its level-4/5 rows equal res_L45.json term by term. The rows go to
    `scratch/res_L6.json` (6.4 MB, sha256 c691f0f3...; regenerate before use).
  - Six new constants (h_FFFFF and the quartic n of log w) enter linearly. The nine rows have coefficient rank 6 at
    random points, so level 6 adds six rational first integrals Phi_6, as level 5 did (control: rank 5 at level 5).
  - Unlike level 5, the three mixed quartic W rows and their first derivatives (n frozen) are inconsistent at random
    points: coefficient rank 5, augmented rank 6 (`brief/level6_consistency.py`; ten points, two primes). The reason
    is structural: D n(A,A,B,B) involves only mixed components. So the component (Dn)(A,A,B,B) of D Phi_6 is a
    first-order expression Psi in the state (no second derivatives), and Psi != 0 on the chart. At levels <= 6 the
    first-derivative locus has eight equations on the sevenfold (four from level 5, four from level 6). Not measured:
    whether Psi vanishes on V(G).
  - (R6), every solution of levels <= 6 is Killing, suffices for (N) by M126 Cor. 3.1, as (R5) does.

## What is wanted

- **Primary: prove (T) at all constants, or (T) for solutions of levels <= 6.** Equivalently: no invariant polar
  divisor of k on such an S. Partial results count if they are uniform in the constants and leave an explicit
  remainder: for example dim S = 3 excluded, or S dominating the positions excluded.
- **What we learn if it works.** (R5) (or (R6)) holds on the guarded chart for real data, at all constants, up to the
  grades of the inputs ([58f63063] and the h_F = 0 classification, being upgraded by M137). With M126 Cor. 3.1 this
  gives (N) for vacuum fields with W != 0 on the axis. A counterexample could then live only on the complex strata
  K Kb = 0 and one-sided Q = 0, which real data avoid, or in an error in an input.
- **If it fails.** Give the surviving object explicitly: an invariant polar configuration (a valuation or face, its
  residue equations, the constants) that passes level 5, and level 6 where you can test it. It is the input of the
  next lane. If a configuration cannot be decided by local or leading-order analysis, say so and why; then a global
  argument is needed there.
- `result.md` answers the critic's test (`rules/BRIEF_REPO.md`): after your result, where can a counterexample still
  live, as an explicit set? If you prove only that no leaf converges to a polar point (angle 1 below) and not that one
  must, the answer is "S whose polar divisors are reached by no converging leaf": the same unknown set as before,
  smaller. Say so if it happens.

## Angle

From the orchestrator and X75's referee; the route is yours.

1. **Polar points.** Extend verdict 8 to alternatives 1 and 3: no leaf converges to a balance of these types along a
   ray, transcendental or not. Then the step that makes it bite: an invariant polar divisor H must force such a leaf.
   That step is not automatic. Near a general point of an invariant divisor the foliation is a product and leaves keep
   their distance from H; leaves reach H only near singular points of the foliation on H. At Siegel-type points they
   pass by without converging. For dim S = 2, a component of H free of singular points is a compact leaf, approached
   only through its holonomy. For dim S = 3 the foliation on the surface H has its own dynamics. Settle these configurations, or
   show that the equations exclude them.
2. **The same in algebraic form.** An invariant prime divisor H over k = infinity is a divisorial valuation nu of C(S)
   with nu(k) < 0. Its residue field C(H) has transcendence degree dim S - 1 and carries the induced nonzero
   derivation. The leading forms of the flow, and of Phi - phi (constancy: every polar part of Phi vanishes on H),
   hold in C(H). For dim S = 2, H is an algebraic orbit of a leading system, open to X73's and X75's place analysis.
   X75's position-divisor proposition, the zero-sum family and the degree bound 23 are the first cases.
3. **Level 6 as a filter.** The rows exist; Psi and the other components of D Phi_6 add equations to every route
   above: the invariant locus, the residue equations on H, the leading families such as the zero-sum family.

Prefer structure to case lists, and arguments uniform in the constants (constant-free leading parts, proper-family
transfer) to sampled constants. A statement on sampled constants says nothing about isolated exceptional values; P*
(M132) is one.

## Setup

- Agent: Astra (gpt-6.2-astra), maximum effort, in the repository (`swarm/ORCH/codex_lane.sh`). Rules:
  `rules/LANE.md`, `rules/COMMON.md`.
- Cores 12-15 (`swarm/sw run X78 ...`), memory 3 GB (`SW_MEM_GB=3`). Beside you: M137 on cores 0-3, X77's referee on
  4-7, M136 (paused) on 8-11.
- Time limit: 4 hours from 12:00 on 3 Dec 2026.
- The cluster is available through `swarm/sw ask` (`rules/LANE.md`).

## Reading

`statements/N_closed_axis.md`; X75 `result.md`, `orbit_closure.md` (the last two sections first),
`regular_position_prime.md`, `principal_asymptotic.md`, `principal_logs.md`, and the indicial parts of `alt1.md` and
`alt3.md`; X73 `fibers.md`, `curvature_ends.md` (intrinsic variables); this lane's `brief/` (scripts and transcripts).
Graph facts: [4033d044], [145cd31a], [58f63063], [90f798f4], [d5aef20e].
