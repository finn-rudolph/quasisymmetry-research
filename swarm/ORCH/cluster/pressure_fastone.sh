#!/usr/bin/env bash
# M209/fastone shares the .olean imports of the previous 32 GiB build.
set -euo pipefail
[[ ${1:-} =~ ^M209-[a-f0-9]{7,40}$ && ${2:-} =~ ^fastone_(16|32|32r)$ ]]
test -n "${SLURM_JOB_ID:-}"
cmpout=$PWD/../out/M209/fastcmp
base=$(cat "$cmpout/current")
[[ $base =~ ^build-[0-9]+-[0-9]+$ ]]
test -f "$cmpout/$base/lean-pressure/.lake/build/lib/lean/QS/Lib/PressureFastKey.olean"
if [[ ! -L $cmpout/currentBuild ]]; then
  ln -s "$base/lean-pressure" "$cmpout/currentBuild"
fi
[[ $(readlink "$cmpout/currentBuild") == "$base/lean-pressure" ]]
dest=$PWD/../out/M209/fastone/$2-$SLURM_JOB_ID-${SLURM_RESTART_COUNT:-0}
cd "../in/$1"
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=2
test "$(ulimit -v)" = unlimited
(cd lean-pressure && lean --version)
swarm/M209/bench/run_variant.sh fastone "$dest"
log=$dest/summary_fastone.txt
test "$(wc -l <"$log")" = 1
grep -q ' rc=0 .* error_lines=0$' "$log"
echo 'One-stage check passed.'
