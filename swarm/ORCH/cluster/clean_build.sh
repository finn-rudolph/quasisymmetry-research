#!/usr/bin/env bash
# Clean build (orchestrator): build targets from no QS cache at all, as an outside checker would, and time it.
#   bash swarm/ORCH/cluster/clean_build.sh <rev> <tag> "<targets>" "<roots>"
# Runs from the cluster checkout. The archive is ../in/ORCH-<tag>-<rev>.tar (git archive <rev> lean-pressure).
# Only Mathlib is prebuilt (its package directory is linked). A fresh project per Slurm job in
# ~/orcd/pool/orch/out/ORCH/<tag>/project-<job>. A restart after preemption continues in it and says so: its
# wall time then is not that of one clean build. Lake builds as many modules at a time as the job has cores.
# Writes <log>.build (Lake), <log>.tsv (every 20 s: pid, module, elapsed s, CPU s, RSS KiB, peak KiB), <log>.axioms.
set -euo pipefail
rev=$1 tag=$2
read -ra targets <<<"$3"
read -ra roots <<<"$4"
[[ $rev =~ ^[0-9a-f]{40}$ && $tag =~ ^[A-Za-z0-9_-]+$ && ${#targets[@]} -gt 0 && ${#roots[@]} -gt 0 ]]
job=${SLURM_JOB_ID:?} restart=${SLURM_RESTART_COUNT:-0}
archive=$PWD/../in/ORCH-$tag-$rev.tar
test "$(git get-tar-commit-id < "$archive")" = "$rev"
out=$HOME/orcd/pool/orch/out/ORCH/$tag
project=$out/project-$job
mkdir -p "$project" "$out/tmp"
export TMPDIR=$out/tmp PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=${SLURM_CPUS_PER_TASK:-1}
tar -xf "$archive" -C "$project"
cd "$project/lean-pressure"
mkdir -p .lake scratch
if [[ ! -L .lake/packages ]]; then ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages; fi
built() { find .lake/build/lib/lean/QS -name '*.olean' 2>/dev/null | wc -l; }
log=$out/$rev-$job-$restart
echo "ORCH $tag $rev clean build, $LEAN_NUM_THREADS cores, ${SLURM_MEM_PER_NODE:-?} MiB, restart $restart, $(built) QS modules built before"
grep -m1 'model name' /proc/cpuinfo
sample() {
    while sleep 20; do
        for p in $(pgrep -u "$USER" -x lean || true); do
            m=$(tr '\0' '\n' <"/proc/$p/cmdline" 2>/dev/null | grep -m1 -oE 'QS/[A-Za-z0-9_/]+\.lean') || continue
            read -r e c r < <(ps -o etimes=,cputimes=,rss= -p "$p") || continue
            k=$(awk '/VmHWM/{print $2}' "/proc/$p/status" 2>/dev/null) || continue
            printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$p" "$m" "$e" "$c" "$r" "$k"
        done
    done >>"$log.tsv"
}
sample & sampler=$!
trap 'kill $sampler 2>/dev/null || true' EXIT
rc=0
/usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' lake build "${targets[@]}" >"$log.build" 2>&1 || rc=$?
kill $sampler 2>/dev/null || true
grep -E '\] Built .*\(([0-9]+m|[0-9]{3,}(\.[0-9]+)?s)' "$log.build" || true
echo "heaviest modules (peak GiB, last sampled s, module):"
awk -F'\t' '{if($6>p[$2])p[$2]=$6; if($3>t[$2])t[$2]=$3} END{for(m in p) printf "%.1f\t%d\t%s\n",p[m]/1048576,t[m],m}' "$log.tsv" | sort -rn | head -25
if (( rc != 0 )); then grep -A3 -E '^error|✖' "$log.build" | head -60; tail -5 "$log.build"; exit "$rc"; fi
tail -2 "$log.build"
echo "$(built) QS modules built"
{
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${roots[@]}"
} >scratch/ORCHAxioms.lean
lake lean scratch/ORCHAxioms.lean >"$log.axioms" 2>&1 || { tail -60 "$log.axioms"; exit 1; }
for t in "${roots[@]}"; do
    grep -Fx "'$t' depends on axioms: [propext, Classical.choice, Quot.sound]" "$log.axioms" ||
        { echo "Check the axiom report for $t"; grep -F "'$t'" "$log.axioms"; exit 1; }
done
echo "ORCH $tag $rev passed"
