#!/usr/bin/env bash
# The previous private X315 build is a read-only donor for this follow-up.
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
repo=$PWD
here=$repo/swarm/X315/cluster
old=2df7ddd7e6916ed4586db056f5026955ad5a0a98
rev=8ba1846b9b0d9fc16695928aaf64f0a3793fc61f
if [[ ${1:-} == --small ]]; then
    export LEAN_NUM_THREADS=1
    mkdir -p lean-pressure/scratch/X315
    dir=$(mktemp -d "$repo/lean-pressure/scratch/X315/weights.XXXXXX")
    swarm/sw run X315 "$here/weights.py" "$old" "$rev" "$dir/results" --small
    printf 'module\nimport QS\n#print axioms Nat.add_comm\n' >"$dir/Small.lean"
    flock swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X315 lake --no-build build +QS:leanArts
    flock swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X315 lake lean "$dir/Small.lean" >"$dir/axioms.log"
    swarm/sw run X315 "$here/check.py" axioms "$dir/Small.lean" "$dir/axioms.log"
    exit 0
fi
root=$repo/../out/X315
prior=$root/build/run-$old
donor=$prior/project/lean-pressure
grep -Fqx "X315 build $old passed." "$root/build/slurm-33815017.out"
test "$(cat "$prior/ready")" = "$old"
grep -Fqx '17 axiom reports checked' "$prior/logs/axioms-final.txt"
src=$repo/../in/ORCH-X315-$rev.tar
test "$(git get-tar-commit-id < "$src")" = "$rev"
dir=$root/weights/run-$rev
mkdir -p "$dir/logs"
exec 9>"$dir/build.lock"
flock -n 9
pkg=$dir/project/lean-pressure
logs=$dir/logs
echo "X315 $rev from 33815017, job $SLURM_JOB_ID"
if ! test -s "$dir/ready"; then
    mkdir -p "$dir/project"
    tar -xf "$src" -C "$dir/project" lean-pressure
    for f in lakefile.toml lean-toolchain lake-manifest.json; do cmp "$donor/$f" "$pkg/$f"; done
    mkdir -p "$pkg/.lake"
    if ! test -e "$pkg/.lake/packages"; then ln -s "$HOME/lean/mathlib_base/.lake/packages" "$pkg/.lake/packages"; fi
    cp -a "$donor/.lake/build" "$pkg/.lake/"
    test -s "$pkg/.lake/build/lib/lean/QS/Data/TransverseEndForceN.olean"
    echo "$rev" > "$dir/ready"
fi
test "$(cat "$dir/ready")" = "$rev"
export LEAN_NUM_THREADS=12
measure() {
    local tag=$1
    shift
    echo "$(date -Is) $tag $*"
    /usr/bin/time -f "$tag wall %e s, user %U s, system %S s, largest process RSS %M KiB" \
        -a -o "$logs/times.txt" "$@" > "$logs/$tag.log" 2>&1 ||
        { tail -30 "$logs/$tag.log"; exit 3; }
    tail -1 "$logs/times.txt"
    tail -2 "$logs/$tag.log"
}
cd "$pkg"
lean --version
measure weights lake build QS.Proofs.TransverseEndFastGlobal QS.Proofs.TransverseInvTests
grep -E 'Built QS.Data.TransverseEndForce' "$logs/weights.log" || true
measure consumers lake build QS.Proofs.TransverseKernelRigidity QS.Proofs.PressureRigidity \
    QS.Proofs.TransverseKernelRigidity_witness QS.Proofs.ParticularAlgebraicity_witness \
    QS.Tests.RankOneInterfaces QS.Tests.RankSliceInterfaces QS.Tests.OneCircleWitness QS.Tests.ParticularInterfaces
mkdir -p scratch
cp "$here/X315Proofs.txt" scratch/X315Proofs.lean
measure axioms lake lean scratch/X315Proofs.lean
python3 -B "$here/check.py" axioms scratch/X315Proofs.lean "$logs/axioms.log" | tee "$logs/axioms.txt"
grep -Fqx '23 axiom reports checked' "$logs/axioms.txt"
tar czf "$dir/checks.tgz" -C "$dir" logs
echo "X315 weights Lake $rev passed."
cd "$repo"
python3 -Bu "$here/weights.py" "$donor" "$pkg" "$dir/results"
tar czf "$dir/weights.tgz" -C "$dir" results
sha256sum "$dir/weights.tgz"
echo "X315 weights pairs $rev passed."
