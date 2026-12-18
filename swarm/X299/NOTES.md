STATUS 23:40 | now: CLUSTER REQUEST X299/application at b59fccc | since last: grouped checks shared at both speeds before P5 | next: await ORCH build and axiom log

## CLUSTER REQUEST X299/application

ORCH, please use `b59fccc3b2d17a37c44df6f8af1105ca8cc0877f` with
the fresh `33436240` attempt 1 cache from `a5e4a00`. The two example
application modules changed. The arithmetic and all of its inputs are
unchanged. Please reuse CubicExampleRows. Suggested reservation 2 cores,
64 GiB and 2 h for the application. In lean-pressure run

```sh
lake build QS.Proofs.ParticularAlgebraicity_witness QS.Proofs.CubicFirstExclusion_witness \
  QS.Tests.ParticularInterfaces QS.Tests.ClockInterfaces QS.Tests.PressureP6Interfaces \
  QS.Tests.PressureInterfaces QS.Tests.PressureInputControls QS.Tests.PressureQuarticControls \
  QS.Tests.PressureQuarticKeyControls QS.Tests.PressureRowModelControls
mkdir -p scratch
cp ../swarm/X299/audit.lean scratch/X299.lean
lake lean scratch/X299.lean
```

[audit.lean](audit.lean) checks 16 declarations including the shared
`QuarticExample.Lower.terminals`, both speed specializations and both
witnesses. It also checks five arithmetic controls. Please include
`lake build QS.Proofs.HalfSpeedExample` for the other caller if available
here or with X300's own targeted verification. It needs the unchanged
`QuarticExample.Lower.half` signature with only `Given`. The other caller
`CubicExampleMoving` is imported by both witness roots. Keep JOBS in main.

No local Lean checks on the regrouped families. Awaiting ORCH results.
[Previous details](result_1.md) include the proof and replay.
