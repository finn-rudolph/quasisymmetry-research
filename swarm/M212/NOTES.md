STATUS 08:10 | now: §2 identities (4),(5) in an abstract differential field | since last: rewired mixed_arc_S_const to the formal lemma, retired M204's two lemmas, moved the generic system to MomentFieldSystem | next: §2 valuation argument, chain

# M212 notes · formal mixed arcs (companion 10)

## Done
- `QS/Proofs/MomentFieldSystem.lean`: M207's generic `fS, fG, fT, IsMixedArcSystem, map, exists_h`,
  moved unchanged out of `TaylorFieldMixedArc` (so field modules avoid an import cycle).
- `PeriodicMomentMixedArc.mixed_arc_S_const := mixed_arc_S_const_of_formal …` (exact type kept);
  `mixed_arc_dependent`, `mixed_arc_S_const_of_dependent` deleted (no other uses; grep).

## Plan
1. Abstract differential field `K` (`Algebra ℝ K`, rules for `D`, `I² = -1`) instead of
   `ℂ⸨X⸩` instances (no `IsScalarTower ℝ ℂ ℂ⸨X⸩` found).
2. §2: (4) `D_* h' = L`, (5) cleared polynomial; weights `2n, 5`; valuation argument at `m = ∞`
   from an open general Puiseux/valuation lemma.
3. §3, §4: precise open lemmas; assemble `formal_mixed_arc_S_const`.
