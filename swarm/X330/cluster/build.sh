#!/usr/bin/env bash
# The verified project supplies the build cache. Never build in the donor.
set -euo pipefail
export LEAN_NUM_THREADS=1
stage=${2:-jets}
[[ $stage == jets || $stage == proof ]]
jets=5f15a65e5211dc6430936917f55671ed630a6fcf
if [[ $1 == --small ]]; then
    # Run inside the workstation lane with a one-column scratch target.
    out=$PWD/lean-pressure/scratch
    mkdir -p "$out"
    sed '/^\/-- .* times Q3/,$d' lean-pressure/QS/Data/HalfSpeedLowerJets.lean >"$out/X330two.lean"
    printf 'end\nend QS.HalfSpeed\n' >>"$out/X330two.lean"
    run=(swarm/sw lean-pressure X330)
    targets=(QS.Lib.ConicColumns)
    roots=(QS.Conic.column_zero)
    if [[ $stage == proof ]]; then
        targets+=(QS.Lib.ConicFifth QS.Proofs.HalfSpeedTestChain)
        roots+=(QS.Conic.Row.zero QS.Conic.Orbit.fifth_unique QS.Conic.eval_fifthPoly
                QS.HalfSpeed.half_B_excluded)
    fi
else
    rev=$1
    [[ $rev =~ ^[0-9a-f]{40}$ ]]
    archive=$PWD/../in/ORCH-X330-$rev.tar
    test "$(git get-tar-commit-id < "$archive")" = "$rev"
    out=$PWD/../out/X330/$stage/run-$rev
    if [[ $stage == jets ]]; then
        donor=$HOME/orcd/pool/orch/out/ORCH/checkM282/run-33884030-0
        grep -qx '  PASS' "$PWD/../out/ORCH/checkM282/run-33884030-0/check.log"
    else
        donor=$PWD/../out/X330/jets/run-$jets
        grep -Fq 'Build completed successfully' "$donor/X330-QS.Data.HalfSpeedLowerJets.log"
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
    targets=(QS.Lib.ConicColumns QS.Data.HalfSpeedLowerJets)
    roots=(QS.Conic.column_zero QS.HalfSpeed.checks{2,3,4})
    if [[ $stage == proof ]]; then
        cmp "$cache/QS/Data/HalfSpeedLowerJets.lean" QS/Data/HalfSpeedLowerJets.lean
        targets+=(QS.Lib.ConicFifth QS.Proofs.HalfSpeedTestChain
                 QS.Data.HalfSpeedPivots QS.Proofs.HalfSpeedTest)
        roots+=(QS.Conic.Row.zero QS.Conic.Orbit.fifth_unique QS.Conic.eval_fifthPoly
                QS.HalfSpeed.half_B_excluded QS.HalfSpeed.Breg_check QS.HalfSpeedTest_of)
    fi
fi
timed() {
    local log=$out/X330-$1.log
    shift
    /usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' "${run[@]}" "$@" >"$log" 2>&1 ||
        { tail -60 "$log"; return 1; }
    tail -8 "$log"
}
for t in "${targets[@]}"; do timed "$t" lake build "$t"; done
if [[ $1 == --small ]]; then
    timed small lake lean scratch/X330two.lean
else
    data=HalfSpeedLowerJets
    if [[ $stage == proof ]]; then data=HalfSpeedPivots; fi
    timed profile lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false --profile "QS/Data/$data.lean"
fi
{
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${roots[@]}"
} >"$out/X330Axioms.lean"
if [[ $1 != --small ]]; then cp "$out/X330Axioms.lean" scratch/; fi
timed axioms lake lean scratch/X330Axioms.lean
for t in "${roots[@]}"; do grep -Fq "'$t'" "$out/X330-axioms.log"; done
if grep -q sorryAx "$out/X330-axioms.log"; then exit 1; fi
if [[ $stage == proof && $1 != --small ]]; then
    # 19π is supplied by another lane. The implication above must be closed.
    cat >scratch/X330Inherited.lean <<'END'
module
import QS.Proofs.ConicFifthSlots
import QS.Proofs.HalfSpeedTest
#print axioms QS.ConicFifthSlots.proof
#print axioms QS.HalfSpeedTest.proof
END
    timed inherited lake lean scratch/X330Inherited.lean
    grep -Fq "'QS.ConicFifthSlots.proof'" "$out/X330-inherited.log"
    grep -Fq "'QS.HalfSpeedTest.proof'" "$out/X330-inherited.log"
fi
echo "X330 $1 passed"
