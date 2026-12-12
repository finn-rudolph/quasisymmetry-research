# X141 brief notes (brief writer, 12 Dec)

## Closest earlier work

- **Plunk and Helander 2018** (arXiv:1801.02990; JPP 84, 905840205; not in `refs/`).
  - They solve the same linear problem: their eqs. (31) and (34), with P₁ = R h_n.
  - They show single-surface QA about ∇φ formally to all orders (§3.2.3-3.2.4, Vekua index 2), and that global QA is
    impossible (App. F).
  - They give no convergence proof and no filling argument. With complex amplitudes ι₂ ≠ 0.
  - S5 cites them only for the linear system.
- **Sengupta, Paul, Weitzner and Bhattacharjee** (`refs/Exact_QS_surface.tex`): numerical local solutions near an
  axisymmetric surface. They cannot be filled, because Neumann uniqueness forces c∇φ inside (S5, "The filling
  constraint").
- **X72.**
  - §5 [d67d502a] gives the reflection-equivariant class (closed lines, nested tori). Its period function excludes
    transverse generators near revolution.
  - §12 [3a5d9eb7]: QS on a collar forces c∇φ.
  - Both are accepted in outline. `swarm/X72/REVIEW.md` already notes that Plunk and Helander's single-surface
    solvability does not conflict with §12.
- **M126 Theorems 8-8″** [eb26a91d]: analytic families of QS pairs out of c∇φ on a volume are rigid. That is a volume
  statement, not one leaf.
- **S5** (`rounds/R21/strategy/strategy.tex`, unrefereed) is the source of the lane.

## What is new

An actual (not formal) single-leaf QS vacuum torus has not been constructed, here or in the cited literature. The lane
asks for one: analytic, filled by nested tori up to a closed axis, continued across the leaf, and with no Euclidean
symmetry of the field alone.

## First test

- **What I computed.** `brief/oblique_svd.py`, output `brief/oblique_svd.txt`, 9 s on cores 4-7. Its sha256 is
  4886087237489de188954f20b5c8ca2f0414cc1310ecd738f975d73f410cd192. Command, from the repository root:
  `SW_TIMEOUT=2400 swarm/sw run X141 swarm/X141/brief/oblique_svd.py --validate 0.3 1 60 0.1 2 60 0.1 4 80 0.1 8 120 0.1 16 200 0.1 32 400 0.1 32 800 0.1 64 900 0.3 2 60 0.3 8 120 0.3 16 250 0.3 32 800 0.2 48 1200 | sed '/^\[sw\] /d' > swarm/X141/brief/oblique_svd.txt`
  - It computes the singular values of the linearized one-leaf map at the round torus, mode by mode.
  - The basis is the exact toroidal harmonics.
  - Checks: Legendre log-derivatives against mpmath (3e-16), the n = 1 kernel against the rigid motions (4e-16), and
    a basis doubled.
- **What it decided.** S5 left open whether the inboard equator gives an adjoint near-kernel, i.e. "no tame inverse
  when n is unbounded". At the reference the answer is no.
  - There is one kernel vector per parity and no cokernel up to n = 64 (a n² ≈ 460).
  - The smallest nonzero singular value is c(a)/√(a n²), followed by an oscillator ladder (about √2, √3 times it).
  - In shape units the inverse is bounded uniformly in n.
  - The kernel localizes at the inboard equator, which matches the localization reported by Plunk and Helander and by
    Sengupta et al.
  - So the lane starts at the nonlinear problem.
- **Evidence level:** numerical (float64), internally checked.

## Likely failure point

The nonlinear step. A Newton or Nash-Moser scheme needs an inverse estimate at non-axisymmetric nearby domains, in
analytic norms.
- There modes couple.
- The characteristic set becomes the line of maximal |B| on the leaf, with the sign of a Poisson bracket to control.
- This is a lot for 4 h. The likely outcome is a precise reduction plus a numerical branch.

A finite-order obstruction is unlikely: Plunk and Helander solve every order, and the first test finds no cokernel.

**A heuristic for convergence.** Seed with mode N. At order k, the source in mode kN has poloidal frequencies up to
about k a N². That is far below the characteristic frequency a k²N² of mode kN, where the inverse is elliptic. But the
lower modes generated at order k do meet their characteristic frequencies, so convergence still has to be proved.

## Recommendation

**Ask the user first.** The open point is definitional, not technical.
- Lane 3 can only give *resonant* QA: ι = 0, symmetry direction along B, C = ∞. Transverse QS is excluded in this class
  near revolution (X72 §5).
- `OPEN_QUESTIONS.md`'s literal Boozer-angle definition admits a resonant leaf.
- `PROBLEM_STATEMENT.md` says the Boozer form is "equivalently the two-term form with C = C(ψ)", and that form excludes
  it. The equivalence fails exactly here, as S5 says too (§1.1, "Record two verdicts in the resonant case").

**If a resonant leaf counts: launch.**
- It serves the aim directly: a candidate rigorous positive answer to Question 2 with a field that is not axisymmetric.
- The first test removes the main technical doubt S5 raised, and Plunk and Helander supply formal solvability.

**If the user wants finite C: do not launch.** The transverse routes are S5's lane 10 (reversible vacuum QP away from
revolution) and lane 5 (pressure series).
- One more candidate is Plunk and Helander without the reflection, where ι₂ ≠ 0 and QA is transverse formally to all
  orders.
- Its obstacle is nested tori up to the axis: the field-line map is near the identity and has generic islands. It
  would need an integrability mechanism, and I see no cheap one.

**What the brief changed against S5's lane 3, and why:**
1. The pilot S5 proposed (modes to 64, the adjoint nullspace at the inboard equator) is done (first test), so the
   brief starts at the nonlinear problem.
2. It adds Plunk and Helander's all-orders formal solvability. A "first nonlinear solvability obstruction" at finite
   order is therefore not where to look; convergence is.
3. It requires the analytic class explicitly, for the continuation across ∂Ω.
4. It puts the resonant nature first, with the definitional caveat.

**For the referee.** I re-derived by hand:
- δG = 2R⁻⁴(h_φφ − R h_R);
- ∂_ν h = R⁻²∂_φρ;
- P₁ = R h_n;
- the Neumann shape derivative in S5's (shape).

The numerics agree with S5's proposed linear result (dimension 2 for a n² < c) and extend it to a n² ≈ 460.

**For the orchestrator.** X142 (two QS traces) works with the same operator W_n, so `brief/oblique_svd.py` may be
useful there.
