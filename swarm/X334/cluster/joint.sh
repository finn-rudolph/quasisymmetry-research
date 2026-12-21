#!/usr/bin/env bash
# On the private build after p5, reuse the eight 26C modules that changed
# directly or transitively in the int-end merge. Lake checks freshness.
set -euo pipefail

copy_checked() {
    local donor=$1 dest=$2 m dir
    shift 2
    for m in "$@"; do
        cmp "$donor/QS/$m.lean" "$dest/QS/$m.lean"
        test -s "$donor/.lake/build/lib/lean/QS/$m.olean"
        for dir in .lake/build/{lib/lean,ir}/QS; do
            mkdir -p "$dest/$dir/${m%/*}"
            cp -a "$donor/$dir/$m".* "$dest/$dir/${m%/*}/"
        done
    done
}

rev=$1
if [[ $rev == --small ]]; then
    export SW_MEM_GB=4 LEAN_NUM_THREADS=1
    out=$PWD/lean-pressure/scratch
    mkdir -p "$out/copy/QS/Lib"
    cp lean-pressure/QS/Lib/ClockConicArc.lean "$out/copy/QS/Lib/"
    copy_checked lean-pressure "$out/copy" Lib/ClockConicArc
    cmp lean-pressure/.lake/build/lib/lean/QS/Lib/ClockConicArc.olean \
        "$out/copy/.lake/build/lib/lean/QS/Lib/ClockConicArc.olean"
    run=(swarm/sw lean-pressure X334)
    targets=(QS.Lib.ClockConicArc QS.Proofs.ConicCubicFrequency)
    roots=(QS.ClockCurve.geometry QS.ConicCubicFrequency.proof)
else
    [[ $rev =~ ^[0-9a-f]{40}$ ]]
    archive=$PWD/../in/ORCH-X334-$rev.tar
    test "$(git get-tar-commit-id < "$archive")" = "$rev"
    out=$HOME/orcd/pool/orch/out/X334/merge1
    donor=$HOME/orcd/pool/orch/out/ORCH/int-end/project/lean-pressure
    exec 9>"$out/lock"
    flock -n 9 || { echo 'X334 project busy'; exit 3; }
    cd "$out/project/lean-pressure"
    test -s .lake/build/lib/lean/QS/Proofs/CubicFirstConic.olean
    tar -xf "$archive" -C "$out/project"
    for f in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$donor/$f" "$f"; done
    copy_checked "$donor" "$PWD" Lib/Conic{Chart,Columns,Recurrence,Slots,Waves} \
        Data/ThirdSpeed{LowerJets,Pivots} Proofs/ThirdSpeedExclusion
    export PATH="$HOME/.elan/bin:$PATH" TMPDIR=$out/tmp
    export LEAN_NUM_THREADS=1
    run=()
    targets=(QS.Proofs.{EarlyPairConic,ConicCubicFrequency,CubicPairConic,ThirdSpeedExclusion,CubicFirstConic})
    roots=(QS.{EarlyPairConic,ConicCubicFrequency,CubicPairConic,ThirdSpeedExclusion,CubicFirstConic}.proof)
fi

tag=X334-joint-${SLURM_JOB_ID:-small}-${SLURM_RESTART_COUNT:-0}
log=$out/$tag.log
/usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' "${run[@]}" lake build "${targets[@]}" \
    >"$log" 2>&1 || { tail -80 "$log"; exit 1; }
grep -E 'Built QS\.|Build completed|^wall ' "$log" || true
{
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${roots[@]}"
} >"$out/X334Joint.lean"
if [[ $rev != --small ]]; then cp "$out/X334Joint.lean" scratch/; fi
log=$out/$tag-axioms.log
"${run[@]}" lake lean scratch/X334Joint.lean >"$log" 2>&1 || { tail -60 "$log"; exit 1; }
for t in "${roots[@]}"; do grep -F "'$t' depends on axioms" "$log"; done
if grep -q sorryAx "$log"; then exit 1; fi
echo "X334 $rev joint passed"
