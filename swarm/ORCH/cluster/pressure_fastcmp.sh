#!/usr/bin/env bash
# M209/fastcmp on one host. same32 prepares the imports for later single runs.
set -euo pipefail
[[ ${1:-} =~ ^M209-[a-f0-9]{7,40}$ && ${2:-} =~ ^(same32|split|fast)$ ]]
test -n "${SLURM_JOB_ID:-}"
input=$PWD/../in/$1
base=$PWD/../out/ORCH/cold/run-33058341.1zOS6Eg2/lean-pressure
out=$PWD/../out/M209/fastcmp
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=2
test "$(ulimit -v)" = unlimited
label=$2_${SLURM_MEM_PER_NODE}M
suffix=$SLURM_JOB_ID-${SLURM_RESTART_COUNT:-0}
echo "Source $1, $label in $suffix at $(date -Is), no address-space limit"
if [[ $2 == same32 ]]; then
  tree=$out/build-$suffix
  mkdir "$tree"
  cp -a "$input/." "$tree/"
  cd "$tree/lean-pressure"
  cmp "$base/lean-toolchain" lean-toolchain
  cmp "$base/lake-manifest.json" lake-manifest.json
  cmp "$base/lakefile.toml" lakefile.toml
  mkdir .lake
  ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages
  cp -a "$base/.lake/build" .lake/
  lean --version
  if ! /usr/bin/time -v lake build QS.Lib.PressureFastRow3 QS.Lib.PressureInputRow3 >"$out/setup_$suffix.log" 2>&1; then
    tail -55 "$out/setup_$suffix.log"; exit 1
  fi
  tail -25 "$out/setup_$suffix.log"
  cd "$tree"
  printf '%s\n' "build-$suffix" >"$out/current"
  targets=(fast split coarse mono data fastdata)
  rounds=(1 2)
else
  cd "$out/$(cat "$out/current")"
  targets=("$2")
  rounds=(1)
fi
declare -A sizes=([fast]=5 [split]=10 [coarse]=4 [mono]=1 [data]=3 [fastdata]=1)
failed=0
for pass in "${rounds[@]}"; do
  dest=$out/${label}_r$pass-$suffix
  for v in "${targets[@]}"; do
    echo "Checking $v in $(basename "$dest") at $(date -Is)"
    swarm/M209/bench/run_variant.sh "$v" "$dest"
    log="$dest/summary_$v.txt"
    [[ $(wc -l <"$log") == "${sizes[$v]}" ]] || failed=1
    if grep -Ev ' rc=0 .* error_lines=0$' "$log"; then failed=1; fi
  done
done
exit "$failed"
