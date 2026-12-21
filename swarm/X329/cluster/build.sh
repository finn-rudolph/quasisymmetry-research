#!/usr/bin/env bash
# The verified project supplies the build cache. Never build in the donor.
set -euo pipefail
export LEAN_NUM_THREADS=1
stage=${2:-jets}
[[ $stage == jets || $stage == proof ]]
jets=80b662a41afab174fce90ffa47ae982ed83fe276
if [[ $1 == --small ]]; then
    # Run inside the workstation lane with a one-column scratch target.
    out=$PWD/lean-pressure/scratch
    mkdir -p "$out"
    sed '/^\/-- .* times Q3/,$d' lean-pressure/QS/Data/FullSpeedLowerJets.lean >"$out/X329two.lean"
    printf 'end\nend QS.FullSpeed\n' >>"$out/X329two.lean"
    run=(swarm/sw lean-pressure X329)
    targets=(QS.Lib.ConicColumns)
    roots=(QS.Conic.column_zero)
    if [[ $stage == proof ]]; then
        targets+=(QS.Lib.ConicFifth QS.Proofs.FullSpeedTestChain QS.Proofs.ConicFifthSlots)
        roots+=(QS.Conic.p5Rows QS.Conic.eval_fifthPoly QS.FullSpeed.regular_tests_excluded
                QS.ConicFifthSlots.proof)
    fi
else
    rev=$1
    [[ $rev =~ ^[0-9a-f]{40}$ ]]
    archive=$PWD/../in/ORCH-X329-$rev.tar
    test "$(git get-tar-commit-id < "$archive")" = "$rev"
    out=$PWD/../out/X329/$stage/run-$rev
    if [[ $stage == jets ]]; then
        donor=$HOME/orcd/pool/orch/out/ORCH/checkM282/run-33884030-0
        grep -qx '  PASS' "$PWD/../out/ORCH/checkM282/run-33884030-0/check.log"
    else
        donor=$PWD/../out/X329/jets/run-$jets
        grep -Fq 'Build completed successfully' "$donor/X329-QS.Data.FullSpeedLowerJets.log"
    fi
    cache=$donor/project/lean-pressure
    mkdir -p "$out/project"
    tar -xf "$archive" -C "$out/project"
    cd "$out/project/lean-pressure"
    for f in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$cache/$f" "$f"; done
    mkdir -p .lake scratch
    if [[ ! -L .lake/packages ]]; then ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages; fi
    if [[ ! -d .lake/build ]]; then cp -a "$cache/.lake/build" .lake/; fi
    export PATH="$HOME/.elan/bin:$PATH"
    run=()
    targets=(QS.Lib.ConicColumns QS.Data.FullSpeedLowerJets)
    roots=(QS.Conic.column_zero QS.FullSpeed.checks{2,3,4})
    if [[ $stage == proof ]]; then
        cmp "$cache/QS/Data/FullSpeedLowerJets.lean" QS/Data/FullSpeedLowerJets.lean
        targets+=(QS.Lib.ConicFifth QS.Proofs.FullSpeedTestChain QS.Proofs.ConicFifthSlots
                 QS.Data.FullSpeedPivots QS.Proofs.FullSpeedTest)
        roots+=(QS.Conic.p5Rows QS.Conic.eval_fifthPoly QS.FullSpeed.regular_tests_excluded
                QS.FullSpeed.inputH_check QS.FullSpeed.inputL_check QS.FullSpeedTest_of
                QS.ConicFifthSlots.proof QS.FullSpeedTest.proof)
    fi
fi
timed() {
    local log=$out/X329-$1.log
    shift
    /usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' "${run[@]}" "$@" >"$log" 2>&1 ||
        { tail -60 "$log"; return 1; }
    tail -8 "$log"
}
for t in "${targets[@]}"; do timed "$t" lake build "$t"; done
if [[ $1 == --small ]]; then
    timed small lake lean scratch/X329two.lean
else
    data=FullSpeedLowerJets
    if [[ $stage == proof ]]; then data=FullSpeedPivots; fi
    timed profile lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false --profile "QS/Data/$data.lean"
fi
{
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${roots[@]}"
} >"$out/X329Axioms.lean"
if [[ $1 != --small ]]; then cp "$out/X329Axioms.lean" scratch/; fi
timed axioms lake lean scratch/X329Axioms.lean
for t in "${roots[@]}"; do
    line=$(grep -F "'$t' depends on axioms:" "$out/X329-axioms.log")
    # 19π is the sole inherited obligation of FullSpeedTest.proof.
    case $t in
        QS.ConicFifthSlots.proof|QS.FullSpeedTest.proof) ;;
        *) if grep -q sorryAx <<<"$line"; then exit 1; fi ;;
    esac
done
echo "X329 $1 passed"
