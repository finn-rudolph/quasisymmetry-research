STATUS 00:35 | now: DONE, both witnesses proved at b59fccc | since last: verified job 33527830 and all 18 axiom queries | next: ORCH integration using attempt 0

[Final report and calculation index text](result.md). Job 33527830
attempt 0 passed at `b59fccc3b2d17a37c44df6f8af1105ca8cc0877f`.
Both witness roots and the two downstream roots have only the permitted
axioms. There are no remaining obligations or lane commands running.
Preserve this attempt for final verification. Keep the main JOBS register.

## Targeted checks on the cluster

ORCH used the X254 base cache 33459110 and transferred the four
matching cubic modules from 33436240 attempt 1. The target driver at
`abe1160` ran the following checks from `lean-pressure/`. The
[log](../../rounds/R24/cluster_out/X299_application/application_33527830.txt)
is committed on `swarm` at `8f4c2a9`.

```sh
export LEAN_NUM_THREADS=2
lake build --no-build QS.Proofs.CubicExampleRows
lake build QS.Proofs.CubicExampleLower
lake build QS.Proofs.CubicExample QS.Proofs.CubicExampleRoot \
  QS.Proofs.ParticularAlgebraicity_witness QS.Proofs.CubicFirstExclusion_witness
lake build QS.Tests.ParticularInterfaces QS.Tests.ClockInterfaces QS.Tests.PressureP6Interfaces \
  QS.Tests.PressureInterfaces QS.Tests.PressureInputControls QS.Tests.PressureQuarticControls \
  QS.Tests.PressureQuarticKeyControls QS.Tests.PressureRowModelControls
mkdir -p scratch
cp ../swarm/X299/audit.lean scratch/X299.lean
lake lean scratch/X299.lean
lake build QS.Proofs.ParticularPlaces_witness QS.Proofs.ParticularConics_witness
cat > scratch/TargetAxioms.lean <<'LEAN'
module
import QS.Proofs.ParticularPlaces_witness
import QS.Proofs.ParticularConics_witness
#print axioms QS.ParticularPlaces_witness.proof
#print axioms QS.ParticularConics_witness.proof
LEAN
lake lean scratch/TargetAxioms.lean
```

[audit.lean](audit.lean) covers 16 declarations and five arithmetic
controls. The last two queries cover X300’s use of the shared
`QuarticExample.Lower.half` through `HalfSpeedExample`.
