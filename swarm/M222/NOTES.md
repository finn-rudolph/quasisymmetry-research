STATUS 12:42 | now: proving the three valuation lemmas of MomentFieldPuiseuxCore | since last: derivations, chain rule, transport, bootstrap proved; open: exists_uniformizer_core, exists_residue_core, exists_relation_core | next: those three, check.sh, result.md

## Plan

`exists_puiseux_order` splits into
1. the order: M218's `exists_order_pole_of_algebraicIndependent` (proved);
2. the coordinate derivations `∂_s, ∂_t, ∂_z` on `F = ℝ(i,s,t,z,h)` (routine: one generic extension
   lemma along `L ⊆ L(x)`, used for `x` transcendental and for `x` algebraic, char 0);
3. the chain rule for any `D`: `D - Σ (D x) ∂_x` kills the generators, hence `F`;
4. the order bounds at every place over `z = ∞` trivial on `k = ℝ(i,s,t)` (Newton–Puiseux; deep).

## State (12:42)

`exists_puiseux_order` is proved except for three named lemmas in
`QS/Lib/MomentFieldPuiseuxCore.lean` (K algebraically closed, `k̄` = elements algebraic over `k`,
`E₁ = k̄(z,h)`): `exists_uniformizer_core` (discreteness), `exists_residue_core` (residue field
`k̄`), `exists_relation_core` (separable relation over `k(π)`).

Modules (all new, `QS/Lib/`):
- `MomentFieldPuiseuxExtend`: extension of a derivation along `L ⊆ L(x)` (transcendental, algebraic).
- `MomentFieldPuiseuxCoords`: `IsDerivInto`, coordinate derivations along the tower, chain rule.
- `MomentFieldPuiseuxLocal`: M221's continuity argument for a derivation of a subfield; bounds on
  `k'(π)`.
- `MomentFieldPuiseuxCore`: the argument in an algebraically closed field (bootstrap
  `ord dπ ≥ ord π` from the unit `z⁻¹/πᵉ`).
- `MomentFieldPuiseuxBound`: `ordGe_derivOn_of_isAlgebraic` (transport to `AlgebraicClosure K`)
  and `ordGe_coordDerivs`.
