#!/usr/bin/env bash
# X332, after X328/cluster/build.sh. Build only in a private copy.
set -euo pipefail
export LEAN_NUM_THREADS=1 SW_MEM_GB=4
targets=(QS.Lib.PressureSubarc QS.Proofs.CubicFirstExclusionTaylor)
roots=(QS.PressureData.{RegularOn.mono,CompatibleOn.mono,ParticularThrough.mono,ActiveThroughAt.mono,absentOn_of_inactive}
       QS.Pressure.P5.{mono,taylorRowsThrough} QS.Pressure.P6.taylorRowsThrough
       QS.PressureData.LowerAlgebraicAt.curvature_algebraic)
if [[ $1 == --small ]]; then
    out=$PWD/lean-pressure/scratch
    mkdir -p "$out"
    run=(swarm/sw lean-pressure X332)
else
    rev=$1
    [[ $rev =~ ^[0-9a-f]{40}$ ]]
    archive=$PWD/../in/ORCH-X332-$rev.tar
    test "$(git get-tar-commit-id < "$archive")" = "$rev"
    out=$PWD/../out/X332/splits/run-$rev
    donor=$HOME/orcd/pool/orch/out/ORCH/checkM282/run-33884030-0/project/lean-pressure
    grep -x '  PASS' "$PWD/../out/ORCH/checkM282/run-33884030-0/check.log"
    mkdir -p "$out/project"
    tar -xf "$archive" -C "$out/project"
    cd "$out/project/lean-pressure"
    for f in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$donor/$f" "$f"; done
    mkdir -p .lake scratch
    if [[ ! -L .lake/packages ]]; then ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages; fi
    if [[ ! -d .lake/build ]]; then cp -a "$donor/.lake/build" .lake/; fi
    export PATH="$HOME/.elan/bin:$PATH"
    run=()
    targets+=(QS.Lib.ClockEndBalanceBounded{Core,}
              QS.Proofs.ClockCurveExclusion{Local,LocalSix,Spin,FullExclude,Filters,}
              QS.Proofs.CubicFirstExclusion)
    roots+=(QS.ClockCurve.Curve.Signed.full_zero
            QS.ClockCurve.Curve.Rates.Stationary.{half_profile,full_profile,three_quarters_profile,spin_value,classify}
            QS.ClockCurve.Curve.EndPlace.{stationary_parameters,k_pole,bounded_parameters,bounded_pole,local_type}
            QS.ClockCurve.Curve.{Full.exclude,Slow.filter,exclude}
            QS.ClockCurveExclusion.proof QS.CubicFirstExclusion.proof)
fi

timed() {
    local log=$out/X332-$1.log
    echo "$1"
    shift
    /usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' "${run[@]}" "$@" >"$log" 2>&1 ||
        { tail -100 "$log"; return 1; }
    tail -4 "$log"
}
for t in "${targets[@]}"; do timed "$t" lake build "$t"; done
{
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${roots[@]}"
} >"$out/X332Axioms.lean"
if [[ $1 != --small ]]; then cp "$out/X332Axioms.lean" scratch/; fi
timed axioms lake lean scratch/X332Axioms.lean
for t in "${roots[@]}"; do grep -F "'$t'" "$out/X332-axioms.log"; done
if grep -q sorryAx "$out/X332-axioms.log"; then exit 1; fi
echo "X332 $1 passed"
