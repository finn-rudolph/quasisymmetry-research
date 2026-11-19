# Last updated 2026-11-18 21:43 by X37
set -eu
lane=swarm/X37
runs=$lane/runs
case "$1" in
    common)
        SW_TIMEOUT=180 swarm/sw run X37 "$lane/derived.py" "$runs/g6_chart_h.ms" "$runs/g6_common.ms" match > "$runs/g6_common_gen.txt" 2>&1
        tag=g6_common
        ;;
    unappended)
        tag=diag_m27_65521_L10_ni2
        ;;
    independent)
        SW_TIMEOUT=480 swarm/sw run X37 "$lane/independent.py" > "$runs/independent.txt" 2>&1
        exit
        ;;
    *) echo "Unknown group $1" >&2; exit 2 ;;
esac
SW_TIMEOUT=240 swarm/sw run X37 "$lane/probe.py" "$runs/$tag.ms" > "$runs/${tag}_probe.txt" 2>&1
