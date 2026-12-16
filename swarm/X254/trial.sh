#!/usr/bin/env bash
# From lean-pressure/ in a private cached copy. No changes to production.
set -euo pipefail
export LEAN_NUM_THREADS=2
measure() {
  /usr/bin/time -f 'wall %e s, user %U s, system %S s, largest process RSS %M KiB' "$@"
}
for key in "$@"; do
  case $key in
    zero) mod=Zero ;;
    bound) mod=Deep ;;
    four|full|half) mod=Fifth ;;
    *) exit 2 ;;
  esac
  echo "BEGIN $key"
  python3 ../swarm/X254/gen/direct.py "$key"
  measure lake build QS.Proofs.QuarticRigidity"$mod" QS.Lib.QuarticRigidityJacobian
  measure lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false -s524288 -j2 \
    -o "scratch/X254_$key.olean" "scratch/X254_$key.lean" | tee "scratch/$key.log"
  # Lean prints a private module prefix for non-exported trial theorems.
  grep -F "QS.Quartic.Trial.check_$key' depends on axioms:" "scratch/$key.log"
  if grep -Fq 'sorryAx' "scratch/$key.log"; then exit 1; fi
  echo "PASS $key"
done
