#!/usr/bin/env bash
# X330/jets profile with X333's checked fourth shape in the three
# degree-four columns. Based on X328's jac.sh. Donors are read-only.
set -euo pipefail
export LEAN_NUM_THREADS=1
shape=de4a00aaaa6611915270560f4f8eeb2d5f844288
jets=5f15a65e5211dc6430936917f55671ed630a6fcf
if [[ $1 == --small ]]; then
    src=lean-pressure
    out=$src/scratch
    mkdir -p "$out"
    git show "$shape:lean-pressure/QS/Data/FifthShapeHalf.lean" >"$out/X330Shape.lean"
    run=(swarm/sw lean-pressure X330)
    dest=$out/X330Shared.lean
else
    test "$1" = "$jets"
    donor=$PWD/../out/X330/jets/run-$jets
    grep -Fq 'Build completed successfully' "$donor/X330-QS.Data.HalfSpeedLowerJets.log"
    src=$donor/project/lean-pressure
    out=$PWD/../out/X330/shared
    mkdir -p "$out/.lake" "$out/scratch"
    archive=$PWD/../in/ORCH-X333-$shape.tar
    test "$(git get-tar-commit-id < "$archive")" = "$shape"
    tar -xOf "$archive" lean-pressure/QS/Data/FifthShapeHalf.lean >"$out/X330Shape.lean"
    cp "$src"/{lean-toolchain,lakefile.toml,lake-manifest.json} "$out/"
    if [[ ! -L $out/.lake/packages ]]; then ln -s "$src/.lake/packages" "$out/.lake/packages"; fi
    cd "$out"
    export PATH="$HOME/.elan/bin:$PATH"
    export LEAN_PATH="$src/.lake/build/lib/lean${LEAN_PATH:+:$LEAN_PATH}"
    run=()
    dest=$out/scratch/X330Shared.lean
fi

columns=$src/QS/Data/HalfSpeedLowerJets.lean
echo "2030bec3308a41b231e739dd8ae191b56563308baf73ac80492ea9247125820e  $columns" | sha256sum -c -
echo "2af4b750448ef462473c95737f80dca75e258bf390168260d8a0f3862702c69d  $out/X330Shape.lean" | sha256sum -c -
{
    sed '/^@\[expose\]/,$d' "$columns"
    # The table equality was already checked in job 33932251. Time just
    # the columns, counting the cost of the literal table in this file.
    sed -n '/^@\[expose\]/,/^def displacement/p' "$out/X330Shape.lean"
    printf 'end\nend QS.Conic.HalfShape\nend\n'
    if [[ $1 == --small ]]; then
        sed -n '/^@\[expose\]/,/^  decide +kernel/p' "$columns"
        printf 'end\nend QS.HalfSpeed\n'
        echo '#check QS.Conic.HalfShape.displacement'
    else
        sed -n '/^@\[expose\]/,$p' "$columns" | sed 's/(four \.half)/HalfShape.displacement/g'
        echo '#print axioms QS.HalfSpeed.checks3'
        echo '#print axioms QS.HalfSpeed.checks4'
    fi
    echo '#print axioms QS.HalfSpeed.checks2'
} >"$dest"
if [[ $1 != --small ]]; then test "$(grep -c 'HalfShape.displacement' "$dest")" = 3; fi
/usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' \
    "${run[@]}" lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false --profile scratch/X330Shared.lean \
    >"$out/X330-shared.log" 2>&1 || { tail -60 "$out/X330-shared.log"; exit 1; }
grep -F 'depends on axioms' "$out/X330-shared.log"
tail -10 "$out/X330-shared.log"
if grep -q sorryAx "$out/X330-shared.log"; then exit 1; fi
echo "X330 shared $1 passed"
