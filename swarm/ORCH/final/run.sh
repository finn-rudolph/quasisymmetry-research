#!/usr/bin/env bash
# The comparator's run (the user, 11 Dec 2026) on the trees swarm/ORCH/final_tree.sh made in <dir>:
#   1. the challenge project: lake build, then the export of QS.Challenge with the names `lake comparator` exports
#      from the solution (its line "Exporting #[...] from QS.Proofs.N", toolchain v4.36.0) into <dir>/challenge.ndjson
#   2. lean/check.sh on the solution; it must also report 0 declarations that use sorry
#   3. lake comparator --challenge-from-export ../challenge.ndjson [--paranoid] on the solution
# Both trees need their .lake first: packages as real files inside the project (the sandbox hides the home
# directories, so a link out of the project breaks), the solution's build copied in.
#
#   swarm/ORCH/final/run.sh <dir> [--paranoid]        exit 0 accepted, else the failing step's exit code
set -uo pipefail
[ $# -ge 1 ] || { echo "usage: swarm/ORCH/final/run.sh <dir> [--paranoid]" >&2; exit 2; }
dir=$(cd "$1" && pwd); shift
export PATH=$HOME/.elan/bin:$PATH
NAMES="Quot Quot.mk Quot.lift Quot.ind QS.N.proof propext Quot.sound Classical.choice Nat.add Nat.sub Nat.mul Nat.pow
Nat.gcd Nat.div Nat.mod Nat.beq Nat.ble Nat.land Nat.lor Nat.xor Nat.shiftLeft Nat.shiftRight String.ofList Char.ofNat
List eagerReduce Nat String String.mk Char optParam autoParam semiOutParam outParam"

echo "== 1. the challenge ($(date '+%F %T'))"
cd "$dir/challenge" || exit 2
lake build 2>&1 | grep -vE "^\s*(✔|⣿)" | tail -5
[ "${PIPESTATUS[0]}" = 0 ] || { echo "the challenge did not build"; exit 2; }
lake env leanexport QS.Challenge -- $NAMES > "$dir/challenge.ndjson" || { echo "the challenge's export failed"; exit 2; }
echo "challenge.ndjson: $(wc -c < "$dir/challenge.ndjson") bytes, sha256 $(sha256sum "$dir/challenge.ndjson" | cut -c1-16)"

echo "== 2. lean/check.sh on the solution ($(date '+%F %T'))"
cd "$dir/lean" || exit 2
./check.sh | tee "$dir/check.txt"; rc=${PIPESTATUS[0]}
[ "$rc" = 0 ] || { echo "check.sh: exit $rc"; exit "$rc"; }
grep -q "declarations that use sorry: 0$" "$dir/check.txt" || { echo "a declaration uses sorry"; exit 1; }

echo "== 3. lake comparator --challenge-from-export ../challenge.ndjson $* ($(date '+%F %T'))"
T=(); [ -x /usr/bin/time ] && T=(/usr/bin/time -v)
${T[@]+"${T[@]}"} lake comparator --challenge-from-export ../challenge.ndjson "$@" > "$dir/comparator.txt" 2>&1; rc=$?
grep -vE "^\s*(✔|⣿)" "$dir/comparator.txt" | grep -n -m1 "Build completed" | cut -c1-200
sed -n '/Build completed/,$p' "$dir/comparator.txt" | cut -c1-400 | tail -80
echo "== comparator: exit $rc (0 accepted, 1 rejected, 2 could not start) ($(date '+%F %T'))"
exit "$rc"
