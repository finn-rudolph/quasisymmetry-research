# X142: do two QS traces destroy the near-axisymmetric kernel? (R21, Question 2.b)

Round 21's aim (`rounds/R21/aim.md`): examples for Section 2 of `OPEN_QUESTIONS.md`, or evidence that none exist;
the field itself must not be axisymmetric (the user, 12 Dec). This lane is item 4 of the R21 strategy agent S5
(`rounds/R21/strategy/strategy.tex`, Sec. "Recommended lanes, in order"). S5's arguments are unrefereed.
Rules: `rules/LANE.md`, `rules/COMMON.md`.

## The problem

**Setting.** Let B_0 = ∇φ be the toroidal vacuum field: up to scale, the only axisymmetric vacuum field tangent to a
torus of revolution (X72 Sec. 9). Let
D_2 ⊂ {R > 0} be a meridional disk with boundary Γ_2, T_2 its solid torus of revolution, and Γ_1 ⊂ D_2 a simple
closed curve with Γ_1 ∩ Γ_2 = ∅ (T_1 its torus of revolution). Take a branch B_ε, jointly real-analytic in (ε, x)
on a neighbourhood of closed(T_2), with B_ε = B_0 at ε = 0. Let it have two smoothly moving flux tori S_i(ε) → T_i, both
exactly quasisymmetric for small ε > 0 in the sense of `OPEN_QUESTIONS.md` Sec. 2: Boozer form, or the equivalent
rank-one test (S5 Sec. 1, eq. (minor)), resonant case G = B·∇|B|² = 0 included. The helicities are free and may
differ between the tori. The vacuum case comes first; the magnetostatic case is in item 3 below.

**The linear problem** (S5 Sec. "The linear problem with one and two surfaces"; X72 `lane/result.md` Sec. 9). First fit
away the four rigid motions that move the axis of ∇φ. The first non-zero Taylor coefficient of the field is then ∇h,
with h single-valued and harmonic on T_2 and h = Σ_{n≠0} h_n(R, z) e^{inφ}. QS on both tori at that order requires,
for every n ≠ 0,

    L_n h_n := ∂_R²h_n + ∂_R h_n / R + ∂_z²h_n − n² h_n / R² = 0   in D_2,
    W_n     := R ∂_R h_n + n² h_n = 0                              on Γ_1 and on Γ_2.

For n = 1 the rigid motions h_1 = (a + bz)/R have W_1 ≡ 0. The one-curve kernel
K_n(D) = {h : L_n h = 0 in D, W_n = 0 on ∂D} is the tangential oblique derivative problem of Plunk and Helander.
It has exactly two independent solutions for every D and every n (their Sec. 3.2.2, after Vekua). So an inner
curve exists iff, for some real combination of the two, W_n has a closed nodal curve strictly inside D_2.

1. **Audit S5's two-torus theorem** (S5 Sec. "All frequencies for two confocal circular sections"). Claim: let
   Γ_1, Γ_2 be two distinct circles of one toroidal coordinate system, (R² + (z − z_c)² + d²)/(2dR) = cosh q_i,
   any aspect ratio. Then for n ≥ 2 the simultaneous kernel is zero. Consequence: every such analytic vacuum branch
   is, after a rigid motion, the field ∇φ. Smooth branches are rigid formally (flat dependence on ε stays open).
   Rederive this independently: the hyperbolic factorization W_n/√R = ((n−1)/2) U_+ + ((n+1)/2) U_−, the Wronskian
   monotonicity of y_+/y_−, and the step U_± = 0 ⇒ h_n = 0. In the Taylor-coefficient argument, check the rigid
   fitting, the zero mode, the moving tori, unfixed and different helicities, and the resonant case. Also check S5's
   thin-disk statement for arbitrary inner curves (a n² < c) and its sign test (h of one sign on Γ_2 ⇒ no inner
   curve). Write the complete proof.
2. **General nested curves.** For Γ_2 a circle of any aspect ratio, and then for general Γ_2: is there an n ≥ 2 and
   an element of K_n(D_2) whose W_n vanishes on a closed curve strictly inside D_2? Wanted: either a proof that
   there is none, uniform in n (a frequency cutoff alone does not settle anything), or an explicit pair (Γ_1, Γ_2)
   with a nonzero simultaneous kernel, exact or certified.
3. **Beyond vacuum.** Analytic magnetostatic branches (B_ε, p_ε) out of B_0 = ∇φ, with pressure and current; this
   is X72 Sec. 10's setting with QS on two tori in place of QS on a volume. The brief writer's reading: at the first
   order k where the field is not axisymmetric, the non-axisymmetric part is still a harmonic gradient (X72 Sec. 10).
   The tori's displacements below order k are axisymmetric, by tangency. An earlier axisymmetric poloidal
   coefficient changes only the axisymmetric parts of the QS test. Then the two-trace problem above is again the
   whole order-k condition, and items 1 and 2 extend to these branches. Check this reading; if it holds, state and
   prove the extension.

## What is known

- **S5's arguments** (unrefereed): `rounds/R21/strategy/strategy.tex` l. 689-770. Its symbolic checks of the
  linearized G, the commutator and the factorization are internal checks only: `rounds/R21/strategy/checks.py`
  l. 120-148, output `checks.txt`. The brief writer re-derived the linear confocal argument by hand and found no gap
  (internally checked). The nonlinear Taylor-coefficient paragraph was not checked line by line.
- **Volume and collar rigidity near ∇φ** (the 2.a analogue): X72 Sec. 9 (the same linearization; K = −2R⁻⁴W_n on
  mode n). X72 Sec. 10 [fff33442] (analytic pressure branches out of ∇φ with QS on a volume are axisymmetric).
  X72 Sec. 12 [3a5d9eb7] (C^80 neighbourhood theorem, QS on an inner collar). Sec. 11: the volume estimate has no
  uniform constant over shapes (high helical modes). Files: `swarm/X72/lane/result.md` l. 455-692;
  `swarm/X72/REVIEW.md`. Analytic (N)-families from an axisymmetric field: [eb26a91d].
- **One torus** (Question 2 in this regime): Plunk and Helander, J. Plasma Phys. 2018, arXiv:1801.02990 (not in
  `refs/`). Their (31) and (34) with P_1 = R h_n are the system above. They report exactly two solutions (Vekua 1953;
  Miranda 1970, Ch. III, Sec. 23), one-surface QA "to all orders in the expansion", and no global QA in vacuum.
- **The brief writer's first test** (`swarm/X142/BRIEF_NOTES.md`; scripts and outputs in `swarm/X142/brief/`). This
  is numerical evidence (CLAIM), not proof. Outer circles of aspect ratio 1.2-10 and n ≤ 16 were tested.
  - K_n is two-dimensional, one element even and one odd in z.
  - S5's sign test applies only to thin tori at low n. At aspect ratio 2 it already fails for the even element at
    n = 2.
  - As n grows and the torus thickens, the kernel elements concentrate exponentially on the inboard side, by up to
    60 orders of magnitude across the disk at n ≤ 16. W_n oscillates along the inboard part of Γ_2. Its nodal lines
    are hairpins attached to that part.
  - No closed interior nodal curve of any combination was found. In multiprecision the common zeros of
    (W_even, W_odd) all have one winding sign.
- **Pitfalls met in the first test.**
  - Float64 cannot resolve the outboard region for n ≳ 6: round-off there produced thousands of spurious closed
    nodal curves. python-flint (arb) at 256 bits works and takes seconds per case.
  - Do not interpolate the normalized phase (W_even, W_odd)/|W|. Where one function dominates, the phase turns
    through 180° within a grid cell, and interpolation fabricates closed curves. Work with signs of the raw values.

## What is wanted, and what we learn

Results with proofs at the level a referee can check line by line, each with its evidence level.

- **If items 1 and 3 hold:** two QS tori are rigid at first order near the toroidal vacuum field, for confocal
  pairs, at every aspect ratio and frequency, with any helicities, in vacuum and (item 3) with pressure and current.
  One torus is not rigid there: K_n is two-dimensional (Plunk and Helander). This is the first rigorous separation
  of Question 2 from 2.b in a regime, and evidence for "none exist" in 2.b.
- **If item 2 is answered "none":** the same holds for every pair of nested tori of revolution. Every analytic
  branch out of ∇φ with two QS tori is then excluded, whatever the reference shapes.
- **Where a counterexample can still live if all of this succeeds:**
  - Fields at finite distance from ∇φ. Fields near ∇φ have small rotational transform (heuristic), so optimized QA
    stellarators, with finite non-axisymmetry, are not in this regime.
  - Branches out of axisymmetric equilibria with an O(1) poloidal field (Solov'ev, tokamak-like). There the
    linearization has the divisor n + mι and resonant surfaces: [0b1d2410]. The one-torus analogue there is M45's
    test [4db99d57], where kernels occur only on exceptional tori (numerical, [076c6e13]).
  - Flat smooth branches, and sequences that are not branches.
- **If item 2 has a solution:** the inner curve is a nodal curve of an element of the two-dimensional K_n(D_2).
  That pair is the first-order seed of a two-torus vacuum branch. The next question is second-order solvability.

## The angle (from the setup)

S5's lane 4: first the independent audit, then general inner curves through Sec. "The linear problem with one and
two surfaces", with "independent PDE and interval arithmetic, no large elimination". Two observations, not a
route:
- The confocal proof is a Sturm-type monotonicity in the hyperbolic radius. Item 2 asks whether something like it
  survives for nested curves that are not concentric.
- At high n the kernel lives on the inboard part of Γ_2, where ∂_R points into D_2, between the two points where
  ∂_R is tangent to Γ_2.

## Setup

Astra (Codex, gpt-6.3-astra), effort xhigh, in the repository. Cores 8-11, 3 GB on the workstation; the cluster
is available (`rules/LANE.md`, Cluster). Time limit 4 h.

## Reading

- `rounds/R21/strategy/strategy.tex`: l. 58-93 (the QS test on one torus), l. 689-770 (the linear problem, the
  confocal theorem); `checks.py` l. 120-148.
- `swarm/X72/lane/result.md` Sec. 9-10 (l. 455-546), Sec. 12 (l. 589-692, statement only).
- Plunk and Helander, arXiv:1801.02990, Sec. 3.2.
- `swarm/X142/brief/` and `swarm/X142/BRIEF_NOTES.md` (first test).

Started 2026-12-12 15:09 workstation time. Finish by 19:09.
