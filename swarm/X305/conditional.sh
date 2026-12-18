#!/usr/bin/env bash
# Run in the X305 worktree from the repo root, before the cluster check returns.
set -euo pipefail
dst=lean-pressure/scratch/conditional.lean
mkdir -p lean-pressure/scratch
{
  printf 'module\n\npublic import QS.Lib.LargeTiltSeriesClassify\n'
  sed '1,3d; /^-- Verify all seven/,$d' lean-pressure/QS/Data/LargeTiltSeries.lean
  cat <<'LEAN'

theorem conditional (hf : testThrough (trial 22) 22 = true)
    (hp : checkRows rows (trial 22) = true) : Classification :=
  classification_of ⟨hf,hp⟩ tests

end
end QS.LargeTilt.Series.Data
#print axioms QS.LargeTilt.Series.classification_of
#print axioms QS.LargeTilt.Series.Data.tests
#print axioms QS.LargeTilt.Series.Data.conditional
#print axioms QS.LargeTilt.Series.toH1
#print axioms QS.LargeTilt.Series.toH2
#print axioms QS.LargeTilt.Series.Verified.vanish
LEAN
} > "$dst"
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X305 lake lean scratch/conditional.lean
