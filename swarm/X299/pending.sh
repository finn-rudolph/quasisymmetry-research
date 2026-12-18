#!/usr/bin/env bash
# Assemble a scratch check with just the six-row equation as a hypothesis.
# From the repository root, run bash swarm/X299/pending.sh, then
# LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X299 lake lean scratch/X299pending.lean
set -euo pipefail
mkdir -p lean-pressure/scratch
proofs=lean-pressure/QS/Proofs
{
  echo module
  echo 'public import QS.Proofs.CubicExampleSubstitution'
  echo 'import QS.Proofs.CubicExampleRoot'
  sed -n '/^public import /p; /^import /p' "$proofs"/{ParticularAlgebraicity,CubicFirstExclusion}_witness.lean |
    grep -v 'CubicExampleRows$' | sort -u
  echo 'namespace QS.CubicExample'
  sed -n '/^theorem inverse /p' "$proofs/CubicExampleRows.lean"
  echo 'end QS.CubicExample'
  for file in "$proofs"/{ParticularAlgebraicity,CubicFirstExclusion}_witness.lean; do
    sed -n '/^namespace QS/,$p' "$file" |
      sed 's/_witness.proof :/_witness.pending (rows : allRows = true) :/'
  done
  sed -n '/^open QS$/,$p' swarm/X299/audit.lean |
    sed '/^#print axioms CubicExample.rows$/d; s/_witness.proof$/_witness.pending/'
} > lean-pressure/scratch/X299pending.lean
