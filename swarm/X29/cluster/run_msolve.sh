#!/usr/bin/env bash
# No scheduler submission or network. Run from repository root.
set -euo pipefail
tag=${1:?usage: run_msolve.sh INPUT_TAG [OUTPUT_TAG]}
output_tag=${2:-$tag}
[[ $tag =~ ^[A-Za-z0-9_-]+$ && $output_tag =~ ^[A-Za-z0-9_-]+$ ]] || exit 2
base=swarm/X29/cluster
seconds=${X29_CLUSTER_SECONDS:-10800}
threads=${X29_CLUSTER_THREADS:-4}
cores=${X29_CLUSTER_CORES:-0-5}
[[ $seconds =~ ^[0-9]+$ && $threads =~ ^[0-9]+$ ]] || exit 2
((seconds>=1 && seconds<=10800 && threads>=1 && threads<=4)) || exit 2
if [[ ${X29_CLUSTER_EXTERNAL_ALLOCATION:-0} != 1 ]]; then
  # Mandatory local default. High-memory use must be an externally
  # authorized cluster allocation and inherited limit, never local.
  ulimit -v 4194304
fi
ulimit -c 0
export OMP_NUM_THREADS=$threads OPENBLAS_NUM_THREADS=$threads MKL_NUM_THREADS=$threads
mkdir -p "$base/results"
sha256sum -c "$base/inputs/$tag.sha256"
mapfile -t input_parts < "$base/inputs/$tag.parts.list"
for part in "${input_parts[@]}"; do
  [[ $part == swarm/X29/cluster/inputs/* && $part != *..* ]] || exit 2
done
cc -O2 -std=c11 -Wall -Wextra "$base/msolve_memfd.c" -o "$base/msolve_memfd"
set +e
taskset -c "$cores" timeout --signal=TERM --kill-after=30s "$seconds" \
  "$base/msolve_memfd" "$base/results/$output_tag" "$threads" "${input_parts[@]}"
rc=$?
set -e
printf '%s\n' "$rc" > "$base/results/$output_tag.wrapper_exit.txt"
exit "$rc"
