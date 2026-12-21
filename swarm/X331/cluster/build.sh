#!/usr/bin/env bash
# X331, following X328's cached driver. Work only in a private copy.
set -euo pipefail
export LEAN_NUM_THREADS=1 SW_MEM_GB=4
targets=(QS.Proofs.PressureP5Early QS.Proofs.PressureP6Pi QS.Proofs.DefiniteCircleAssembly)
roots=(QS.PressureP5Rigidity.{exclude_full,particularThroughTwo} QS.Pressure.P6.pi
       QS.DefiniteCircle.{of_physical_rows,of_companions})
if [[ $1 == --small ]]; then
    out=$PWD/lean-pressure/scratch
    mkdir -p "$out"
    run=(swarm/sw lean-pressure X331)
else
    rev=$1
    [[ $rev =~ ^[0-9a-f]{40}$ ]]
    archive=$PWD/../in/ORCH-X331-$rev.tar
    test "$(git get-tar-commit-id < "$archive")" = "$rev"
    out=$PWD/../out/X331/assembly/run-$rev
    donor=$HOME/orcd/pool/orch/out/ORCH/checkM282/run-33884030-0/project/lean-pressure
    grep -qx '  PASS' "$PWD/../out/ORCH/checkM282/run-33884030-0/check.log"
    mkdir -p "$out/project"
    tar -xf "$archive" -C "$out/project"
    cd "$out/project/lean-pressure"
    for f in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$donor/$f" "$f"; done
    mkdir -p .lake scratch
    if [[ ! -L .lake/packages ]]; then ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages; fi
    if [[ ! -d .lake/build ]]; then cp -a "$donor/.lake/build" .lake/; fi
    export PATH="$HOME/.elan/bin:$PATH"
    run=()
    targets+=(QS.Proofs.PressureP5Assembly QS.Proofs.DefiniteCircle)
    roots+=(QS.PressureP5Rigidity.{of_particularThroughTwo,of_companions} QS.DefiniteCircle.proof)
fi
timed() {
    local log=$out/X331-$1.log
    shift
    /usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' "${run[@]}" "$@" >"$log" 2>&1 ||
        { tail -100 "$log"; return 1; }
    tail -16 "$log"
}
timed build lake build "${targets[@]}"
{
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${roots[@]}"
} >"$out/X331Axioms.lean"
if [[ $1 != --small ]]; then cp "$out/X331Axioms.lean" scratch/; fi
timed axioms lake lean scratch/X331Axioms.lean
for t in "${roots[@]}"; do grep -Fq "'$t'" "$out/X331-axioms.log"; done
if grep -q sorryAx "$out/X331-axioms.log"; then exit 1; fi
echo "X331 $1 passed"
