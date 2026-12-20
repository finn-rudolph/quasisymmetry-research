STATUS 14:35 | now: QS.CauchyKovalevskaya proved from two named local lemmas (localExistence, germUniqueness); next attacking germUniqueness | since last: scope change to X320's CK statement; gluing/periodicity/uniqueness assembly compiles | next: prove germUniqueness, write proof.md for localExistence
# M312 notes

Task (13:58 scope change): prove `QS.CauchyKovalevskaya` (`lean-pressure/QS/Lib/CauchyKovalevskaya.lean`), statement
unchanged. Helpers in `QS/Lib`.

## Layout
- `QS/Lib/CauchyKovalevskayaDefs.lean`: the `CK` definitions, moved verbatim out of `CauchyKovalevskaya.lean` so that
  proof modules can import them (otherwise the import would be circular). `CauchyKovalevskaya.lean` imports it
  publicly, so every downstream import is unchanged.
- `QS/Lib/CauchyKovalevskayaLocal.lean`: the two named `sorry` lemmas
  - `CK.localExistence`: local CK on a box about (0,s₀), assuming analyticity only at s₀ and at the initial jet;
  - `CK.germUniqueness`: two `SolutionAt` germs agree near (0,s).
- `QS/Lib/CauchyKovalevskayaGlue.lean`: `CK.periodicCauchyKovalevskaya`, proved: uniform box size by compactness of
  [0,L] and translation by integer periods, gluing by germ uniqueness + identity theorem on the convex overlaps,
  uniqueness on common strips by the identity theorem, periodicity by uniqueness for the translate.

## Build
`SW_MEM_GB=4 swarm/sw lean-pressure M312 lake build QS.Lib.CauchyKovalevskaya QS.Lib.CauchyKovalevskayaCurve QS.Lib.CauchyKovalevskayaWitness`
