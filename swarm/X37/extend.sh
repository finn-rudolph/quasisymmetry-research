# Last updated 2026-11-18 22:27 by X37
# Repeat only the convergence-signalling g=6 stage-11 chart under an extended solver cap.
set -eu
lane=swarm/X37
runs=$lane/runs
tag="g6_s11_chart_h_long"
SW_TIMEOUT=790 swarm/sw run X37 "$lane/probe.py" "$runs/g6_s11_chart_h.ms" --tag "$tag" --seconds 720 > "$runs/${tag}_probe.txt" 2>&1
