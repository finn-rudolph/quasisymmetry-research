#!/usr/bin/env bash
# M197: regenerate the comparator export inputs of the eight-row single-jet check and replay them.
# Run from the checkout root:  bash swarm/M197/replay/export.sh <ID> [outdir]
# outdir defaults to lean-pressure/scratch/M197_replay (not in git). Adapted from swarm/M191/replay/export.sh:
# the same declaration roots as `lake comparator` (Lake/CLI/Check.lean): Quot, the four theorems, the
# permitted axioms and the kernel extension constants. The challenge module is copied in only for the
# export and removed afterwards; it states the theorems with `sorry`.
set -euo pipefail
id=${1:?usage: export.sh <ID> [outdir]}
out=${2:-lean-pressure/scratch/M197_replay}
mkdir -p "$out"
abs=$(cd "$out" && pwd)
roots=(Quot Quot.mk Quot.lift Quot.ind
  QS.AngularEight.det_rowMatrix QS.AngularEight.eightRowCheck
  QS.AngularEight.eightRowCheck_fromInput QS.AngularEight.isInputJet_exists
  propext Quot.sound Classical.choice
  Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd Nat.div Nat.mod Nat.beq Nat.ble Nat.land Nat.lor Nat.xor
  Nat.shiftLeft Nat.shiftRight String.ofList Char.ofNat List eagerReduce Nat String String.mk Char
  optParam autoParam semiOutParam outParam)
ch=lean-pressure/QS/Tests/AngularEightChallenge.lean
cp swarm/M197/replay/AngularEightChallenge.lean "$ch"
trap 'rm -f "$ch"' EXIT
swarm/sw lean-pressure "$id" lake build QS.Lib.AngularEightLink QS.Tests.AngularEightChallenge >/dev/null
for side in challenge solution; do
  mod=QS.Lib.AngularEightLink; [ "$side" = challenge ] && mod=QS.Tests.AngularEightChallenge
  /usr/bin/time -f "$side export: wall %e s, user %U s, max RSS %M KB" \
    swarm/sw lean-pressure "$id" lake env leanexport "$mod" -- "${roots[@]}" > "$abs/$side.raw"
  grep -v '^\[sw\]' "$abs/$side.raw" > "$abs/$side.export"; rm -f "$abs/$side.raw"
done
(cd "$abs" && sha256sum challenge.export solution.export | tee SHA256SUMS && wc -c challenge.export solution.export)
/usr/bin/time -f "replay from exports: wall %e s, user %U s, max RSS %M KB" \
  swarm/sw lean-pressure "$id" lake comparator --config="$PWD/swarm/M197/replay/comparator.json" --paranoid \
    --inadvisably-no-sandbox --challenge-from-export="$abs/challenge.export" \
    --solution-from-export="$abs/solution.export" 2>&1 | grep -v '^\[sw\]\|^Exporting'
