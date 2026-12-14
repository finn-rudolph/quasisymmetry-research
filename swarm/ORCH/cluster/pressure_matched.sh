#!/usr/bin/env bash
# shell_job.sbatch M220 'swarm/ORCH/cluster/pressure_matched.sh <full git SHA>'
# Each restart reads the same archive. Reuse the cache from before the
# quartic proofs so that neither method gets its own precompiled results.
set -euo pipefail
[[ ${1:-} =~ ^[a-f0-9]{40}$ ]]
test -n "${SLURM_JOB_ID:-}"
input=$PWD/../in/M220-$1.tar
cache=$PWD/../out/ORCH/cold/run-33058341.1zOS6Eg2/lean-pressure
out=$PWD/../out/M220/matched/run-$SLURM_JOB_ID-${SLURM_RESTART_COUNT:-0}
mkdir "$out"
echo "M220 matched $1, attempt $(basename "$out")"
test "$(git get-tar-commit-id <"$input")" = "$1"
mkdir "$out/src"
tar -xf "$input" -C "$out/src"
cd "$out/src/lean-pressure"
for f in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$cache/$f" "$f"; done
mkdir .lake
ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages
cp -a "$cache/.lake/build" .lake/
export PATH="$HOME/.elan/bin:$PATH"
lean --version
echo "Cache 3a42ddd, address limit (KiB) $(ulimit -v)"
rc=0
(
  cd ..
  LEAN_NUM_THREADS=1 bash swarm/M220/bench/run_matched.sh "$out/files"
) || rc=1
summary=$out/files/summary.txt
if [[ ! -s $summary ]] || ! grep -q '^deps rc=0 ' "$summary" ||
   [[ $(grep -c ' rc=0 wall=.* error_lines=0$' "$summary") != 15 ]]; then
  echo 'At least one standalone measurement failed or was missing'
  rc=1
fi
run_check() {
  local log=$1 code=0
  shift
  "$@" >"$log" 2>&1 || code=$?
  echo "exit $code" >>"$log"
  tail -32 "$log"
  if ((code != 0)); then
    if [[ -e .lake/check/build.log ]]; then grep -i -A2 'error:' .lake/check/build.log |tail -25 || true; fi
    rc=1
  fi
}
export LEAN_NUM_THREADS=${SLURM_CPUS_PER_TASK:-8}
echo "Integrated check, $LEAN_NUM_THREADS threads"
run_check "$out/M220_full_check.log" /usr/bin/time -v ./check.sh
grep -qx '  PASS' "$out/M220_full_check.log" || rc=1
run_check "$out/M220_axioms.log" lake env lean cert/M220/Axioms.lean
for name in PressureInput.c43_input PressureInput.inputIdentification PressureQuartic.c43_identified_keys; do
  grep -F "'QS.$name' depends on axioms: [propext, Classical.choice, Quot.sound]" "$out/M220_axioms.log" >/dev/null || rc=1
done
run_check "$out/M220_route_m213.log" /usr/bin/time -v lake env lean cert/M220/RouteM213.lean
grep -F "M213Replay.c43_identified' depends on axioms: [propext, Classical.choice, Quot.sound]" "$out/M220_route_m213.log" >/dev/null || rc=1
if grep -q 'sorryAx' "$out/M220_axioms.log" "$out/M220_route_m213.log"; then rc=1; fi
if ((rc == 0)); then echo "Matched measurements, project check and both routes passed."; fi
exit "$rc"
