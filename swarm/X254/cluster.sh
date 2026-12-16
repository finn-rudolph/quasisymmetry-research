#!/usr/bin/env bash
# Execute from lean-pressure/ in the ORCH private cached checkout.
set -euo pipefail
export LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-4}
mkdir -p scratch
(cd .. && python3 swarm/X254/audit.py)
measure() {
  /usr/bin/time -f 'wall %e s, user %U s, system %S s, largest process RSS %M KiB' "$@"
}
measure lake build QS.Proofs.QuarticRigidity QS.Tests.IndependentClockInterfaces \
  QS.Tests.PressureP6Interfaces QS.Tests.ParticularInterfaces QS.Tests.ClockInterfaces
measure lake lean scratch/X254.lean | tee scratch/X254.log
grep -E "^OPEN QS" scratch/X254.log > scratch/X254.open
diff -u <(grep '^OPEN QS' ../swarm/X254/baseline.txt) scratch/X254.open
for root in QS.Quartic.Ellipse.Half.{pu23_check,pv32_check,transferRemainder,pu23_rep,pv32_rep,transferC52} \
            QS.QuarticRigidity_of QS.PressureRows.proof; do
  grep -F "'$root' depends on axioms:" scratch/X254.log | grep -v 'sorryAx'
done
grep -F "'QS.QuarticRigidity.proof' depends on axioms:" scratch/X254.log
echo 'X254 targeted build and comparison passed'
