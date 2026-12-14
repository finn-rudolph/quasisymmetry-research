STATUS 13:00 | now: done | since last: check.sh PASS on f3a65d9, result.md written | next: none (exists_puiseux_order proved, no open lemmas)

## Plan

`exists_puiseux_order` splits into
1. the order: M218's `exists_order_pole_of_algebraicIndependent` (proved);
2. the coordinate derivations `∂_s, ∂_t, ∂_z` on `F = ℝ(i,s,t,z,h)` (routine: one generic extension
   lemma along `L ⊆ L(x)`, used for `x` transcendental and for `x` algebraic, char 0);
3. the chain rule for any `D`: `D - Σ (D x) ∂_x` kills the generators, hence `F`;
4. the order bounds at every place over `z = ∞` trivial on `k = ℝ(i,s,t)` (Newton–Puiseux; deep).

## State (12:55)

`exists_puiseux_order` is proved (commit f3a65d9); `#print axioms` gives
`propext, Classical.choice, Quot.sound`. Consumer `QS.Proofs.MomentFieldDegree` builds.

Modules (all new, `QS/Lib/`):
- `MomentFieldPuiseuxExtend`: extension of a derivation along `L ⊆ L(x)` (transcendental, algebraic).
- `MomentFieldPuiseuxCoords`: `IsDerivInto`, coordinate derivations along the tower, chain rule.
- `MomentFieldPuiseuxLocal`: M221's continuity argument for a derivation of a subfield; bounds on
  `k'(π)`.
- `MomentFieldPuiseuxPlace`: algebraic matroid closure `acl` and exchange; discreteness
  (`exists_uniformizer_core`), residue field `k̄` (`exists_residue_core`, `K` algebraically closed),
  separable relations over `k(π)` (`exists_relation_core`).
- `MomentFieldPuiseuxCore`: the argument in an algebraically closed field (bootstrap
  `ord dπ ≥ ord π` from the unit `z⁻¹/πᵉ`).
- `MomentFieldPuiseuxBound`: `ordGe_derivOn_of_isAlgebraic` (transport to `AlgebraicClosure K`)
  and `ordGe_coordDerivs`.
