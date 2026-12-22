#!/usr/bin/env bash
# Comparator, part 1 (orchestrator): export the statement and the proof once, for comparator_kernel.sh.
#   bash swarm/ORCH/cluster/comparator_export.sh <rev> <tag> <project> <statement module> <proof module> <theorem> <proposition>
# The archive is ../in/ORCH-<tag>-<rev>.tar (sources under lean-pressure/), <project> a saved lean-pressure directory with
# its build. Works on the node's local storage. The exports hold what `lake comparator` itself would export
# (Lake/CLI/Check.lean, compareIt, v4.36.0): the theorem, the permitted axioms and the kernel's built-in constants.
# Output: ~/orcd/pool/orch/out/ORCH/<tag>/export-<rev7>/{challenge,solution}.ndjson, comparator.json, Challenge.lean, SHA256SUMS.
set -euo pipefail
rev=$1 tag=$2 saved=$3 smod=$4 pmod=$5 thm=$6 prop=$7
[[ $rev =~ ^[0-9a-f]{40}$ && $tag =~ ^[A-Za-z0-9_-]+$ && -d $saved/.lake/build ]]
archive=$PWD/../in/ORCH-$tag-$rev.tar
test "$(git get-tar-commit-id < "$archive")" = "$rev"
out=$HOME/orcd/pool/orch/out/ORCH/$tag/export-${rev:0:7}
mkdir -p "$out"
work=/tmp/orch-export-$tag-${SLURM_JOB_ID:?}
rm -rf "$work"; mkdir -p "$work/packages" "$work/toolchain" "$work/project" "$work/tmp"
trap 'cd /; rm -rf "$work"' EXIT
export TMPDIR=$work/tmp LEAN_NUM_THREADS=${SLURM_CPUS_PER_TASK:-1}
copy() {  # <from> <to>: a tree of many small files, in parallel
    (cd "$1" && find . -type d -print0) | (cd "$2" && xargs -0 -r mkdir -p)
    (cd "$1" && find . ! -type d -print0 | xargs -0 -r -P 16 -n 100 cp -dp --parents -t "$2")
}
copy "$(readlink -f "$HOME/lean/mathlib_base/.lake/packages")" "$work/packages"
copy "$(ls -d "$HOME"/.elan/toolchains/*"$(tar -xOf "$archive" lean-pressure/lean-toolchain | sed 's#.*:##')")" "$work/toolchain"
export PATH="$work/toolchain/bin:$PATH"
tar -xf "$archive" -C "$work/project"
cd "$work/project/lean-pressure"
mkdir -p .lake/build; copy "$saved/.lake/build" "$PWD/.lake/build"; ln -s "$work/packages" .lake/packages
printf 'module\n\npublic import %s\n\n/-! The challenge: the proposition, to be proved. -/\n\npublic theorem %s : %s := sorry\n' "$smod" "$thm" "$prop" > QS/Challenge.lean
cat > comparator.json <<JSON
{"challenge_module": "QS.Challenge", "solution_module": "$pmod", "theorem_names": ["$thm"],
 "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"]}
JSON
lake build QS.Challenge "$pmod" 2>&1 | grep -v -E '^(✔|ℹ|⚠)|linter' | tail -4
names=(Quot Quot.mk Quot.lift Quot.ind "$thm" propext Quot.sound Classical.choice Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd
    Nat.div Nat.mod Nat.beq Nat.ble Nat.land Nat.lor Nat.xor Nat.shiftLeft Nat.shiftRight String.ofList Char.ofNat List
    eagerReduce Nat String String.mk Char optParam autoParam semiOutParam outParam)
for x in challenge:QS.Challenge solution:"$pmod"; do
    /usr/bin/time -f "export ${x%%:*}: wall %e s, peak KiB %M" lake env leanexport "${x#*:}" -- "${names[@]}" > "$out/${x%%:*}.ndjson.part"
    mv "$out/${x%%:*}.ndjson.part" "$out/${x%%:*}.ndjson"
done
cp comparator.json QS/Challenge.lean lean-toolchain lakefile.toml lake-manifest.json "$out/"
(cd "$out" && sha256sum challenge.ndjson solution.ndjson | tee SHA256SUMS && ls -la --time-style=+%H:%M *.ndjson | awk '{print $5, $NF}' && wc -l solution.ndjson)
echo "ORCH $tag $rev exported"
