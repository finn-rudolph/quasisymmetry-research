STATUS 17:43 | now: checking the statements against the sources, then more clauses of the place lemma and result.md | since last: Places.lean, PlaceShift, PlaceRamified, PlaceStatic, PlaceCurve, PlaceLemma_witness, CurvePoleCells, CurveNoPoleI-III, ConstCurvAlgebraic, ConstCurvNoPole, TCurveOfLeaves, TConstCurvOfLeaves written (all proofs sorry); register rows; lean/check.sh PASS at 2 GB | next: sanity lemmas on the definitions, Lemma 0 (a)(b) and clause T (i) if they fit, result.md

# M174 notes

Plan of statements (names may still change):
- `QS/Defs/Places.lean`: function field of a prime, places (normalized, trivial on ℂ, divisorial), shift, exact
  shift, transversal, D-regular, lying over with ramification index, the induced derivation, k = 1/t, x, ℓ, σ, z.
- Place lemma (careful, `lean/statements/PlaceLemma.md`): `PlaceShift` (Lemma 0), `PlaceRamified` (E),
  `PlaceStatic` (S), `PlaceCurve` (C). Not stated: G, R, F (surfaces), T (ii)-(iii), P (need Puiseux series).
- Light: `CurvePoleCells` (58f63063, M158's fan), `CurveNoPoleI/II/III` (c398917b alt. 1-3), `ConstCurvAlgebraic`,
  `ConstCurvNoPole` (90f798f4), `TCurveOfLeaves`, `TConstCurvOfLeaves`.
