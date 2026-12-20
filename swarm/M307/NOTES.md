STATUS 12:43 | now: choose next open part (star item / rule 6 / rule 3) | since last: C.5 proved (FlatFrontierEstimatesRotating.lean: zero mean on the Z-orbit, exit-time Gronwall, Lipschitz Dv, C.2 + inverse chart) | next: star item or rule 6; wrap-up by 14:45
Plan: main file `lean-pressure/QS/Proofs/FlatFrontierEstimates.lean` assembles the 8 conjuncts from lemmas in
`QS/Proofs/FlatFrontierEstimatesRules.lean` (generic closure rules, need only 0 ≤ F and F ≤ 1 on short slabs).

Log
- C.1 Chart.lean, C.2 Interpolate.lean (bootstrap interpolation), C.3 σ/h Physical.lean, C.3 Ψ-ψ Mean.lean.
- C.5 Rotating.lean: B4.5 route; the second-order Taylor step uses a Lipschitz constant of Dv on the
  compact thickening instead of sup |D²v| (nested operator norms hit non-exposed instances).
- Open (named sorry in FlatFrontierEstimates.lean): star_bound, smoothSubstitution_of, modes_of,
  displacedEvaluation_of. Inherited: QS.TranslationDefect.proof.
