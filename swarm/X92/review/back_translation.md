# X92 careful review: blind back-translation

Written Wed 9 Dec 09:40 EST 2026 (`date`), from the blind packet `review/blind/` (made by `lean/check.sh blind` on
`QS/Statements/N.lean`, `N_witness_pair.lean`, `N_witness_elliptic.lean`, `N_witness_elliptic_vacuum.lean`; project
files `QS/Defs/Space.lean`, `Curves.lean`, `Pairs.lean`) and the Mathlib source only. Nothing of the source, of
`N.md`, `result.md`, `BRIEF.md` or of lane X90 read before this file was written.

## The definitions, unfolded to Mathlib

- `E3 = EuclideanSpace ℝ (Fin 3)`: ℝ³ with the Euclidean inner product `⟪v, w⟫ = Σ v_i w_i` and norm.
- `E3.cross v w`: Mathlib's `crossProduct` (`![a1 b2 - a2 b1, a2 b0 - a0 b2, a0 b1 - a1 b0]`), the usual
  right-handed v × w, transported through `WithLp`.
- `E3.partialCoord F p c d = (fderiv ℝ F p e_d)_c = ∂_d F_c (p)` (`e_d = EuclideanSpace.single d 1`, the standard
  basis vector). Junk: 0 where F is not differentiable at p.
- `E3.div F p = Σ_i ∂_i F_i (p)`; `E3.curl F p = (∂_1F_2 − ∂_2F_1, ∂_2F_0 − ∂_0F_2, ∂_0F_1 − ∂_1F_0)`: the usual
  divergence and curl (checked index by index).
- `ClosedCurve`: γ : ℝ → ℝ³, L > 0, γ L-periodic, γ injective on [0, L), γ ∈ C¹(ℝ), γ'(t) ≠ 0 for all t. So the
  image Γ = γ(ℝ) is a closed embedded C¹ curve (injectivity on [0, L) makes L the least period; an injective
  continuous map of the circle ℝ/Lℤ is an embedding). `deriv` is the true derivative (γ is C¹).
- `tangentLine t = span{γ'(t)}` (a line, since γ'(t) ≠ 0); `normalPlane t` = its orthogonal complement
  (`Submodule.orthogonal`, `{v | ∀ u ∈ K, ⟪u, v⟫ = 0}`), a plane.
- `PairConditions k Γ U B u` (k : `WithTop ℕ∞`, B u : ℝ³ → ℝ³):
  1 ≤ k; U open; Γ ⊆ U; B ∈ C^k(U); u ∈ C¹(U); div B = 0 and div u = 0 on U; ⟪u, B⟫ = 1 on U; B ≠ 0 on Γ;
  B(γ(t)) ∈ span{γ'(t)} (B tangent to Γ); u(γ(t)) = c B(γ(t)) for some c ∈ ℝ (u parallel to B on Γ).
- `IsPair k Γ U B u`: `PairConditions` and, on U, curl B = 0 and `lieBracket ℝ u B = DB(u) − Du(B) = 0`
  (Mathlib: `lieBracket V W x = DW(x)(V x) − DV(x)(W x)`), i.e. [u, B] = 0.
- `axisBeta B u p v w = ⟪D(B × u)(p) v, w⟫ =: β_p(v, w)`.
- `EllipticAt Γ B u t`: v ↦ β_{γ(t)}(v, v) is positive definite on the normal plane at t, or negative definite there.
- `∞` (`open scoped ContDiff`) is `((⊤ : ℕ∞) : WithTop ℕ∞)`, i.e. C^∞, not analytic (`ω`); confirmed by `#print`
  with `pp.notation false`: `QS.IsPair (WithTop.some ⊤) ...`.

## The statements in plain mathematics

**`QS.N`.** Let Γ = γ(ℝ) be a closed embedded regular C¹ curve in ℝ³, U ⊇ Γ open, B ∈ C^∞(U, ℝ³), u ∈ C¹(U, ℝ³)
with, on U,
  div B = 0, curl B = 0, div u = 0, ⟪u, B⟫ = 1, [u, B] = 0,
and on Γ: B ≠ 0, B tangent to Γ, u parallel to B. Then at no point p = γ(t) is the quadratic form
v ↦ ⟪D(B × u)(p) v, v⟫ definite (positive or negative) on the normal plane T_pΓ^⊥.
(In words: a smooth curl-free, divergence-free field B with a commuting divergence-free u normalized by u·B = 1,
i.e. a quasisymmetric vacuum field with symmetry u, has no closed field line Γ on which u ∥ B and along which the
transverse Hessian of the local flux function ψ, ∇ψ = B × u, is definite at even one point.)

Remark: under the hypotheses curl(B × u) = B div u − u div B + (u·∇)B − (B·∇)u = [u, B] = 0 on U, so D(B × u)(p)
is symmetric and β_p is the Hessian of a local primitive ψ of B × u; B × u = 0 on Γ, so β_p(T, ·) = 0 for T
tangent, and definiteness on the normal plane is the transverse nondegenerate extremum of ψ. The Lean form only uses
the quadratic form v ↦ β(v, v), so it needs no symmetry and no ψ.

**`QS.N_witness_pair`.** There are Γ, U, B, u satisfying all the hypotheses of `QS.N` (with k = ∞).

**`QS.N_witness_elliptic`.** There are Γ, U, B, u with all the `PairConditions` (k = ∞), [u, B] = 0 on U,
curl B ≠ 0 at some point of U, and β definite on the normal plane at some point of Γ. So `QS.N` fails without
curl B = 0.

**`QS.N_witness_elliptic_vacuum`.** The same with curl B = 0 on U, [u, B] ≠ 0 at some point of U, and β definite
at some point of Γ. So `QS.N` fails without [u, B] = 0.

## Junk values

- `fderiv` in `div`, `curl`, `lieBracket`: evaluated only at x ∈ U; B and u are C¹ on the open U (k ≥ 1), hence
  differentiable at x: no junk.
- `fderiv` of x ↦ B(x) × u(x) in `axisBeta`: at γ(t) ∈ U, where B and u are differentiable and the cross product
  is a bounded bilinear map: no junk.
- `deriv γ`: γ is C¹ on ℝ: no junk; γ'(t) ≠ 0 is a hypothesis, so the tangent line is a line, not {0} (with
  γ'(t) = 0 the normal plane would be all of ℝ³).
- No division, square root, log, ℕ subtraction, `∑'`, or sup norm (`E3` is Euclidean).
- Values of B, u outside U are free and never used.
- `1 ≤ k` is a field of `PairConditions`; at k = ∞ it holds trivially.

## Satisfiability and triviality

- Hypotheses of `QS.N` can be met (that is `N_witness_pair`): e.g. B = e_φ/R (the field of a line current on the
  z-axis), u = R e_φ = (−y, x, 0), U = {R > 0}, Γ the circle R = 1, z = 0: div B = curl B = 0, div u = 0,
  u·B = 1, [u, B] = 0 (B is invariant under rotation about the z-axis, u generates it), B tangent and u ∥ B on Γ.
  There u ∥ B everywhere, B × u ≡ 0, β ≡ 0: not elliptic, as `QS.N` says.
- Not trivially true: the two elliptic witnesses show that each of curl B = 0 and [u, B] = 0 is needed (dropping
  either, an elliptic example exists). No local contradiction: on Γ, β(T, ·) = 0 and, if β is symmetric, the trace of
  β on the normal plane equals div(B × u) = u·curl B − B·curl u; in vacuum this is −B·curl u, which the local
  conditions at Γ do not fix (from ∇(u·B) = 0 one gets only B × curl u = −2(u·∇)B). The closedness of Γ is
  essential: for the straight axis (z-axis) the pair B = e_z, u = e_z + (−y, x, 0) satisfies every local condition
  and β = −Id on the normal plane, elliptic. So `QS.N` is a global (deep) statement, not one about the jet at a point.
- Not trivially false: the axisymmetric case agrees with it (at a critical point of an axisymmetric vacuum flux
  function, Δ*ψ = ψ_RR + ψ_zz = 0, so no O-point; this is the classical "no magnetic axis in an axisymmetric vacuum").

## Observations for step 2 (to compare with the source)

1. u is only C¹ and B C^∞, Γ C¹; k is a parameter of `PairConditions`/`IsPair`, fixed to ∞ in all four statements.
2. The redundancy B ≠ 0 on Γ (it follows from ⟪u, B⟫ = 1) is harmless.
3. "u parallel to B on Γ" is a hypothesis (not derived): it makes Γ a critical curve of ψ. To check against the
   source's definition of an axis.
4. "Elliptic" means definite on the normal plane at one point γ(t); `QS.N` forbids it at every t.
5. U is any open neighbourhood of Γ, not necessarily connected or a tube; the conditions hold on all of U.
