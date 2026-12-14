#!/usr/bin/env bash
# M197: clean, no-change and incremental module cost of the AngularEight modules (warm Mathlib).
# Run from the checkout root on a committed tree:  bash swarm/M197/bench/modules.sh <ID>
# Serial (LEAN_NUM_THREADS=1) so that Lake's per-module times are not shared between modules. Adapted from
# swarm/M191/bench/modules.sh.
set -euo pipefail
id=${1:?usage: modules.sh <ID>}
mods=(QS.Lib.AngularEightLink QS.Tests.AngularEightNegative QS.Lib.AngularEightTruncated
  QS.Tests.AngularEightTruncatedNegative)
b=lean-pressure/.lake/build
run() {  # label, then the lake build
  local label=$1; shift
  echo "== $label"
  /usr/bin/time -f "   total: wall %e s, user %U s, sys %S s, max RSS %M KB" \
    env LEAN_NUM_THREADS=1 swarm/sw lean-pressure "$id" lake build "$@" 2>&1 \
    | grep -E 'Built|Replayed|total:|error' | sed 's/^/   /'
}
# clean: remove only these modules' outputs (Mathlib and the other QS modules stay built)
clean() {
  rm -f $b/lib/lean/QS/Lib/AngularEight* $b/lib/lean/QS/Tests/AngularEight* $b/lib/lean/QS/Data/AngularEight* \
    $b/ir/QS/Lib/AngularEight* $b/ir/QS/Tests/AngularEight* $b/ir/QS/Data/AngularEight*
}
# 0. each route alone from clean (with its share of the common modules)
clean
run "clean build of the truncated route alone (QS.Lib.AngularEightTruncated and its dependencies)" \
  QS.Lib.AngularEightTruncated
clean
run "clean build of the direct route alone (QS.Lib.AngularEightDirect and its dependencies)" \
  QS.Lib.AngularEightDirect
# 1. clean, all sixteen modules
clean
run "clean build of the sixteen AngularEight modules" "${mods[@]}"
# 2. no change
run "no-change rebuild" "${mods[@]}"
# 3. a comment in a leaf proof module (restored from git afterwards)
f=lean-pressure/QS/Lib/AngularEightFactored.lean
git diff --quiet -- "$f" || { echo "$f has uncommitted changes: not touching it"; exit 1; }
trap 'git checkout -- "$f"' EXIT
echo "-- M197 incremental test" >> "$f"
run "comment appended to QS/Lib/AngularEightFactored.lean (leaf proof)" "${mods[@]}"
git checkout -- "$f"; trap - EXIT
run "back to the committed file" "${mods[@]}"
# 4. a comment in the data shard of the minor table (restored from git afterwards)
f=lean-pressure/QS/Data/AngularEightMinors.lean
git diff --quiet -- "$f" || { echo "$f has uncommitted changes: not touching it"; exit 1; }
trap 'git checkout -- "$f"' EXIT
echo "-- M197 incremental test" >> "$f"
run "comment appended to QS/Data/AngularEightMinors.lean (data shard)" "${mods[@]}"
git checkout -- "$f"; trap - EXIT
run "back to the committed file" "${mods[@]}"
# 5. a shared definition: a comment in the evaluator library (restored from git afterwards)
f=lean-pressure/QS/Lib/AngularEightPoly.lean
git diff --quiet -- "$f" || { echo "$f has uncommitted changes: not touching it"; exit 1; }
trap 'git checkout -- "$f"' EXIT
echo "-- M197 incremental test" >> "$f"
run "comment appended to QS/Lib/AngularEightPoly.lean (shared library)" "${mods[@]}"
git checkout -- "$f"; trap - EXIT
run "back to the committed file" "${mods[@]}"
