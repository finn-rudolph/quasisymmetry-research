STATUS 14:25 | now: Lean skeleton for 14 (glue, constant-w, named open lemmas) | since last: read brief, X157 lproject/lsurface/lcurve, X177 §14 | next: prove constant-w step, cross-check R32 identity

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
