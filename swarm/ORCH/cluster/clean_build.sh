#!/usr/bin/env bash
# Clean build (orchestrator): build targets from no QS cache at all, as an outside checker would, and time it.
#   bash swarm/ORCH/cluster/clean_build.sh <rev> <tag> "<targets>" "<roots>" [audit|all]
# With "audit", the package's own check.sh follows the timed build in the same project: it builds all of QS and
# checks the register and the axioms of every statement. The archive then needs lean/check.{py,sh} and lean/check_tests.
# With "all": the default target after the timed build, for a package without check.sh (the public repository).
# Runs from the cluster checkout. The archive is ../in/ORCH-<tag>-<rev>.tar (git archive <rev> lean-pressure).
# Only Mathlib is prebuilt. The toolchain, Mathlib and the project are on the node's local storage (/tmp, in memory:
# about 30 GB of the job's own): over NFS the workers spend 3-13% of their time on the CPU (measured 21 Dec).
# The build is saved every 15 min and at the end to ~/orcd/pool/orch/out/ORCH/<tag>/project-<job>. A restart after
# preemption continues from there and says so: its wall time then is not that of one clean build. Lake builds as
# many modules at a time as the job has cores.
# Writes <log>.build (Lake), <log>.tsv (every 20 s: pid, module, elapsed s, CPU s, RSS KiB, peak KiB), <log>.top.axioms, <log>.check.
set -euo pipefail
rev=$1 tag=$2
read -ra targets <<<"$3"
read -ra roots <<<"$4"
[[ $rev =~ ^[0-9a-f]{40}$ && $tag =~ ^[A-Za-z0-9_-]+$ && ${#targets[@]} -gt 0 && ${#roots[@]} -gt 0 ]]
job=${SLURM_JOB_ID:?} restart=${SLURM_RESTART_COUNT:-0}
archive=$PWD/../in/ORCH-$tag-$rev.tar
test "$(git get-tar-commit-id < "$archive")" = "$rev"
out=$HOME/orcd/pool/orch/out/ORCH/$tag
saved=$out/project-${ORCH_RESUME:-$job}  # ORCH_RESUME=<job>: go on from the saved build of an earlier job
work=/tmp/orch-$tag-$job
mkdir -p "$saved/lean-pressure/.lake/build" "$out/tmp"
exec 9>"$saved.lock"
flock -n 9 || { echo "another job works on $saved"; exit 3; }
rm -rf "$work"
mkdir -p "$work/tmp" "$work/packages" "$work/toolchain" "$work/project"
export TMPDIR=$work/tmp LEAN_NUM_THREADS=${SLURM_CPUS_PER_TASK:-1}
copy() {  # <from> <to>: a tree of many small files, in parallel
    (cd "$1" && find . -type d -print0) | (cd "$2" && xargs -0 -r mkdir -p)
    (cd "$1" && find . ! -type d -print0 | xargs -0 -r -P 32 -n 100 cp -dp --parents -t "$2")
}
t0=$SECONDS
copy "$(readlink -f "$HOME/lean/mathlib_base/.lake/packages")" "$work/packages"
lean_version=$(tar -xOf "$archive" lean-pressure/lean-toolchain | sed 's#.*:##')
copy "$(ls -d "$HOME"/.elan/toolchains/*"$lean_version")" "$work/toolchain"
export PATH="$work/toolchain/bin:$PATH"
tar -xf "$archive" -C "$work/project"
cd "$work/project/lean-pressure"
mkdir -p .lake/build scratch
copy "$saved/lean-pressure/.lake/build" "$PWD/.lake/build"
ln -s "$work/packages" .lake/packages
echo "local copies ready after $((SECONDS - t0)) s: $(du -sh "$work" | cut -f1); $(command -v lake), $(lean --version)"
save() { rsync -a "$work/project/lean-pressure/.lake/build/" "$saved/lean-pressure/.lake/build/"; }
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
sample 2>/dev/null & sampler=$!
(while sleep 900; do save || true; done) & saver=$!
finish() {
    kill $sampler $saver 2>/dev/null || true
    cd /
    save && tar -xf "$archive" -C "$saved" && echo "build saved to $saved"
    rm -rf "$work"
}
trap finish EXIT
trap 'exit 143' TERM
rc=0
/usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' lake build "${targets[@]}" >"$log.build" 2>&1 || rc=$?
kill $sampler 2>/dev/null || true
save
grep -E '\] Built .*\(([0-9]+m|[0-9]{3,}(\.[0-9]+)?s)' "$log.build" || true
echo "heaviest modules (peak GiB, last sampled s, module):"
awk -F'\t' '{if($6>p[$2])p[$2]=$6; if($3>t[$2])t[$2]=$3} END{for(m in p) printf "%.1f\t%d\t%s\n",p[m]/1048576,t[m],m}' "$log.tsv" | sort -rn | sed -n 1,25p
if (( rc != 0 )); then grep -A3 -E '^error|✖' "$log.build" | sed -n 1,60p; tail -5 "$log.build"; exit "$rc"; fi
tail -2 "$log.build"
echo "$(built) QS modules built"
axioms() {  # <name> <number of targets> <targets and roots>: standard axioms at every root
    local name=$1 n=$2; shift 2
    { echo module; printf 'import %s\n' "${@:1:n}"; printf '#print axioms %s\n' "${@:n+1}"; } >"scratch/ORCH$name.lean"
    lake lean "scratch/ORCH$name.lean" >"$log.$name.axioms" 2>&1 || { tail -60 "$log.$name.axioms"; exit 1; }
    local t bad=0
    for t in "${@:n+1}"; do
        awk -v q="'$t'" -v std='(propext|Classical[.]choice|Quot[.]sound)' '
            index($0, q " ") == 1 { r = substr($0, length(q) + 2)
              if (r == "does not depend on any axioms" || r ~ "^depends on axioms: \\[" std "(, " std ")*\\]$") { print; ok = 1 } }
            END { exit !ok }' "$log.$name.axioms" ||
            { echo "Check the axiom report for $t"; grep -F "'$t'" "$log.$name.axioms" || true; bad=1; }
    done
    return $bad
}
axioms top ${#targets[@]} "${targets[@]}" "${roots[@]}"
echo "ORCH $tag $rev top targets passed"
if [[ ${5:-} == audit ]]; then
    /usr/bin/time -f 'audit: wall %e user %U sys %S peak KiB %M' ./check.sh >"$log.check" 2>&1 || rc=$?
    tail -40 "$log.check"
    echo "$(built) QS modules built"
    if (( rc != 0 )); then grep -A3 -E '^error|✖' .lake/check/build.log | sed -n 1,60p; exit "$rc"; fi
    grep -qx '  PASS' "$log.check"
fi
if [[ ${5:-} == all ]]; then  # a package without check.sh: the default target, and the README's axiom check as written
    lake env lean --stdin >"$log.readme.axioms" 2>&1 <<'LEAN' || { cat "$log.readme.axioms"; exit 1; }
import QS.Proofs.Rigidity
import QS.Proofs.Rigidity_witness
#print axioms QS.Rigidity.proof
#print axioms QS.Rigidity_witness.proof
LEAN
    cat "$log.readme.axioms"
    /usr/bin/time -f 'all: wall %e user %U sys %S peak KiB %M' lake build >"$log.all.build" 2>&1 || rc=$?
    grep -c -i 'declaration uses' "$log.all.build" || true
    tail -2 "$log.all.build"
    echo "$(built) QS modules built"
    if (( rc != 0 )); then grep -A3 -E '^error|✖' "$log.all.build" | sed -n 1,60p; exit "$rc"; fi
fi
echo "ORCH $tag $rev passed"
