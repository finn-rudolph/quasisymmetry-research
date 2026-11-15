#!/usr/bin/env bash
set -u
export MALLOC_ARENA_MAX=2
run_job() {
    local label=$1
    shift
    SW_TIMEOUT=1800 swarm/sw run X11 "$@" > "swarm/X11/runs/${label}.txt" 2>&1
    printf '%s exit=%s %s\n' "$label" "$?" "$(date '+%H:%M:%S')"
}
run_job structured_D_retry swarm/X11/structured_seed.py swarm/X11/runs/br15_freshD_N9_coefficients.txt freshD .5 1.4 --seconds 600
if test -f swarm/X11/runs/freshD_unitN10.npy; then
    run_job unit_D_new swarm/X11/unit_chart.py swarm/X11/runs/freshD_unitN10_coefficients.txt unit_D_new --unit-input --its 20 --tr .02
fi
run_job structured_E_retry swarm/X11/structured_seed.py swarm/X11/runs/br15_freshE_N9_coefficients.txt freshE -.3 1.2 --seconds 600
if test -f swarm/X11/runs/freshE_unitN10.npy; then
    run_job unit_E_new swarm/X11/unit_chart.py swarm/X11/runs/freshE_unitN10_coefficients.txt unit_E_new --unit-input --its 20 --tr .02
fi
run_job summary swarm/X11/summarize.py
