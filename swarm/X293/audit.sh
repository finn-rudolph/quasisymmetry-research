#!/usr/bin/env bash
# From the checkout root after the two targeted builds.
set -euo pipefail
mkdir -p lean-pressure/scratch
cat > lean-pressure/scratch/X293axioms.lean <<'LEAN'
module

import QS.Proofs.AlgFastBranchPoleTests
import QS.Proofs.TransverseLargeTiltEnd
import QS.Proofs.AlgLargeTiltExclusion
import QS.Proofs.AlgLargeTiltEndpoint
import QS.Proofs.AlgLargeTiltCubic
import QS.Proofs.AlgLargeTiltParticular
import QS.Proofs.TransverseLargeTilt
import QS.Lib.AlgLargeTiltEuler

#print axioms QS.ParticularAlg.Fast.Branch.Fixed.euler_arc
#print axioms QS.LargeTilt.endpoint_excluded
#print axioms QS.LargeTilt.zero_excluded
#print axioms QS.LargeTilt.exclude
#print axioms QS.ParticularAlg.Fast.Branch.LargeTilt.conditional
#print axioms QS.RankTransverse.V.PureX.conditional
#print axioms QS.ParticularAlg.Fast.Branch.LargeTilt.exclude
#print axioms QS.RankTransverse.V.Path.pure_x
LEAN
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X293 lake lean scratch/X293axioms.lean
