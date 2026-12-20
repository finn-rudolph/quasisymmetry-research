STATUS 14:56 | now: done: QS.CauchyKovalevskaya proved except the named lemma CK.quasilinearLocal; result.md written | since last: merged origin/swarm 742def1 (M315 normalCoordinates), rebuilt CK + Curve + Witness, fit and axioms re-checked | next: none (lane complete)
# M312 notes

Task (13:58 scope change): prove `QS.CauchyKovalevskaya` (`lean-pressure/QS/Lib/CauchyKovalevskaya.lean`), statement
unchanged. Helpers in `QS/Lib`.

## Layout
- `QS/Lib/CauchyKovalevskayaDefs.lean`: the `CK` definitions, moved verbatim out of `CauchyKovalevskaya.lean` so that
  proof modules can import them (otherwise the import would be circular). `CauchyKovalevskaya.lean` imports it
  publicly, so every downstream import is unchanged.
- `QS/Lib/CauchyKovalevskayaLocal.lean`: `CK.quasilinearLocal` (the only named `sorry`: quasilinear first-order CK,
  finite-dimensional values, about one point) and `CK.localExistence`, proved from it via the six-unknown system
  (u,uₛ,uₜ,uₛₛ,uₜₛ,uₜₜ) and four defects with zero time derivative.
- `QS/Lib/CauchyKovalevskayaUnique.lean`: `CK.germUniqueness`, proved (analytic order along vertical lines), plus
  public calculus helpers (`analyticAt_d₁/₂`, `d₁/d₂_eventuallyEq`, `hasDerivAt_row/col`, `analyticAt_row`, `d₂_d₁`).
- `QS/Lib/CauchyKovalevskayaGlue.lean`: `CK.periodicCauchyKovalevskaya`, proved: uniform box size by compactness of
  [0,L] and translation by integer periods, gluing by germ uniqueness + identity theorem on the convex overlaps,
  uniqueness on common strips by the identity theorem, periodicity by uniqueness for the translate.

## Build
`SW_MEM_GB=4 swarm/sw lean-pressure M312 lake build QS.Lib.CauchyKovalevskaya QS.Lib.CauchyKovalevskayaCurve QS.Lib.CauchyKovalevskayaWitness`

## Checks (all with the cached Mathlib, 4 GB cap)
- `lake build QS.Lib.CauchyKovalevskaya QS.Lib.CauchyKovalevskayaCurve QS.Lib.CauchyKovalevskayaWitness`: ok
- `lake lean scratch/M312-fit.lean` (copy of `swarm/X320/fit.lean`): ok
- `lake lean scratch/M312-axioms.lean` (copy of `swarm/M312/axioms.lean`): sorryAx only via `CK.quasilinearLocal`
- forbidden-construct scan (`check.py` `forbidden`) on the five CK files: no hits
