#!/usr/bin/env bash
# Compare the same checks after truncating just the Jacobian in beforeFree.
# No write or Lake invocation in the donor project.
set -euo pipefail
export LEAN_NUM_THREADS=1
if [[ $1 == --small ]]; then
    src=lean-pressure
    out=$src/scratch
    run=(swarm/sw lean-pressure X328)
else
    rev=ba5dd32077dde673e253b46e90917dd1897f7812
    test "$1" = "$rev"
    donor=$PWD/../out/X328/jets/run-$rev
    grep -Fq 'Build completed successfully' "$donor/X328-QS.Data.ThirdSpeedLowerJets.log"
    src=$donor/project/lean-pressure
    out=$PWD/../out/X328/jac
    mkdir -p "$out/.lake" "$out/scratch"
    cp "$src"/{lean-toolchain,lakefile.toml,lake-manifest.json} "$out/"
    if [[ ! -L $out/.lake/packages ]]; then ln -s "$src/.lake/packages" "$out/.lake/packages"; fi
    cd "$out"
    export PATH="$HOME/.elan/bin:$PATH"
    export LEAN_PATH="$src/.lake/build/lib/lean${LEAN_PATH:+:$LEAN_PATH}"
    run=()
fi
shape=$src/QS/Lib/PressureInputShape.lean
jets=$src/QS/Data/ThirdSpeedLowerJets.lean
if [[ $1 == --small ]]; then
    # The corresponding two changes to the general definition and its proof.
    sed -e 's/(jacO n I Z)/(jacO (max 1 (m - 1)) I Z)/' \
        -e 's/rep_jac hI (RepT.mono hZ/rep_jac (hI.mono (k := max 1 (m - 1)) (by omega) (by omega)) (RepT.mono hZ/' \
        "$shape" >"$out/X328Tight.lean"
    echo '#print axioms QS.PressureInput.rep_bf' >>"$out/X328Tight.lean"
    "${run[@]}" lake lean scratch/X328Tight.lean
    dest=$out/X328Jac.lean
else
    dest=$out/scratch/X328Jac.lean
fi
{
    sed '/^\/-- .* times Q2/,$d' "$jets"
    sed -n '/^def bfO /,/^$/{
        s/def bfO /def bfShort /
        s/(jacO n I Z)/(jacO (max 1 (m - 1)) I Z)/
        p
    }' "$shape"
    sed -n '/^def step /,/^def four /{
        s/bfO m/bfShort m/
        s/\<step\>/shortStep/g
        s/\<two\>/shortTwo/g
        s/\<three\>/shortThree/g
        s/\<four\>/shortFour/g
        p
    }' "$src/QS/Lib/ConicRecurrence.lean"
    if [[ $1 == --small ]]; then
        sed -n '/^\/-- .* times Q2/,/^  decide +kernel/p' "$jets"
        printf 'end\nend QS.ThirdSpeed\n'
    else
        sed -n '/^\/-- .* times Q2/,$p' "$jets"
    fi | sed 's/(two \.third)/(shortTwo .third)/g; s/(three \.third)/(shortThree .third)/g; s/(four \.third)/(shortFour .third)/g'
} >"$dest"
grep -q '(jacO (max 1 (m - 1)) I Z)' "$dest"
/usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' \
    "${run[@]}" lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false --profile scratch/X328Jac.lean \
    2>&1 | tee "$out/X328-jac.log"
echo "X328 jac $1 passed"
