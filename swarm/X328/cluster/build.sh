#!/usr/bin/env bash
# The verified project supplies the build cache. Never build in the donor.
set -euo pipefail
export LEAN_NUM_THREADS=1
stage=${2:-jets}
[[ $stage == jets || $stage == proof ]]
jets=ba5dd32077dde673e253b46e90917dd1897f7812
if [[ $1 == --small ]]; then
    # Run inside the workstation lane with a one-column scratch target.
    out=$PWD/lean-pressure/scratch
    mkdir -p "$out"
    sed '/^\/-- .* times Q3/,$d' lean-pressure/QS/Data/ThirdSpeedLowerJets.lean >"$out/X328two.lean"
    printf 'end\nend QS.ThirdSpeed\n' >>"$out/X328two.lean"
    run=(swarm/sw lean-pressure X328)
    targets=(QS.Lib.ConicColumns)
    roots=(QS.Conic.column_zero)
    if [[ $stage == proof ]]; then
        targets+=(QS.Lib.ConicSlots QS.Proofs.ThirdSpeedExclusionChain)
        roots+=(QS.Conic.Row.zero QS.ThirdSpeed.third_excluded)
    fi
else
    rev=$1
    [[ $rev =~ ^[0-9a-f]{40}$ ]]
    archive=$PWD/../in/ORCH-X328-$rev.tar
    test "$(git get-tar-commit-id < "$archive")" = "$rev"
    out=$PWD/../out/X328/$stage/run-$rev
    if [[ $stage == jets ]]; then
        donor=$HOME/orcd/pool/orch/out/ORCH/checkM282/run-33884030-0
        grep -qx '  PASS' "$PWD/../out/ORCH/checkM282/run-33884030-0/check.log"
    else
        donor=$PWD/../out/X328/jets/run-$jets
        grep -Fq 'Build completed successfully' "$donor/X328-QS.Data.ThirdSpeedLowerJets.log"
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
    targets=(QS.Lib.ConicColumns QS.Data.ThirdSpeedLowerJets)
    roots=(QS.Conic.column_zero QS.ThirdSpeed.checks{2,3,4})
    if [[ $stage == proof ]]; then
        cmp "$cache/QS/Data/ThirdSpeedLowerJets.lean" QS/Data/ThirdSpeedLowerJets.lean
        targets+=(QS.Lib.ConicSlots QS.Proofs.ThirdSpeedExclusionChain
                 QS.Data.ThirdSpeedPivots QS.Proofs.ThirdSpeedExclusion)
        roots+=(QS.Conic.Row.zero QS.ThirdSpeed.third_excluded QS.ThirdSpeed.rawS_check
                QS.ThirdSpeedExclusion.proof)
    fi
fi
timed() {
    local log=$out/X328-$1.log
    shift
    /usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' "${run[@]}" "$@" >"$log" 2>&1 ||
        { tail -60 "$log"; return 1; }
    tail -8 "$log"
}
for t in "${targets[@]}"; do timed "$t" lake build "$t"; done
if [[ $1 == --small ]]; then
    timed small lake lean scratch/X328two.lean
else
    data=ThirdSpeedLowerJets
    if [[ $stage == proof ]]; then data=ThirdSpeedPivots; fi
    timed profile lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false --profile "QS/Data/$data.lean"
fi
{
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${roots[@]}"
} >"$out/X328Axioms.lean"
if [[ $1 != --small ]]; then cp "$out/X328Axioms.lean" scratch/; fi
timed axioms lake lean scratch/X328Axioms.lean
for t in "${roots[@]}"; do grep -Fq "'$t'" "$out/X328-axioms.log"; done
if grep -q sorryAx "$out/X328-axioms.log"; then exit 1; fi
echo "X328 $1 passed"
