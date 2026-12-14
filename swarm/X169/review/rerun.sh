#!/usr/bin/env bash
set -euo pipefail
export SW_THREADS=1 SW_CORES=0-3 SW_MEM_GB=1 PYTHONDONTWRITEBYTECODE=1
d=swarm/X169
work=$(mktemp -d "$d"/review/tmp.XXXXXXXX)
trap 'rm -rf "$work"' EXIT
cp "$d"/*.py "$d"/rev_sdp{,23}.txt "$work"/
for n in cable_jet collapse_check circle ellipse qa_check barrier mixed mixed_cert cubic_check cubic_cert rev_bounds rev23 rev_cert axis_zero signed signed_cert bounds_check free_cert; do
    args=()
    if [[ $n == signed_cert ]]; then args=(120); fi
    printf '%s ' "$n"
    begin=$(date +%s%3N)
    swarm/sw run X169 "$work/$n.py" "${args[@]}" > "$work/$n.out"
    cmp "$work/$n.out" "$d/$n.txt"
    echo "OK identical $(( $(date +%s%3N) - begin )) ms"
done
