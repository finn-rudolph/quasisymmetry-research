STATUS 15:05 | now: cross-check of the R32 identity against the Lean row definitions | since last: 14 reduced (proved glue + constant-w step) to two named open lemmas row32_identity, no_moving_arc, plus 12 | next: Python transcription of RankOneRows, then decide on proving R32 in Lean

# M232 notes

## Plan
- Glue (prove): deriv k = 0 on J by the moving-arc exclusion on a small interval; then k constant; then
  constant-w argument gives y = τ - I constant.
- Constant w (prove): from y y' = -ewm/4, m' = 1 + 2y/w, (w/4) y'' = φ(m,y), the first integral
  F = m² + 4y²/(ew) + 16y³/(3ew²) is constant; eliminating m gives a degree-12 polynomial in y with leading
  coefficient (1024 v/(e w²))² ≠ 0 that vanishes on y(J). So y(J) is finite, hence y is constant.
  Only v > 0 is used (equality v = e²/8 allowed).
- R21 = 4 DE + 2ewm from 12 (`RankOneDisk.proof.2`, `FreeIdentitiesOn.recentered`).
- R32 identity (X177 §14, X157 lpole.py): named open lemma unless the row evaluation can be done.
- Moving arc (X157 lproject + lsurface + lcurve): named open lemma.

## Done (commit 4ff7232)
- `QS/Proofs/RankMixedConstant.lean`: `const_of_ode` (constant-w step), polynomial eliminant `elim`, proved.
- `QS/Proofs/RankMixedJets.lean`: jets w,x,y,m,G,E,S,a,φ,Q; props `Row32Identity`, `NoMovingArc`.
- `QS/Proofs/RankMixedRows.lean`: `row21_eq` proved from 12; `row32_identity`, `no_moving_arc` named sorry.
- `QS/Proofs/RankMixedMain.lean`: `rigidity_of : RankOneDisk → Row32Identity → NoMovingArc → 14`, proved.
- `QS/Proofs/BinormalMixedRigidity.lean`: the public proof.
