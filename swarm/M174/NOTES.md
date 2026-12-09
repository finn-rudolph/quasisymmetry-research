STATUS 18:15 | now: final check and hand-back | since last: PlaceInduced added (D extends uniquely); result.md written (21 statements, readings, witnesses not proved, the paragraph on germs for M176); INBOX 17:58 answered in result.md §9; check.sh PASS at 2 GB | next: done

# M174 notes

State: finished. Everything is in `swarm/M174/result.md`.

- `lean/QS/Defs/Places.lean`: function field of a prime, the induced derivation (`IsInduced`), places
  (`IsPlace`: trivial on ℂ, normalized, divisorial), shift, exact shift, transversal (M146's (T)), D-regular, lying
  over with ramification index, valuation ring, residue field, residue map, the graded derivation (`IsGraded`),
  k = 1/t, x, ℓ, σ, z, the jets r_j, s_j and the twisted jets.
- Place lemma (careful; English text `lean/statements/PlaceLemma.md`): `PlaceInduced`, `PlaceShift`,
  `PlaceGraded` (Lemma 0), `PlaceRamified` (E), `PlaceStatic` (S), `PlaceLeading` (G), `PlaceCurve` (C),
  `PlaceRegular` (R i-iii), `PlaceTaylor` (F on the valuation ring), `PlaceTwisted` (T i); witnesses
  `PlaceLemma_witness`, `_transversal`, `_regular` (stated, not proved). Not stated: P, T (ii)-(iii), F on the
  completion, R (iv), Lemma C1.
- Light: `CurvePoleCells` (58f63063, M158's fan), `CurveNoPoleI/II/III` (c398917b alt. 1-3),
  `ConstCurvAlgebraic`, `ConstCurvNoPole` (90f798f4), `TCurveOfLeaves`, `TConstCurvOfLeaves`.
- All proofs in `QS/Proofs/` are `sorry`; lemmas on the definitions are proved in `QS/Proofs/Places.lean`.
- To build in this worktree: `SW_MEM_GB=2 swarm/sw lean M174 lake build QS.Proofs.<Name>` (seconds; the build
  directory was copied from the main checkout); the check: `SW_MEM_GB=2 swarm/sw lean M174 lean/check.sh` (1 min).
- A witness proof would start from `QS/Proofs/TStarChartDomain.lean` (embedding of the chart ring into rational
  functions) and needs the derivation of the fraction field (a route: the ring homomorphism to dual numbers
  r ↦ r + (D r) ε, lifted to the localization), a valuation (through Laurent series, `HahnSeries.addVal`), and
  the two transcendence degrees of `IsPlace`.
