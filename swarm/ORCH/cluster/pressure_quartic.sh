#!/usr/bin/env bash
# M213 stages. The input tree is a git archive. Keep each attempt separate.
set -euo pipefail
[[ ${1:-} =~ ^M213-[a-f0-9]{7,40}$ && ${2:-} =~ ^[a-z0-9]+$ ]]
test -n "${SLURM_JOB_ID:-}"
input=$PWD/../in/$1
base=$PWD/../out/ORCH/cold/run-33058341.1zOS6Eg2/lean-pressure
out=$PWD/../out/M213/$2/run-$SLURM_JOB_ID-${SLURM_RESTART_COUNT:-0}
mkdir -p "$out"
cmp "$base/lean-toolchain" "$input/lean-pressure/lean-toolchain"
cmp "$base/lake-manifest.json" "$input/lean-pressure/lake-manifest.json"
cmp "$base/lakefile.toml" "$input/lean-pressure/lakefile.toml"
cp -a "$input/lean-pressure" "$out/project"
cd "$out/project"
mkdir .lake
ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages
cp -a "$base/.lake/build" .lake/
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=1
echo "Input $1, private project, cache 3a42ddd, address limit (KiB) $(ulimit -v)"
lean --version
if ! /usr/bin/time -v lake build QS.Lib.PressureQuarticChecks >"$out/build.log" 2>&1; then
  tail -60 "$out/build.log"; exit 1
fi
tail -25 "$out/build.log"
stages=(StageA StageB StagePu StagePv)
pids=()
for stage in "${stages[@]}"; do
  log=$out/M213_$stage.log
  (set +e; /usr/bin/time -v lake env lean "cert/M213/$stage.lean" >"$log" 2>&1
   rc=$?; echo "exit $rc" >>"$log"; exit "$rc") &
  pids+=("$!")
done
failed=0
for i in "${!stages[@]}"; do
  wait "${pids[i]}" || failed=1
  log=$out/M213_${stages[i]}.log
  echo "Result for ${stages[i]}"
  tail -35 "$log"
  if grep -q 'error:' "$log" || ! grep -q '^exit 0$' "$log"; then failed=1; fi
done
exit "$failed"
