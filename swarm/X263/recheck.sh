#!/usr/bin/env bash
# Run from the checkout root in the X263 worktree with cached dependencies.
# For the final step, first install the matching cluster artifact for the quartic.
set -euo pipefail
export SW_MEM_GB=5 LEAN_NUM_THREADS=1 SW_TIMEOUT=3500
s=lean-pressure/scratch
mkdir -p "$s"

case "${1:-}" in
  generate)
    swarm/sw run X263 lean-pressure/gen/rank_mixed_rows.py --check
    swarm/sw run X263 -c "import sys; sys.path.insert(0,'lean-pressure/gen'); import rank_mixed_rows as r; r.emit(r.reduced(), 'lean-pressure/scratch/X263row.lean')"
    cmp lean-pressure/QS/Data/RankMixedRowData.lean "$s/X263row.lean"
    for g in disk orders projection face; do
      swarm/sw run X263 "lean-pressure/gen/rank_mixed_$g.py" --check
    done
    swarm/sw run X263 swarm/X263/compare.py
    ;;
  roots)
    swarm/sw lean-pressure X263 lake build --no-build QS.Data.RankMixedQuartic
    swarm/sw lean-pressure X263 lake build \
      QS.Proofs.BinormalMixedRigidity QS.Proofs.BinormalMixedRigidity_witness \
      QS.Proofs.BinormalSliceRigidity QS.Proofs.BinormalSliceRigidity_witness \
      QS.Proofs.TransverseInvSource QS.Tests.RankOneInterfaces \
      QS.Tests.RankSliceInterfaces
    cp swarm/X263/axioms.lean.txt "$s/X263.lean"
    swarm/sw lean-pressure X263 lake lean scratch/X263.lean
    ;;
  downstream)
    # This application in 16 also imports the entire proof of 13.
    swarm/sw lean-pressure X263 lake build --no-build QS.Data.RankMixedQuartic
    swarm/sw lean-pressure X263 lake build QS.Tests.OneCircleWitness
    ;;
  *)
    echo 'Usage: bash swarm/X263/recheck.sh generate|roots|downstream' >&2
    exit 2
    ;;
esac
