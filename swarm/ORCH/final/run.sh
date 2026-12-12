#!/usr/bin/env bash
# The comparator's run (the user, 11 Dec 2026) on the trees swarm/ORCH/final_tree.sh made in <dir>:
#   1. the challenge project: lake build, then the export of QS.Challenge with the names `lake comparator` exports
#      from the solution (its line "Exporting #[...] from QS.Proofs.N", toolchain v4.36.0) into <dir>/challenge.ndjson
#   2. lean/check.sh on the solution; it must also report 0 declarations that use sorry
#   3. lake comparator --challenge-from-export ../challenge.ndjson on the solution, with lean/comparator.json and
#      one extra kernel: <dir>/comparator_<kernel>.json names it in external_kernels, as the toolchain's program run
#      with the arguments --paranoid gives it (seen 12 Dec). The comparator runs the kernels one after another, Lean's
#      default kernel always last: one job per kernel, in parallel, takes the time of the slowest, not the sum.
#      default: Lean's kernel only; paranoid: --paranoid, all six in one run.
# Both trees need their .lake first: packages as real files inside the project (the sandbox hides the home
# directories, so a link out of the project breaks), the solution's build copied in. On the cluster set
# COMPARATOR_BWRAP=swarm/ORCH/final/bwrap_noclearenv.sh (its bwrap 0.4.0) and TMPDIR (the exports go there).
#
#   swarm/ORCH/final/run.sh <dir> <kernel>   kernel: default leanchecker-paranoid lean4lean nanoda con-leche con-ron
#                                            or paranoid; exit 0 accepted, else the failing step's exit code
set -uo pipefail
[ $# -eq 2 ] || { echo "usage: swarm/ORCH/final/run.sh <dir> <kernel>" >&2; exit 2; }
dir=$(cd "$1" && pwd -P); kernel=$2
export PATH=$HOME/.elan/bin:$PATH
bin=$(cd "$dir/lean" && cd "$(dirname "$(readlink -f "$(elan which lean)")")" && pwd -P) || exit 2
case $kernel in
  default|paranoid) ext= ;;
  leanchecker-paranoid) ext="\"$bin/leanchecker-paranoid\", \"--silent\", \"--from-export\"" ;;
  lean4lean) ext="\"$bin/lean4lean\", \"--import\"" ;;
  nanoda) ext="\"$bin/nanoda_bin\"" ;;
  con-leche|con-ron) ext="\"$bin/$kernel\"" ;;
  *) echo "unknown kernel $kernel" >&2; exit 2 ;;
esac
cfg=$dir/comparator_$kernel.json
python3 - "$dir/lean/comparator.json" "$kernel" "$ext" > "$cfg" <<'PY' || exit 2
import json, sys
c = json.load(open(sys.argv[1]))
if sys.argv[3]:
    c["external_kernels"] = {sys.argv[2]: json.loads("[" + sys.argv[3] + "]")}
print(json.dumps(c, indent=1))
PY
echo "kernel $kernel; config $cfg:"; cat "$cfg"; echo "TMPDIR=${TMPDIR:-}; COMPARATOR_BWRAP=${COMPARATOR_BWRAP:-}"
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

P=(); [ "$kernel" = paranoid ] && P=(--paranoid)
echo "== 3. lake comparator --config $cfg --challenge-from-export ../challenge.ndjson ${P[*]:-} ($(date '+%F %T'))"
T=(); [ -x /usr/bin/time ] && T=(/usr/bin/time -v)
${T[@]+"${T[@]}"} lake comparator --config "$cfg" --challenge-from-export ../challenge.ndjson ${P[@]+"${P[@]}"} \
  > "$dir/comparator.txt" 2>&1; rc=$?
grep -vE "^\s*(✔|⣿)" "$dir/comparator.txt" | grep -n -m1 "Build completed" | cut -c1-200
sed -n '/Build completed/,$p' "$dir/comparator.txt" | cut -c1-400 | tail -80
echo "== comparator: exit $rc (0 accepted, 1 rejected, 2 could not start) ($(date '+%F %T'))"
exit "$rc"
