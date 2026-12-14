#!/usr/bin/env bash
# Run a single M209 comparison on a compute node via shell_job.sbatch.
# Arguments: name of the prepared input under ../in, request, variant, label.
set -euo pipefail
[[ $# == 4 && $1 =~ ^M209-[a-f0-9]+$ && $2 =~ ^[a-z0-9]+$ && $3 =~ ^(split|coarse|mono|fast)$ && $4 =~ ^[a-zA-Z0-9_]+$ ]]
tree=$PWD/../in/$1
out=$PWD/../out/M209/$2
test -n "${SLURM_JOB_ID:-}"
test -x "$tree/swarm/M209/bench/run_variant.sh"
label=$4-${SLURM_JOB_ID}-${SLURM_RESTART_COUNT:-0}
dest=$out/$label
mkdir -p "$dest"
# Keep simultaneous measurements on the same host from competing with each other.
exec 8>"$out/lock-$(hostname)"
flock -w 2850 8
cd "$tree"
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=2
test "$(ulimit -v)" = unlimited
echo "Measuring $3 in $label at $(date -Is), mem ${SLURM_MEM_PER_NODE:-unknown} MiB, no address-space limit"
(cd lean-pressure && lean --version)
swarm/M209/bench/run_variant.sh "$3" "$dest"
log=$dest/summary_$3.txt
test -s "$log"
if grep -Ev ' rc=0 .* error_lines=0$' "$log"; then exit 1; fi
echo 'Every measured file passed.'
