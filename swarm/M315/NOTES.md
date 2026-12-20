STATUS 14:31 | now: done, result.md written | since last: QS.CK.normalCoordinates proved, axioms propext/Classical.choice/Quot.sound, last verified commit a1fde66 | next: none (Lean runs refused since 14:29)

## Task (orchestrator, 13:58)
Prove `QS.CK.normalCoordinates` (`lean-pressure/QS/Lib/CauchyKovalevskayaCurve.lean`) unchanged. M312 proves
`QS.CauchyKovalevskaya`. The 13:30 INBOX scope (M314's existence lemma) is superseded.

## State for a fresh agent
- Proved, no named `sorry`: see `result.md`. The proof does not use `QS.CauchyKovalevskaya` (only its definitions).
- Files: `lean-pressure/QS/Lib/CauchyKovalevskayaTube.lean` (general helpers, namespace `QS.CK.Tube`) and the
  proof block in `lean-pressure/QS/Lib/CauchyKovalevskayaCurve.lean` (private lemmas before the theorem).
- Not run: a build together with M312's branch (a trial merge was made and aborted; the build was refused).
  Name check by inspection: M312's public `QS.CK.analyticAt_d₁/₂`, `d₁_eventuallyEq`, ... do not clash with
  `QS.CK.Tube.*`; both lanes' `jet_congr` are private.
