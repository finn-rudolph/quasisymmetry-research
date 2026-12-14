STATUS 14:43 | now: deciding between a Lean row evaluator (row32_identity, reduced_rows) and refining moving_arc_algebra | since last: generated reduced rows (Data), R32 identity = (w/6) D^2 R20 exactly, Lean rows = X157/disk.py rows (xcheck_disk) | next: commit+sync, then the chosen step; result.md by 18:30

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

## Since 4ff7232 (status line 15:05 above was a typo for 14:17)
- dbd4b02: `RankMixedRows` split into `row32_identity`, `reduced_rows` (exact, named sorry) and
  `moving_arc_algebra` (X157, named sorry); `RankMixedMoving.noMovingArc_of` proved (glue: R20=R30=0 give
  Df2, Df3; R31, R42, R43 in the generated state form; Q = R21 by 12; a' = phi by the R32 identity).
- `lean-pressure/gen/rank_mixed_rows.py` (transcription of RankOneRows/RankOneSources on free jets) and the
  generated `QS/Data/RankMixedRowData.lean` (fd2, r31, r42, r43 in w, 1/w, m, f, x-jets, y-jets).
- Exact facts on free jets (generator `--check`, output `rank_mixed_rows_check.txt`):
  * R21 = Q = 4DE + 2ewm (12's recentered identity, specialised).
  * ident(R32) := R32 + 4(Da - phi) + 2I DQ + (2y DQ - (2xy - Dy) Q)/3 = (w/6) D^2 R20 exactly
    (multipliers of R20, D R20 vanish). So the R32 identity needs R20 = 0 on an open set; it is false
    pointwise without it (R32 contains f2_1..f2_3).
  * pivots: Df2 in R20 is 2k^2, Df3 in R30 is 3k^2, f2 in R31 is -6k^2 e; after the prescriptions R31, R42,
    R43 are affine in f2; f3 cancels, f4 never occurs (only R40 has f4_1).
- `xcheck_disk.py` (output `xcheck_disk.txt`): Df2 and R31, R32, R42, R43 after the prescriptions agree exactly
  with X157/disk.py (the recurrence of X157/lflow, lproject, lsurface, lcurve) at random rational jets. So
  `MovingArcAlgebra` has exactly the inputs of X157/lproject (2).
