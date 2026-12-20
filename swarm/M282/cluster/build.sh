#!/usr/bin/env bash
# M282: private incremental Lake build of 45's final module QS.Proofs.Rigidity and of the
# consumers of 41's proof whose helpers M282 changed (43, 44), from the verified 33707756 build.
# Nothing in the donor project is written. Usage from the repository root:
#   bash swarm/M282/cluster/build.sh            (cluster, conda env qs)
#   bash swarm/M282/cluster/build.sh --small    (workstation rehearsal: no import of 41's proof)
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
repo=$PWD
rev=c6a979c91354583f151735a9d809247683884605
small=0
if [[ ${1:-} == --small ]]; then
    small=1
    dir=$(mktemp -d "$repo/lean-pressure/scratch/M282-small.XXXXXX")
    pkg=$repo/lean-pressure
    run_lean() { swarm/sw lean-pressure M282 "$@"; }
else
    root=$repo/../out/ORCH/checkX261
    grep -Fqx 'Integrated check X261 621db2ed122a3fef67b5cd575a0cc8147b8bd3c6 passed.' "$root/slurm-33707756.out"
    grep -qx '  PASS' "$root/run-33707756-0/check.log"
    cache=$root/run-33707756-0/project/lean-pressure
    src=$repo/../in/ORCH-M282-$rev.tar
    test "$(git get-tar-commit-id < "$src")" = "$rev"
    dir=$repo/../out/M282/build/run-$rev
    # Stable private copy across restarts. Lake validates the traces on every invocation.
    mkdir -p "$dir"
    exec 9>"$dir/build.lock"
    flock -n 9
    pkg=$dir/project/lean-pressure
    if ! test -s "$dir/ready"; then
        mkdir -p "$dir/project"
        tar -xf "$src" -C "$dir/project" lean-pressure
        for f in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$cache/$f" "$pkg/$f"; done
        mkdir -p "$pkg/.lake"
        if ! test -e "$pkg/.lake/packages"; then ln -s "$HOME/lean/mathlib_base/.lake/packages" "$pkg/.lake/packages"; fi
        cp -a "$cache/.lake/build" "$pkg/.lake/"
        test -s "$pkg/.lake/build/lib/lean/QS/Proofs/AngularRigidity.olean"
        echo "$rev" > "$dir/ready"
    fi
    test "$(cat "$dir/ready")" = "$rev"
    export LEAN_NUM_THREADS=${SLURM_CPUS_PER_TASK:-8}
    cd "$pkg"
    run_lean() { "$@"; }
    echo "M282 $rev from 33707756, job ${SLURM_JOB_ID:-none}, threads $LEAN_NUM_THREADS"
    lean --version
fi
mkdir -p "$dir/logs" "$pkg/scratch"
logs=$dir/logs
timing='wall %e s, user %U s, system %S s, largest process RSS %M KiB'
function measure {
    local tag=$1
    shift
    echo "$(date -Is) $tag $*"
    if ((small)); then
        run_lean "$@" >"$logs/$tag.log" 2>&1 || { tail -30 "$logs/$tag.log"; exit 3; }
    else
        /usr/bin/time -f "$tag $timing" -a -o "$logs/times.txt" "$@" >"$logs/$tag.log" 2>&1 ||
            { tail -30 "$logs/$tag.log"; exit 3; }
        tail -1 "$logs/times.txt"
    fi
    tail -2 "$logs/$tag.log"
}
# 1. The changed helpers and the bridge modules: no import of 41's proof.
measure helpers lake build QS.Proofs.PreferredAtlas QS.Proofs.PreferredHelicity \
    QS.Proofs.ProfileForceFreeAssembly
measure bridges lake build QS.Proofs.RigidityAssembly QS.Proofs.QuasisymmetricMarking \
    QS.Proofs.QuasisymmetricMarking_witness
roots=(PreferredHelicity QuasisymmetricMarking QuasisymmetricMarking_witness)
extra=(QS.Rigidity_of QS.QuasisymmetricMarking_of QS.ProfileForceFree.of_charts
    QS.ProfileForceFree.of_rotation)
imports=(PreferredHelicity QuasisymmetricMarking QuasisymmetricMarking_witness RigidityAssembly
    ProfileForceFreeAssembly)
if ((! small)); then
    # 2. Consumers of 41's proof: 43 and 44 (changed helpers), then the final module of 45.
    measure consumers lake build QS.Proofs.ForceFreeProfile QS.Proofs.PressureRigidity
    measure final lake build QS.Proofs.Rigidity
    roots+=(ForceFreeProfile PressureRigidity AngularRigidity Rigidity)
    imports+=(ForceFreeProfile PressureRigidity AngularRigidity Rigidity)
fi
ax=$pkg/scratch/M282Axioms.lean
{
    echo module
    printf 'import QS.Proofs.%s\n' "${imports[@]}"
    printf '#print axioms QS.%s.proof\n' "${roots[@]}"
    printf '#print axioms %s\n' "${extra[@]}"
} >"$ax"
measure axioms lake lean "${ax#"$pkg/"}"
cp "$ax" "$logs/"
grep "depends on axioms" "$logs/axioms.log" | tee "$logs/axioms.txt"
# Every root but the sorry-dependent ones has exactly the three standard axioms.
std='[propext, Classical.choice, Quot.sound]'
for name in QS.PreferredHelicity.proof QS.QuasisymmetricMarking_witness.proof QS.Rigidity_of \
    QS.QuasisymmetricMarking_of QS.ProfileForceFree.of_charts QS.ProfileForceFree.of_rotation; do
    grep -Fqx "'$name' depends on axioms: $std" "$logs/axioms.txt" || { echo "FAIL $name"; exit 1; }
done
if ((! small)); then
    for name in QS.ForceFreeProfile.proof QS.PressureRigidity.proof QS.AngularRigidity.proof; do
        grep -Fqx "'$name' depends on axioms: $std" "$logs/axioms.txt" || { echo "FAIL $name"; exit 1; }
    done
    # 45 itself: sorryAx is inherited from the open bridges B1-B4 only.
    grep -Fqx "'QS.Rigidity.proof' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]" \
        "$logs/axioms.txt" || { echo "FAIL QS.Rigidity.proof"; exit 1; }
fi
tar czf "$dir/checks.tgz" -C "$dir" logs
echo "M282 build $rev passed."
