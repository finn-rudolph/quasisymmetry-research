#!/usr/bin/env bash
# Private incremental Lake run with X235 constant traversal before and after the edit.
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
repo=$PWD
here=$repo/swarm/X315/cluster
rev=2df7ddd7e6916ed4586db056f5026955ad5a0a98
small=0
if [[ ${1:-} == --small ]]; then
    small=1
    export LEAN_NUM_THREADS=1
    mkdir -p lean-pressure/scratch/X315
    dir=$(mktemp -d "$repo/lean-pressure/scratch/X315/small.XXXXXX")
    pkg=$repo/lean-pressure
    run_lean() {
        flock swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X315 "$@"
    }
    run_check() { swarm/sw run X315 "$here/check.py" "$@"; }
else
    root=$repo/../out/ORCH/checkX261
    grep -Fqx 'Integrated check X261 621db2ed122a3fef67b5cd575a0cc8147b8bd3c6 passed.' "$root/slurm-33707756.out"
    grep -qx '  PASS' "$root/run-33707756-0/check.log"
    cache=$root/run-33707756-0/project/lean-pressure
    src=$repo/../in/ORCH-X315-$rev.tar
    test "$(git get-tar-commit-id < "$src")" = "$rev"
    dir=$repo/../out/X315/build/run-$rev
    # Stable private copy across restarts. Lake validates the traces on every invocation.
    mkdir -p "$dir"
    exec 9>"$dir/build.lock"
    flock -n 9
    pkg=$dir/project/lean-pressure
    if ! test -s "$dir/ready"; then
        mkdir -p "$dir/project"
        tar -xf "$src" -C "$dir/project" lean-pressure
        for f in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$cache/$f" "$pkg/$f"; done
        mkdir -p "$pkg/.lake"
        if ! test -e "$pkg/.lake/packages"; then ln -s "$HOME/lean/mathlib_base/.lake/packages" "$pkg/.lake/packages"; fi
        cp -a "$cache/.lake/build" "$pkg/.lake/"
        test -s "$pkg/.lake/build/lib/lean/QS/Proofs/PressureRigidity.olean"
        echo "$rev" > "$dir/ready"
    fi
    test "$(cat "$dir/ready")" = "$rev"
    export LEAN_NUM_THREADS=${SLURM_CPUS_PER_TASK:-8}
    cd "$pkg"
    run_lean() { "$@"; }
    run_check() { python3 -B "$here/check.py" "$@"; }
    echo "X315 $rev from 33707756, job $SLURM_JOB_ID, threads $LEAN_NUM_THREADS"
    lean --version
fi
mkdir -p "$dir/logs" "$pkg/scratch"
logs=$dir/logs
timing='wall %e s, user %U s, system %S s, largest process RSS %M KiB'
function measure {
    local tag=$1
    shift
    echo "$(date -Is) $tag $*"
    if ((small)); then
        run_lean "$@" >"$logs/$tag.log" 2>&1 || { tail -30 "$logs/$tag.log"; exit 3; }
    else
        /usr/bin/time -f "$tag $timing" -a -o "$logs/times.txt" "$@" > "$logs/$tag.log" 2>&1 ||
            { tail -30 "$logs/$tag.log"; exit 3; }
        tail -1 "$logs/times.txt"
    fi
    tail -2 "$logs/$tag.log"
}
function constants {
    local label=$1
    # The before dump uses the private, still unchanged 33707756 oleans.
    # Do this only once, before Lake can update them, including on restart.
    if [[ $label == before && -s "$dir/before.done" ]]; then return; fi
    measure "walk-$label" lake env lean --run "$repo/swarm/X235/Export.lean" \
        "$logs/modules" "$logs/roots" "$dir/$label.tsv"
    run_check "$label" "$dir/$label.tsv" | tee "$logs/$label.txt"
    if [[ $label == before ]]; then echo complete >"$dir/before.done"; fi
}
function report_axioms {
    local tag=$1
    measure "axioms-$tag" lake lean "${ax#"$pkg/"}"
    run_check axioms "$ax" "$logs/axioms-$tag.log" | tee "$logs/axioms-$tag.txt"
}
if ((small)); then
    echo QS > "$logs/modules"
    echo Nat.add_comm > "$logs/roots"
    ax="$dir/Small.lean"
    printf 'module\nimport QS\n#print axioms Nat.add_comm\n' >"$ax"
    measure sample lake --no-build build +QS:leanArts
    constants small
    report_axioms small
    exit 0
fi
echo QS.Proofs.ParticularAlgebraicity > "$logs/modules"
echo QS.ParticularAlgebraicity.proof > "$logs/roots"
constants before
# Exercise 20 first. Its private cache must work independently of the raw proofs.
measure early lake build QS.Proofs.ParticularAlgebraicity QS.Tests.ParticularInterfaces
constants after
ax="$pkg/scratch/X315Early.lean"
printf 'module\nimport QS.Proofs.ParticularAlgebraicity\n#print axioms QS.ParticularAlgebraicity.proof\n' >"$ax"
report_axioms early
measure rows lake build QS.Data.TransverseInvRawTangent QS.Data.TransverseInvMid
measure raw lake build QS.Proofs.TransverseInvCorrect
measure poles lake build QS.Proofs.TransverseInvConstant
measure local lake build QS.Proofs.TransverseInvTests QS.Proofs.TransverseEndFastGlobal
measure consumers lake build QS.Proofs.TransverseKernelRigidity QS.Proofs.PressureRigidity \
    QS.Proofs.TransverseKernelRigidity_witness QS.Proofs.ParticularAlgebraicity_witness \
    QS.Tests.RankOneInterfaces QS.Tests.RankSliceInterfaces QS.Tests.OneCircleWitness
ax="$pkg/scratch/X315Proofs.lean"
roots=(TransverseKernelRigidity ParticularAlgebraicity RankOneCircle ParticularConics QuarticRigidity
    CubicFirstExclusion PressureP6Rigidity DefiniteCircle AngularRigidity ForceFreeProfile PressureRigidity
    TransverseKernelRigidity_witness ParticularAlgebraicity_witness)
{
    echo module
    printf 'import QS.Proofs.%s\n' "${roots[@]}" TransverseInvCorrect TransverseEndFastGlobal TransverseInvConstant
    printf '#print axioms QS.%s.proof\n' "${roots[@]}"
    printf '#print axioms QS.RankTransverse.V.%s\n' Flow.correct Germ.correct Path.fastCoefficient Correct.constant
} >"$ax"
report_axioms final
cp "$ax" "$logs/"
tar czf "$dir/checks.tgz" -C "$dir" logs
echo "X315 build $rev passed."
