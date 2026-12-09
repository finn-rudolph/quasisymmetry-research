STATUS 18:05 | now: result.md | since last: clause R (i)-(iii) (PlaceRegular), clause F on the valuation ring (PlaceTaylor), two more witness statements (a transversal place, a D-regular place); curve statements reread against M158, M155, M152, X73; INBOX 17:58 read (paragraph on germs goes into result.md); check.sh PASS at 2 GB | next: result.md, final check

# M174 notes

Plan of statements (names may still change):
- `QS/Defs/Places.lean`: function field of a prime, places (normalized, trivial on ℂ, divisorial), shift, exact
  shift, transversal, D-regular, lying over with ramification index, the induced derivation, k = 1/t, x, ℓ, σ, z.
- Place lemma (careful, `lean/statements/PlaceLemma.md`): `PlaceShift` (Lemma 0), `PlaceRamified` (E),
  `PlaceStatic` (S), `PlaceCurve` (C). Not stated: G, R, F (surfaces), T (ii)-(iii), P (need Puiseux series).
- Light: `CurvePoleCells` (58f63063, M158's fan), `CurveNoPoleI/II/III` (c398917b alt. 1-3), `ConstCurvAlgebraic`,
  `ConstCurvNoPole` (90f798f4), `TCurveOfLeaves`, `TConstCurvOfLeaves`.
