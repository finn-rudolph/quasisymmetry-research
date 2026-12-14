#!/usr/bin/env bash
# Check the M213 proof patch against the archived project. Each restart is private.
set -euo pipefail
[[ ${1:-} =~ ^M213-[a-f0-9]{7,40}$ ]]
test -n "${SLURM_JOB_ID:-}"
input=$PWD/../in/$1
cache=$PWD/../out/ORCH/cold/run-33058341.1zOS6Eg2/lean-pressure
out=$PWD/../out/M213/full_check/run-$SLURM_JOB_ID-${SLURM_RESTART_COUNT:-0}
mkdir "$out"
echo "M213 full check $1, attempt $(basename "$out")"
cp -a "$input" "$out/src"
cd "$out/src"
# git apply without an index, outside any checkout.
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then exit 2; fi
sha256sum swarm/M213/cluster/proofs.patch
git apply --check swarm/M213/cluster/proofs.patch
git apply swarm/M213/cluster/proofs.patch
cd lean-pressure
stages=(A B Pu Pv)
if [[ -f QS/Lib/PressureQuarticStagePuN.lean ]]; then
  stages=(A B Pu{D,L,N,T} Pv{D,L,N,T})
fi
for stage in "${stages[@]}"; do
  file=QS/Lib/PressureQuarticStage$stage.lean
  grep -q 'by decide +kernel' "$file"
  sha256sum "$file"
done
for file in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$cache/$file" "$file"; done
mkdir .lake
ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages
cp -a "$cache/.lake/build" .lake/
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS="${SLURM_CPUS_PER_TASK:-8}"
lean --version
echo "Project cache 3a42ddd, $LEAN_NUM_THREADS threads, address limit (KiB) $(ulimit -v)"
run_check() {
  local log=$1 rc=0
  shift
  "$@" >"$log" 2>&1 || rc=$?
  echo "exit $rc" >>"$log"
  tail -32 "$log"
  if ((rc != 0)); then
    if [[ -e .lake/check/build.log ]]; then grep -i -A2 'error:' .lake/check/build.log | tail -25 || true; fi
    return "$rc"
  fi
}
run_check "$out/M213_full_check.log" /usr/bin/time -v ./check.sh
grep -qx '  PASS' "$out/M213_full_check.log"
run_check "$out/M213_axioms.log" lake env lean cert/M213/Axioms.lean
for name in c43_input inputIdentification; do
  grep -F "QS.PressureInput.$name" "$out/M213_axioms.log" | grep -q 'depends on axioms'
done
if grep -Eq 'sorryAx|error:' "$out/M213_axioms.log"; then exit 1; fi
echo 'Project and quartic input axiom checks passed.'
