#!/usr/bin/env bash
# M197: replay cost by part. Export single declarations (with their closure) and time every kernel on each
# with swarm/M191/replay/kernels.py (one process per kernel, --jobs=1 for con-*).
# Run from the checkout root:  bash swarm/M197/replay/decl_exports.sh <ID> [outdir] ["label ..."]
# outdir defaults to lean-pressure/scratch/M197_decls (not in git).
set -uo pipefail
id=${1:?usage: decl_exports.sh <ID> [outdir]}
out=${2:-lean-pressure/scratch/M197_decls}
mkdir -p "$out"
abs=$(cd "$out" && pwd)
ext=(Quot Quot.mk Quot.lift Quot.ind propext Quot.sound Classical.choice
  Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd Nat.div Nat.mod Nat.beq Nat.ble Nat.land Nat.lor Nat.xor
  Nat.shiftLeft Nat.shiftRight String.ofList Char.ofNat List eagerReduce Nat String String.mk Char
  optParam autoParam semiOutParam outParam)
sets=(
  "baseline|QS.Lib.AngularEightMinors|QS.AngularEight.det_eq_of_tableOkH"
  "direct|QS.Lib.AngularEightDirect|QS.AngularEight.det_rowMatrix"
  "factored|QS.Lib.AngularEightFactors|QS.AngularEight.fastFactor_eq QS.AngularEight.slowFactor_eq"
  "link|QS.Lib.AngularEightLink|QS.AngularEight.rows_of_input"
  "truncated|QS.Lib.AngularEightTruncated|QS.AngularEight.topCheck_truncated"
)
only=${3:-}  # optional space-separated labels to run
for s in "${sets[@]}"; do
  IFS='|' read -r label mod decls <<< "$s"
  if [ -n "$only" ] && [[ " $only " != *" $label "* ]]; then continue; fi
  echo "== $label: $decls from $mod"
  # shellcheck disable=SC2086
  /usr/bin/time -f "   export: wall %e s, user %U s, max RSS %M KB" \
    swarm/sw lean-pressure "$id" lake env leanexport "$mod" -- $decls "${ext[@]}" > "$abs/$label.raw"
  grep -v '^\[sw\]' "$abs/$label.raw" > "$abs/$label.export"; rm -f "$abs/$label.raw"
  (cd "$abs" && sha256sum "$label.export" | sed 's/^/   /')
  M191_JOBS=1 SW_MEM_GB=8 SW_TIMEOUT=1800 swarm/sw run "$id" swarm/M191/replay/kernels.py "$abs/$label.export" \
    2>&1 | sed "s#$PWD/##g; s/^/   /"  # no absolute paths in the committed log
done
