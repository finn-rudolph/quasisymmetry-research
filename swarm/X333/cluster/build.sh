#!/usr/bin/env bash
# X333. Adapted from the X328 driver, including the scratch log / pool split.
set -euo pipefail
export LEAN_NUM_THREADS=1
rev=$1
stage=${2:-shape}
[[ $rev =~ ^[0-9a-f]{40}$ ]]
[[ $stage == shape || $stage == proof ]]
archive=$PWD/../in/ORCH-X333-$rev.tar
test "$(git get-tar-commit-id < "$archive")" = "$rev"
out=$PWD/../out/X333/$stage/run-$rev
if [[ $stage == shape ]]; then
    donor=$HOME/orcd/pool/orch/out/ORCH/checkM282/run-33884030-0
    grep -qx '  PASS' "$PWD/../out/ORCH/checkM282/run-33884030-0/check.log"
else
    [[ $3 =~ ^[0-9a-f]{40}$ ]]
    donor=$PWD/../out/X333/shape/run-$3
    grep -Fq 'Build completed successfully' "$donor/QS.Data.FifthShapeHalf.log"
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

timed() {
    local log=$out/$1.log
    shift
    /usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' "$@" >"$log" 2>&1 ||
        { tail -60 "$log"; return 1; }
    tail -4 "$log"
}
targets=(QS.Lib.ConicRecurrence QS.Lib.PressureInputEqv QS.Data.FifthShapeFull QS.Data.FifthShapeHalf)
roots=(QS.Conic.four_ok QS.Conic.FullShape.check QS.Conic.HalfShape.check)
if [[ $stage == proof ]]; then
    for f in QS/Data/FifthShape{Full,Half}.lean; do cmp "$cache/$f" "$f"; done
    # Keep one worker and time each of the large reductions separately.
    targets+=(QS.Proofs.FifthSources QS.Proofs.FifthVelocity QS.Proofs.FifthFromSparse
              QS.Data.FifthInputs1 QS.Data.FifthInputs2 QS.Data.FifthEntries QS.Data.FifthActual
              QS.Data.FifthKinematics1 QS.Data.FifthKinematics2 QS.Data.FifthStencil
              QS.Data.FifthSlots1 QS.Data.FifthSlots2 QS.Data.FifthSumH QS.Data.FifthSumL
              QS.Data.FifthSumB QS.Data.FifthScalarsFull QS.Data.FifthScalarsHalf
              QS.Proofs.FifthApply QS.Data.FifthBridgeFull QS.Data.FifthBridgeHalf
              QS.Proofs.ConicFifthSlots)
    roots+=(QS.Fifth.from_shapes QS.Fifth.Arithmetic.Speed1.lower_shape
            QS.Fifth.Arithmetic.Speed2.lower_shape QS.ConicFifthSlots.proof)
fi
for t in "${targets[@]}"; do timed "$t" lake build "$t"; done
{
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${roots[@]}"
} >scratch/X333Axioms.lean
timed axioms lake lean scratch/X333Axioms.lean
for t in "${roots[@]}"; do grep -Fq "'$t'" "$out/axioms.log"; done
if grep -q sorryAx "$out/axioms.log"; then exit 1; fi
echo "X333 $stage $rev passed"
