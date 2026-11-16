#!/usr/bin/env bash
# No scheduler submission or network. Run from repository root.
set -euo pipefail
tag=${1:?usage: run_msolve.sh INPUT_TAG [OUTPUT_TAG]}
output_tag=${2:-$tag}
[[ $tag =~ ^[A-Za-z0-9_-]+$ && $output_tag =~ ^[A-Za-z0-9_-]+$ ]] || exit 2
base=swarm/X29/cluster
mkdir -p "$base/results" "$base/tmp"
# Preserve any prior result instead of accidentally mixing old answer chunks
# with a shorter new answer. A fresh output tag is required for every run.
if compgen -G "$base/results/$output_tag.*" > /dev/null; then
  printf 'Output tag already exists: %s\n' "$output_tag" >&2
  exit 2
fi
driver_pid=
finish() {
  local exit_status=$?
  trap - EXIT
  trap '' TERM INT
  if [[ -n $driver_pid ]]; then
    # GNU timeout forwards TERM and applies its --kill-after grace period.
    kill -TERM "$driver_pid" 2>/dev/null || true
    wait "$driver_pid" 2>/dev/null || true
  fi
  printf '%s\n' "$exit_status" > "$base/results/$output_tag.wrapper_exit.txt"
  exit "$exit_status"
}
trap finish EXIT
trap 'exit 143' TERM
trap 'exit 130' INT
seconds=${X29_CLUSTER_SECONDS:-10800}
threads=${X29_CLUSTER_THREADS:-4}
cores=${X29_CLUSTER_CORES:-0-5}
[[ $seconds =~ ^[0-9]+$ && $threads =~ ^[0-9]+$ ]] || exit 2
((seconds>=1 && seconds<=10800 && threads>=1 && threads<=4)) || exit 2
if [[ ${X29_CLUSTER_EXTERNAL_ALLOCATION:-0} != 1 ]]; then
  # Mandatory local default. High-memory use must be an externally
  # authorized cluster allocation and inherited limit, never local.
  ulimit -v 4194304
  [[ $cores == 0-5 ]] || exit 2
fi
ulimit -c 0
export OMP_NUM_THREADS=$threads OPENBLAS_NUM_THREADS=$threads MKL_NUM_THREADS=$threads
export TMPDIR="$PWD/$base/tmp"
sha256sum -c "$base/inputs/$tag.sha256"
mapfile -t input_parts < "$base/inputs/$tag.parts.list"
for part in "${input_parts[@]}"; do
  [[ $part == swarm/X29/cluster/inputs/* && $part != *..* ]] || exit 2
done
cc -O2 -std=c11 -Wall -Wextra "$base/msolve_memfd.c" -o "$base/msolve_memfd"
set +e
taskset -c "$cores" timeout --signal=TERM --kill-after=30s "$seconds" \
  "$base/msolve_memfd" "$base/results/$output_tag" "$threads" "${input_parts[@]}" &
driver_pid=$!
wait "$driver_pid"
rc=$?
driver_pid=
set -e
exit "$rc"
