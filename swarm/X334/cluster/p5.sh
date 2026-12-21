#!/usr/bin/env bash
# P5 additions on the completed cache. 26C is frozen but left to X328.
set -euo pipefail
targets=(QS.Lib.{ClockCurveExclusionCasesP5,ClockConicArc,ClockConicWave})
roots=(QS.ClockCurve.{Curve.classification5,Curve.relations,geometry,wave_two,wave_third})
if [[ $1 == --small ]]; then
    out=$PWD/lean-pressure/scratch
    mkdir -p "$out"
    run=(swarm/sw lean-pressure X334)
    export LEAN_NUM_THREADS=1 SW_MEM_GB=4
else
    rev=$1
    [[ $rev =~ ^[0-9a-f]{40}$ ]]
    archive=$PWD/../in/ORCH-X334-$rev.tar
    test "$(git get-tar-commit-id < "$archive")" = "$rev"
    out=$HOME/orcd/pool/orch/out/X334/merge1
    cd "$out/project/lean-pressure"
    exec 9>"$out/lock"
    flock -n 9 || { echo "X334 project busy"; exit 3; }
    test -s .lake/build/lib/lean/QS/Proofs/ClockCurveExclusion.olean
    tar -xf "$archive" -C "$out/project"
    export PATH="$HOME/.elan/bin:$PATH" TMPDIR=$out/tmp
    export LEAN_NUM_THREADS=${SLURM_CPUS_PER_TASK:-2}
    run=()
    targets+=(QS.Lib.ClockEndBalanceBoundedP5
              QS.Proofs.{ClockCurveExclusionLocalP5,EarlyPairConic,CubicPairConic,CubicFirstConic,ThirdSpeedExclusion})
    roots+=(QS.ClockCurve.Curve.{Rates.Stationary.classify5,EndPlace.local_type5,conics5}
            QS.{EarlyPairConic.proof,CubicPairConic.proof,CubicFirstConic.of_companions})
fi
tag=X334-P5-${SLURM_JOB_ID:-small}-${SLURM_RESTART_COUNT:-0}
timed() {
    local log=$out/$tag-$1.log
    shift
    /usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' "${run[@]}" "$@" >"$log" 2>&1 ||
        { tail -100 "$log"; return 1; }
    tail -4 "$log"
}
timed build lake build "${targets[@]}"
{
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${roots[@]}"
    if [[ $1 != --small ]]; then
        printf '#print axioms %s\n' QS.{ThirdSpeedExclusion,CubicFirstConic}.proof
    fi
} >"$out/X334P5.lean"
if [[ $1 != --small ]]; then cp "$out/X334P5.lean" scratch/; fi
timed axioms lake lean scratch/X334P5.lean
for t in "${roots[@]}"; do
    row=$(grep -F "'$t'" "$out/$tag-axioms.log")
    echo "$row"
    [[ $row != *sorryAx* ]]
done
if [[ $1 != --small ]]; then
    for t in QS.{ThirdSpeedExclusion,CubicFirstConic}.proof; do
        grep -F "'$t'" "$out/$tag-axioms.log"
    done
    echo 'At this revision only 26C (X328) and its consumer 26-prime may still list sorryAx.'
fi
echo "X334 $1 P5 checks passed"
