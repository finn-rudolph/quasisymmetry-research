STATUS 11:08 | now: done, finishing | since last: final check.sh PASS on 1f18a66; added bridge (orders as valuations, triviality on algebraic elements), intermediate-field extension, order part of exists_puiseux_order; result.md written | next: none (lane complete)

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

Done (commit dbba759): `QS/Lib/MomentFieldValuationGeneral.lean`
(`exists_valuationSubring_mvPolynomial`, `exists_isOrder_extend_general`); the pole file now
proves `exists_isOrder_pole` through the general extension and adds `exists_isOrder_zero`,
`IsOrder.ge_sum`, `ge_aeval`, `ord_aeval`. check.sh PASS (exit 0): 10's proof now needs
exists_power_rule, exists_puiseux_order, false_of_place_mw only. Draft result in result.md.

Pitfall (module system): `Localization.AtPrime I` for `I` an ideal of `MvPolynomial B ↥O` with
`O : ValuationSubring` fails to unify the `CommSemiring` instances (`AddMonoidAlgebra.mul'` not
exposed). Fix: state the localization step for an abstract local ring `O`
(`exists_valuationSubring_mvPolynomial`) and avoid type ascriptions on `IsLocalization.lift`.

Done (commits 3de9d68, 1f18a66): `MomentFieldValuationBridge.lean`, `MomentFieldValuationCoords.lean`,
`exists_isOrder_extend_of_intermediateField`. Final check.sh PASS (exit 0) on 1f18a66. See result.md.

Plan (done) for the general extension (K/M arbitrary): transcendence basis B of K/M, R = O_M[B]
localized at the prime I = ker(O_M[B] → κ[B]); Chevalley for R; a polynomial with a unit
coefficient is a unit of R, so v(F[B]) = v(M) (Gauss content without Gauss's lemma); then
the algebraic step as before.
