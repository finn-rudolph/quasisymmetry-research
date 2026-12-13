#!/usr/bin/env bash
# Run at repository root. Include stderr and normalize the copied script's path.
set -eu
export SW_CORES=12-15 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1
base=swarm/M183
temp=$(mktemp -d "$base/review/replay.XXXXXXXX")
trap 'rm -rf -- "$temp"' EXIT
for file in "$base"/brief/*.py "$base"/checks/*.py; do
    case "$file" in *"${1:-}"*) ;; *) continue;; esac
    script=$temp/${file##*/}
    cp "$file" "$script"
    args=()
    case "$file" in */two_circle_*) args=(300);; esac
    printf '%s %s ' "$file" "${args[*]}"
    start=$(date +%s.%N)
    swarm/sw run M183 "$script" "${args[@]}" > "$temp/out" 2>&1 || { cat "$temp/out"; exit 1; }
    awk -v start="$start" -v end="$(date +%s.%N)" 'BEGIN {printf "%.2fs ", end-start}'
    sed -e "s|^$PWD/$script:|$file:|" -e "s|^$script:|$file:|" "$temp/out" > "$temp/normalized"
    diff -u "${file%.py}.txt" "$temp/normalized" || exit 1
    echo MATCH
done
