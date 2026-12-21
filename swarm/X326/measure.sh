#!/usr/bin/env bash
# Run from the repository root in X326, once for each revision with warm caches.
# Only age the traces for the join proofs and the two flat-frontier clients.
# No other package, Mathlib trace, or compiled module is removed.
set -euo pipefail
export SW_MEM_GB=4 LEAN_NUM_THREADS=1 SW_TIMEOUT=2400
scratch=$(mktemp -d lean-pressure/scratch/X326-measure-XXXXXXXX)
printf '%s\n' "$scratch"
proofs=lean-pressure/QS/Proofs
traces=lean-pressure/.lake/build/lib/lean/QS/Proofs
targets=(QS.Proofs.{ZeroPairingJoin,IsodynamicZeroPairingJoin,IsodynamicNonzeroPairingJoin,FlatFrontierMean,FlatFrontierEstimatesInterpolate,IsodynamicJoinGeometry,IsodynamicJoinShearTransfer})
build=(swarm/sw lean-pressure X326 lake build "${targets[@]}")
"${build[@]}" > "$scratch/warm.log" 2>&1 || { tail -30 "$scratch/warm.log"; exit 1; }
for src in "$proofs"/{ZeroJoin*,ZeroPairingJoin,Isodynamic{Zero,Nonzero}PairingJoin,IsodynamicZeroJoin*,IsodynamicJoin{Geometry,GeometryLeaf,GeometryLocal,Inputs,Tests,Glue,Mean,Order,FixedModes,ShearTransfer},IsodynamicFixedModesCore,IsoTest*,IsoFixed*,JoinInputs*,JoinInterpolation,FlatFrontier{Mean,EstimatesInterpolate}}.lean; do
  name=${src##*/}
  trace=$traces/${name%.lean}.trace
  if test -f "$src" && test -f "$trace"; then
    mv "$trace" "$scratch/"
  fi
done
/usr/bin/time -v "${build[@]}" > "$scratch/build.log" 2>&1 || { tail -30 "$scratch/build.log"; exit 1; }
# GNU time reports the largest process RSS, not the sum over concurrent jobs.
grep -E 'Built QS[.]Proofs|Build completed|Command being timed|User time|System time|Elapsed \(wall|Maximum resident|Exit status' "$scratch/build.log" > "$scratch/times.txt"
tail -7 "$scratch/times.txt"
