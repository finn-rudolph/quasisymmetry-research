#!/usr/bin/env bash
# X337. Use the completed X334 joint build in place, under its existing lock.
set -euo pipefail

rev=$1
export LEAN_NUM_THREADS=1
if [[ $rev == --small ]]; then
    export SW_MEM_GB=4
    run=(swarm/sw lean-pressure X337)
    project=$PWD/lean-pressure
    out=$project/scratch
    mkdir -p "$out"
    targets=(QS.Statements.PressureP5Rigidity)
    extra=(QS.Statements.DefiniteCircle)
    roots=(QS.PressureP5Rigidity QS.DefiniteCircle)
else
    [[ $rev =~ ^[0-9a-f]{40}$ ]]
    pool=$HOME/orcd/pool/orch
    archive=$pool/in/ORCH-X337-$rev.tar
    test "$(git get-tar-commit-id < "$archive")" = "$rev"
    cache=$pool/out/X334/merge1
    project=$cache/project/lean-pressure
    exec 9>"$cache/lock"
    flock -n 9 || { echo 'X334 project busy'; exit 3; }
    for m in CubicFirstConic PressureRigidity Rigidity; do
        test -s "$project/.lake/build/lib/lean/QS/Proofs/$m.olean"
    done
    for m in Data/{FifthSlots1,FifthSlots2,HalfSpeedLowerJets,FullSpeedLowerJets} \
             Proofs/{PressureP5Assembly,DefiniteCircleAssembly}; do
        test -s "$project/.lake/build/lib/lean/QS/$m.olean" || echo "Not cached: QS/$m"
    done
    out=$pool/out/X337/top
    mkdir -p "$out/tmp" "$project/scratch"
    export PATH="$HOME/.elan/bin:$PATH" TMPDIR=$out/tmp
    tar -xf "$archive" -C "$cache/project"
    cd "$project"
    run=()
    names=(PressureRigidity Rigidity Rigidity_witness AngularRigidity_witness_resonant
        AngularRigidity_witness_varying ForceFreeProfile_witness)
    targets=("${names[@]/#/QS.Proofs.}")
    # Imports of these proofs in the six targets are private.
    extra=(QS.Proofs.PressureP5Rigidity QS.Proofs.DefiniteCircle)
    names+=(PressureP5Rigidity DefiniteCircle)
    roots=("${names[@]/#/QS.}")
    roots=("${roots[@]/%/.proof}")
fi

log=$out/X337-$rev-${SLURM_JOB_ID:-local}-${SLURM_RESTART_COUNT:-0}
echo "X337 $rev, lake build ${targets[*]}"
/usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' "${run[@]}" lake build "${targets[@]}" \
    >"$log.build" 2>&1 || { tail -80 "$log.build"; exit 1; }
grep -E 'Built QS\.|Build completed|^wall ' "$log.build" || true
{
    echo module
    printf 'import %s\n' "${targets[@]}" "${extra[@]}"
    printf '#print axioms %s\n' "${roots[@]}"
} >"$project/scratch/X337Axioms.lean"
/usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' "${run[@]}" lake lean scratch/X337Axioms.lean \
    >"$log.axioms" 2>&1 || { tail -60 "$log.axioms"; exit 1; }
cat "$log.axioms"
for t in "${roots[@]}"; do
    grep -Fxq "'$t' depends on axioms: [propext, Classical.choice, Quot.sound]" "$log.axioms" ||
        { echo "Check the axiom report for $t"; exit 1; }
done
echo "X337 $rev passed"
