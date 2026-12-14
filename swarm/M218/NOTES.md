STATUS 11:00 | now: general helpers (place at a finite point, degree formula, extension from any subfield) | since last: exists_order_pole PROVED (3 axioms), commit 820a1bd | next: general extension without algebraicity for the Puiseux problem

# M218 notes

Plan (route):
1. `exists_isOrder_extension` (general): field hom `φ : M →+* K`, order `ordM` on `M`, every `x : K`
   algebraic over `M` via `φ` ⇒ an order on `K` extending `ordM`. Chevalley
   (`IsLocalRing.exists_factor_valuationRing`) on the valuation subring `{ordM ≥ 0}` of `M`, then
   `Valuation.exists_map_pow_eq_map_algebraMap_of_isAlgebraic` (v(x)^n = v(φ r)), ord x := ordM r / n.
2. Degree order `-intDegree` on `RatFunc F`.
3. Transcendence basis `t ∋ z` of `K/k`, `F = k(t \ {z})`, `φ : RatFunc F → K`, `X ↦ z`.

Done (commit 820a1bd): `QS/Lib/MomentFieldValuationExtend.lean` (`IsOrder.valuationSubring`,
`exists_isOrder_extend`), `QS/Lib/MomentFieldValuationPole.lean` (`isOrder_neg_intDegree`,
`exists_isOrder_pole`), `exists_order_pole` proved in `MomentFieldPlace.lean` (only the proof,
docstrings and one plain import changed). Axioms: propext, Classical.choice, Quot.sound.

Plan for the general extension (K/M arbitrary): transcendence basis B of K/M, R = O_M[B]
localized at the prime I = ker(O_M[B] → κ[B]); Chevalley for R; a polynomial with a unit
coefficient is a unit of R, so v(F[B]) = v(M) (Gauss content without Gauss's lemma); then
the algebraic step as before.
