#!/usr/bin/env bash
# M191: regenerate the two comparator export inputs of the angular-determinant pilot and replay them.
# Run from the checkout root:  bash swarm/M191/replay/export.sh <ID> [outdir]
# outdir defaults to lean-pressure/scratch/M191_replay (not in git; the exports are ~37 MB each).
# The same declaration roots as `lake comparator` (Lake/CLI/Check.lean): Quot, the three theorems, the
# permitted axioms and the kernel extension constants. The challenge module is copied in only for the
# export and removed afterwards; it states the theorems with `sorry`.
set -euo pipefail
id=${1:?usage: export.sh <ID> [outdir]}
out=${2:-lean-pressure/scratch/M191_replay}
mkdir -p "$out"
abs=$(cd "$out" && pwd)
roots=(Quot Quot.mk Quot.lift Quot.ind
  QS.AngularDet.firstFactor_firstRow QS.AngularDet.det_shiftedKrylov_ne_zero
  QS.AngularDet.firstFactor_firstRow_eq_zero_iff QS.AngularDet.firstFactor_order
  propext Quot.sound Classical.choice
  Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd Nat.div Nat.mod Nat.beq Nat.ble Nat.land Nat.lor Nat.xor
  Nat.shiftLeft Nat.shiftRight String.ofList Char.ofNat List eagerReduce Nat String String.mk Char
  optParam autoParam semiOutParam outParam)
ch=lean-pressure/QS/Tests/AngularDetChallenge.lean
cp swarm/M191/replay/AngularDetChallenge.lean "$ch"
trap 'rm -f "$ch"' EXIT
swarm/sw lean-pressure "$id" lake build QS.Lib.AngularDetOrder QS.Tests.AngularDetChallenge >/dev/null
for side in challenge solution; do
  mod=QS.Lib.AngularDetOrder; [ "$side" = challenge ] && mod=QS.Tests.AngularDetChallenge
  /usr/bin/time -f "$side export: wall %e s, user %U s, max RSS %M KB" \
    swarm/sw lean-pressure "$id" lake env leanexport "$mod" -- "${roots[@]}" > "$abs/$side.raw"
  grep -v '^\[sw\]' "$abs/$side.raw" > "$abs/$side.export"; rm -f "$abs/$side.raw"
done
(cd "$abs" && sha256sum challenge.export solution.export | tee SHA256SUMS && wc -c challenge.export solution.export)
/usr/bin/time -f "replay from exports: wall %e s, user %U s, max RSS %M KB" \
  swarm/sw lean-pressure "$id" lake comparator --config="$PWD/swarm/M191/replay/comparator.json" --paranoid \
    --inadvisably-no-sandbox --challenge-from-export="$abs/challenge.export" \
    --solution-from-export="$abs/solution.export" 2>&1 | grep -v '^\[sw\]\|^Exporting'
