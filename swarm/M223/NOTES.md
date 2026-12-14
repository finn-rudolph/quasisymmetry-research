STATUS 13:57 | now: done | since last: witness proved, both pressure examples added, check.sh PASS at 21ca66b | next: none

Task: prove `QS.MagneticTimeAnalytic_witness` (shear flows) in
`lean-pressure/QS/Proofs/MagneticTimeAnalytic_witness.lean`. Done, no sorry; see `result.md`.

Route: the coordinate calculus `QS.FillingExample.*` from `QS/Proofs/FillingExampleCalculus.lean` (imported, not
changed). Extras: `QS.MagneticShear.linear_example` and `helical_example`.

Pitfall: a cold `check.sh` under 4 GB kills `QS.Lib.PressureQuarticStagePvL/PuL` when they build in parallel. Build
them one at a time with `swarm/sw lean-pressure M223 lake build <module>` first.
