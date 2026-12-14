#!/usr/bin/env bash
# M191: clean, no-change and incremental module cost of the AngularDet modules (warm Mathlib).
# Run from the checkout root on a committed tree:  bash swarm/M191/bench/modules.sh <ID>
# Serial (LEAN_NUM_THREADS=1) so that Lake's per-module times are not shared between modules.
set -euo pipefail
id=${1:?usage: modules.sh <ID>}
mods=(QS.Lib.AngularDetDefs QS.Lib.AngularDetKrylov QS.Tests.AngularDetDirect QS.Tests.AngularDetFactored
  QS.Tests.AngularDetNegative)
b=lean-pressure/.lake/build
run() {  # label, then the lake build
  local label=$1; shift
  echo "== $label"
  /usr/bin/time -f "   total: wall %e s, user %U s, sys %S s, max RSS %M KB" \
    env LEAN_NUM_THREADS=1 swarm/sw lean-pressure "$id" lake build "$@" 2>&1 \
    | grep -E 'Built|Replayed|total:|error' | sed 's/^/   /'
}
# 1. clean: remove only these modules' outputs (Mathlib and the other QS modules stay built)
rm -f $b/lib/lean/QS/Lib/AngularDet* $b/lib/lean/QS/Tests/AngularDet* $b/ir/QS/Lib/AngularDet* $b/ir/QS/Tests/AngularDet*
run "clean build of the five modules" "${mods[@]}"
# 2. no change
run "no-change rebuild" "${mods[@]}"
# 3. a comment in the library module (restored from git afterwards)
f=lean-pressure/QS/Lib/AngularDetKrylov.lean
git diff --quiet -- "$f" || { echo "$f has uncommitted changes: not touching it"; exit 1; }
trap 'git checkout -- "$f"' EXIT
echo "-- M191 incremental test" >> "$f"
run "comment appended to QS/Lib/AngularDetKrylov.lean" "${mods[@]}"
git checkout -- "$f"; trap - EXIT
run "back to the committed file" "${mods[@]}"
# 4. warm import alone: the library's imports with an empty body
echo "== warm imports of the library (lake lean on an import-only scratch module, profiler)"
mkdir -p lean-pressure/scratch
sed -n '1,/^$/p;/^import/p' "$f" | grep -E '^(module|public import|import)' > lean-pressure/scratch/M191_imports.lean
/usr/bin/time -f "   total: wall %e s, user %U s, max RSS %M KB" \
  swarm/sw lean-pressure "$id" lake lean scratch/M191_imports.lean -- -Dprofiler=true 2>&1 \
  | grep -E 'import took|total:' | sed 's/^/   /'
