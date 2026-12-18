STATUS 23:43 | now: PAUSED at ORCH request for job 33527830 | since last: committed b59fccc and checked exact replay | next: ORCH build and axiom log via INBOX

[Provisional report and index text](result.md). ORCH submitted and
monitors X299/application at `b59fccc3b2d17a37c44df6f8af1105ca8cc0877f`
with the `33436240` attempt 1 arithmetic cache from `a5e4a00`. The two
example application modules changed. All arithmetic inputs are unchanged.
Both Python checks passed and no lane command is running. Please keep
the JOBS register in main.

## Targeted checks on the cluster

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
witnesses. It also checks five arithmetic controls. ORCH added both
X300 witnesses for 21 and 22 with their axiom queries. Their dependency
`HalfSpeedExample` uses the same `QuarticExample.Lower.half` signature with
only `Given` as `CubicExampleMoving` does. Verify the logs and update the
report on resumption. No local builds of the quartic or cubic families.
