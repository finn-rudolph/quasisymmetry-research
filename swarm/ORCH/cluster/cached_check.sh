#!/usr/bin/env bash
# Integrated cached check (orchestrator): build targets at a revision on an existing Lake cache, then print axioms.
#   bash swarm/ORCH/cluster/cached_check.sh <rev> <tag> <cache> "<targets>" "<roots>"
# Runs from the cluster checkout. The archive is ../in/ORCH-<tag>-<rev>.tar (git archive <rev> lean-pressure).
# The project is ~/orcd/pool/orch/out/ORCH/<tag>/project. If it already holds a build (a donor's project moved there,
# or an earlier run), it is reused and Lake revalidates it. Otherwise <cache>/.lake/build is copied in.
# <cache> is a lean-pressure directory with that toolchain, lakefile and manifest. Fails on a build error,
# a missing root or sorryAx.
# Lake builds ORCH_THREADS modules at a time (default 1): size the memory for that.
set -euo pipefail
rev=$1 tag=$2 cache=$3
read -ra targets <<<"$4"
read -ra roots <<<"$5"
[[ $rev =~ ^[0-9a-f]{40}$ && $tag =~ ^[A-Za-z0-9_-]+$ && ${#targets[@]} -gt 0 && ${#roots[@]} -gt 0 ]]
archive=$PWD/../in/ORCH-$tag-$rev.tar
test "$(git get-tar-commit-id < "$archive")" = "$rev"
out=$HOME/orcd/pool/orch/out/ORCH/$tag
mkdir -p "$out/project" "$out/tmp"
export TMPDIR=$out/tmp
exec 9>"$out/lock"
flock -n 9 || { echo "ORCH $tag project busy"; exit 3; }
tar -xf "$archive" -C "$out/project"
cd "$out/project/lean-pressure"
mkdir -p .lake scratch
if [[ ! -d .lake/build ]]; then
    for f in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$cache/$f" "$f"; done
    mkdir -p .lake/incoming
    cp -a "$cache/.lake/build" .lake/incoming/
    mv .lake/incoming/build .lake/build
fi
if [[ ! -L .lake/packages ]]; then ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages; fi
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=${ORCH_THREADS:-1}
log=$out/$rev-${SLURM_JOB_ID:-local}-${SLURM_RESTART_COUNT:-0}
echo "ORCH $tag $rev, ${SLURM_CPUS_PER_TASK:-?} cores"
/usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' lake build "${targets[@]}" >"$log.build" 2>&1 ||
    { tail -80 "$log.build"; exit 1; }
# The modules that took 100 s or more, as Lake reports them.
grep -E '\] Built .*\(([0-9]+m|[0-9]{3,}(\.[0-9]+)?s)' "$log.build" || true
tail -3 "$log.build"
{
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${roots[@]}"
} >scratch/ORCHAxioms.lean
lake lean scratch/ORCHAxioms.lean >"$log.axioms" 2>&1 || { tail -60 "$log.axioms"; exit 1; }
for t in "${roots[@]}"; do grep -F "'$t' depends on axioms" "$log.axioms"; done
if grep -q sorryAx "$log.axioms"; then echo "ORCH $tag $rev: sorryAx"; exit 1; fi
echo "ORCH $tag $rev passed"
