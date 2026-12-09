Written 9 Dec 10:23 EST (`date`), from the blind packet `review/blind/` only (statements and `QS/Defs/Space.lean`,
`Curves.lean`, `Pairs.lean`, comments removed) and Mathlib's source; nothing else of the lane read before.

# Back-translation of (N) and its witnesses (M168)

## The definitions, unfolded

- `E3 = EuclideanSpace ℝ (Fin 3)`: ℝ³ with the Euclidean inner product and norm.
- `cross v w`: Mathlib's `crossProduct` on the underlying `Fin 3 → ℝ`,
  `![v1 w2 - v2 w1, v2 w0 - v0 w2, v0 w1 - v1 w0]`: the usual v × w.
- `partialDeriv F x j i = (DF(x) e_j)_i = ∂_j F_i(x)` (`EuclideanSpace.single j 1 = e_j`).
- `curl F x = (∂_1F_2 - ∂_2F_1, ∂_2F_0 - ∂_0F_2, ∂_0F_1 - ∂_1F_0)`: the usual curl. `divergence F x = Σ ∂_iF_i`.
  Both are 0 (junk) where F is not differentiable.
- `IsClosedCurve γ L`: L > 0, γ L-periodic, γ ∈ C¹(ℝ, ℝ³), γ injective on [0, L), γ'(t) ≠ 0 for every t. So γ
  is a C¹ embedding of the circle ℝ/Lℤ (injective and continuous from a compact space) with nowhere zero velocity:
  a closed embedded C¹ curve Γ = γ(ℝ). `deriv γ t` is the true derivative (γ is C¹ on all of ℝ).
- `tangentLine γ t = span{γ'(t)}`, a line; `normalPlane γ t = γ'(t)^⊥`, a plane.
- `IsPair k γ N B u` (k ∈ ℕ∞ω, the order of `ContDiff`):
  1. 1 ≤ k;
  2. N ⊆ ℝ³ open, Γ ⊆ N (no connectedness asked);
  3. B ∈ C^k(N), u ∈ C¹(N) (`ContDiffOn` on the open set N);
  4. on N: curl B = 0, div B = 0, div u = 0, [u, B] = 0, u·B = 1, where `VectorField.lieBracket ℝ u B x =
     DB(x)u(x) − Du(x)B(x) = (u·∇)B − (B·∇)u` (checked in the source: `fderiv W x (V x) − fderiv V x (W x)`);
  5. on Γ: B(γ(t)) ≠ 0 (redundant: u·B = 1 on N ⊇ Γ), B(γ(t)) ∈ span{γ'(t)} (Γ is a field line of B, as a set),
     u(γ(t)) ∈ span{B(γ(t))} (u ∥ B on Γ; with u·B = 1, u = B/|B|² on Γ).
- `beta B u p v w = ⟨D(B × u)(p) v, w⟩`, the derivative of the field B × u at p in direction v, paired with w.
- `IsEllipticAt γ B u t`: β_{γ(t)}(v, v) > 0 for every nonzero v ⊥ γ'(t), or < 0 for every such v: β at γ(t),
  restricted to the normal plane, is definite (either sign; the order B × u against u × B only flips the sign,
  so it does not matter).

`∞` in `IsPair ∞` and `ContDiffOn ℝ ∞` (with `open scoped ContDiff`) is `((⊤ : ℕ∞) : ℕ∞ω)`, smooth, not ω
(analytic): checked in Lean, `QS.N` is `Iff.rfl` to the same statement written with `((⊤ : ℕ∞) : WithTop ℕ∞)`, and
`(∞ : WithTop ℕ∞) ≠ ⊤` by `decide` (scratch file, not kept).

## QS.N in plain mathematics

For every closed embedded C¹ curve Γ = γ(ℝ) (γ L-periodic, as above), every open N ⊇ Γ and every pair of fields B
∈ C^∞(N), u ∈ C¹(N) with, on N, curl B = 0, div B = 0, div u = 0, [u, B] = 0, u·B = 1, and, on Γ, B tangent to Γ
and u parallel to B: at no point γ(t) of Γ is the bilinear form β(v, w) = ⟨∂_v(B × u), w⟩ definite on the normal
plane γ'(t)^⊥.

That is: a curl-free, divergence-free smooth field with a quasisymmetry generator u (div u = 0, [u, B] = 0,
u·B = 1) has no closed field line on which u ∥ B and the transverse "Hessian" of B × u is definite at one point —
no elliptic magnetic axis, even at one point.

## Junk values

- `fderiv` in `curl`, `divergence`, `lieBracket`, `beta`: all evaluated at points of the open set N, where B (C^∞)
  and u (C¹) are differentiable, and so is B × u (bilinear in B, u). No junk.
- `deriv γ t`: γ is C¹ on ℝ. No junk.
- Nothing is divided, no square root, no ℕ subtraction. The inner product is the Euclidean one.
- Off N, B and u are arbitrary and never read.

## Remarks that bear on the meaning

- **β kills the tangent on both sides, at points of Γ, for any (B, u) with u ∥ B on Γ and B tangent to Γ** (no
  symmetry needed): β(γ', w) = ⟨(d/dt)(B × u)(γ(t)), w⟩ = 0 since B × u = 0 along Γ; β(v, B) = 0 by
  differentiating ⟨B × u, B⟩ ≡ 0 along v at a point where B × u = 0. So the definiteness on γ'^⊥ is the
  definiteness of the induced form on ℝ³/span{γ'}: it does not depend on the complement chosen (γ'^⊥, B^⊥, any
  other). Good: the formalization's choice of the orthogonal complement loses nothing.
- **β is symmetric for a pair**: D(B × u) is symmetric iff curl(B × u) = 0, and curl(B × u) = B div u − u div B
  + (u·∇)B − (B·∇)u = [u, B] = 0. So β is the Hessian of a local potential ψ with B × u = ∇ψ, ψ critical along Γ;
  "elliptic at γ(t)" is "ψ has a nondegenerate transverse extremum at γ(t)". This matches ellipticity in the
  usual sense without naming ψ.
- **u·∇|B| = 0 follows** on N: u·∇(|B|²/2) = B·(u·∇)B = B·(B·∇)u (by [u, B] = 0) = −u·(B·∇)B (by (B·∇)(u·B) = 0)
  = −u·∇(|B|²/2) (by curl B = 0). Only first derivatives are used.

## Satisfiable? Trivial?

- **The hypotheses can be met.** Example: B = e_φ/R (R the distance to the z-axis), u = R e_φ on N = {R > 0};
  curl B = div B = div u = 0, u·B = 1, u = R²B so [u, B] = (∂_φ R⁻²)∂_φ = 0; any horizontal circle about the
  z-axis is a closed field line with u ∥ B. There B × u ≡ 0, so β = 0: not elliptic, consistent with (N).
  `N_witness_pair` asserts such an example exists.
- **Not trivially true:** dropping curl B = 0 (`N_witness_elliptic`) or [u, B] = 0
  (`N_witness_elliptic_vacuum`) and asking for ellipticity, the witnesses assert examples exist: each of these two
  hypotheses is needed. Nothing else in the hypotheses forces β = 0 on γ'^⊥ by a short argument that I see.
- **Not trivially false:** a counterexample is a vacuum quasisymmetric field with an elliptic closed magnetic axis
  (at one point), the open problem itself.

## The witnesses in plain mathematics

- `N_witness_pair`: there are a closed curve γ, an open N, B, u with `IsPair ∞ γ N B u`. Shows the hypotheses of
  `QS.N` are not vacuous.
- `N_witness_elliptic`: there are γ, N, B, u with every condition of `IsPair ∞` except curl B = 0 (k ≥ 1 is moot
  at ∞), with curl B ≠ 0 somewhere in N, and β definite on the normal plane at **every** point of Γ. Shows that
  without curl B = 0 the conclusion fails (even everywhere on Γ).
  The conjunct "∃ x ∈ N, curl B x ≠ 0" is weak (N need not be connected, the point may be far from Γ), but
  harmless: if `QS.N` holds, any witness must have curl B ≠ 0 in every open set containing Γ, else shrinking N
  gives a counterexample to `QS.N`. The witness's real content is "(N) without curl B = 0 is false".
- `N_witness_elliptic_vacuum`: the same with curl B = 0 kept and [u, B] = 0 dropped, [u, B] ≠ 0 somewhere in N,
  and β definite at **one** point of Γ. Shows that without [u, B] = 0 the conclusion fails. Same remark on the
  "somewhere" conjunct. (Without [u, B] = 0, β need not be symmetric; definiteness of β(v, v) is that of its
  symmetric part, and the remark on the tangent still holds, so ellipticity is still well defined.)
