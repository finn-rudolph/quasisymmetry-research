#!/usr/bin/env bash
# X336. Reuse the int-end build only through a private pool copy.
set -euo pipefail
rev=$1
export SW_MEM_GB=4
if [[ $rev == --small ]]; then
    export LEAN_NUM_THREADS=1
    out=$PWD/lean-pressure/scratch
    mkdir -p "$out"
    run=(swarm/sw lean-pressure X336)
    targets=(QS.Statements.{PressureP5Rigidity_witness,ConicFifthSlots,FullSpeedTest}
             QS.Proofs.{PressureP6Pi,QuarticExampleHelix,QuarticExampleInputs,ClockQuadraticExampleInputs,ClockLinearExampleInputs,QuarticRigidityFifth})
    roots=(QS.QuarticExample.helical QS.Pressure.P6.pi QS.ClockQuadraticExample.Parameters.p5
           QS.QuarticExample.Lower.input_ok QS.Quartic.Ellipse.fifth_ok)
else
    [[ $rev =~ ^[0-9a-f]{40}$ ]]
    pool=$HOME/orcd/pool/orch
    archive=$pool/in/ORCH-X336-$rev.tar
    test "$(git get-tar-commit-id < "$archive")" = "$rev"
    donor=$pool/out/ORCH/int-end/project/lean-pressure
    root=$pool/out/X336/witness
    out=$root/run-$rev-${SLURM_JOB_ID:-local}-${SLURM_RESTART_COUNT:-0}
    mkdir -p "$out" "$root/tmp" "$root/project/lean-pressure/.lake"
    exec 9>"$root/lock"
    flock -n 9 || { echo 'X336 project busy'; exit 3; }
    export PATH="$HOME/.elan/bin:$PATH" TMPDIR=$root/tmp LEAN_NUM_THREADS=3
    tar -xf "$archive" -C "$root/project"
    cd "$root/project/lean-pressure"
    for f in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$donor/$f" "$f"; done
    if [[ ! -d .lake/build ]]; then
        mkdir -p .lake/incoming
        cp -a "$donor/.lake/build" .lake/incoming/
        mv .lake/incoming/build .lake/build
    fi
    if [[ ! -L .lake/packages ]]; then ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages; fi
    mkdir -p scratch
    run=()
    targets=(QS.Proofs.{PressureP5Rigidity_witness,IndependentClockDimension_witness,IndependentClockExclusion_witness}
             QS.Proofs.{QuarticExampleLower,QuarticRigidityFifth,PressureP6Rigidity_witness})
    roots=(QS.{PressureP5Rigidity_witness,IndependentClockDimension_witness,IndependentClockExclusion_witness}.proof
           QS.QuarticExample.Lower.lower QS.Quartic.Ellipse.fifth_ok QS.PressureP6Rigidity_witness.proof)
fi
timed() {
    local log=$out/X336-$1.log
    shift
    /usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' "${run[@]}" "$@" >"$log" 2>&1 ||
        { tail -100 "$log"; return 1; }
    grep -E 'Built QS\.|Build completed|^wall |warning:|depends on axioms' "$log" || true
}
echo "X336 $rev"
timed build lake build "${targets[@]}"
{
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${roots[@]}"
} > "$out/X336Axioms.lean"
if [[ $rev != --small ]]; then cp "$out/X336Axioms.lean" scratch/; fi
timed axioms lake lean scratch/X336Axioms.lean
for t in "${roots[@]}"; do grep -Fq "'$t' depends on axioms" "$out/X336-axioms.log"; done
if grep -q sorryAx "$out/X336-axioms.log"; then exit 1; fi
if [[ $rev == --small ]]; then bash swarm/X336/cluster/probe.sh; fi
echo "X336 $rev passed"
