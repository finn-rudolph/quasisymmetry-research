#!/usr/bin/env bash
# Serial jobs: every Python process uses sw's affinity, threads and 3 GB cap.
set -u
export MALLOC_ARENA_MAX=2
run_job() {
    local label=$1
    shift
    SW_TIMEOUT=3600 swarm/sw run X11 "$@" > "swarm/X11/runs/${label}.txt" 2>&1
    local result=$?
    printf '%s exit=%s %s\n' "$label" "$result" "$(date '+%H:%M:%S')"
}
run_job unit_B_fd swarm/X11/unit_chart.py swarm/X11/runs/unit_B_check.npy unit_B_fd --unit-input --check --fd
run_job face_B swarm/X11/unit_chart.py swarm/X11/runs/unit_B.npy face_B --unit-input --E-face .004 --its 15 --tr .01
run_job unit_x5 swarm/X11/unit_chart.py swarm/X5/runs/b1.npy unit_x5 --its 20 --tr .03
run_job unit_M2 swarm/X11/unit_chart.py swarm/M15/runs/cgn2_M2f.npy unit_M2 --input-rho .5 --its 20 --tr .03
run_job unit_C swarm/X11/unit_chart.py swarm/M15/runs/cgn2_Cf.npy unit_C --its 15 --tr .02
run_job unit_pin swarm/X11/unit_chart.py swarm/X5/runs/pin_a05.npy unit_pin --its 12 --tr .01
run_job new_E swarm/X11/new_branch.py freshE 12 -.3 1.2 10 .3
if test -f swarm/X11/runs/br15_freshD_N10.npy; then
    run_job prepare_D swarm/X11/prepare.py swarm/X11/runs/br15_freshD_N10.npy freshD_seed .5 1.4
    run_job unit_D swarm/X11/unit_chart.py swarm/X11/runs/freshD_seed.npy unit_D --its 15 --tr .02
fi
if test -f swarm/X11/runs/br15_freshE_N10.npy; then
    run_job prepare_E swarm/X11/prepare.py swarm/X11/runs/br15_freshE_N10.npy freshE_seed -.3 1.2
    run_job unit_E swarm/X11/unit_chart.py swarm/X11/runs/freshE_seed.npy unit_E --its 15 --tr .02
fi
printf 'all queued jobs finished\n'
