#!/usr/bin/env bash
set -u
export MALLOC_ARENA_MAX=2
run_job() {
    local label=$1
    shift
    SW_TIMEOUT=3600 swarm/sw run X11 "$@" > "swarm/X11/runs/${label}.txt" 2>&1
    printf '%s exit=%s %s\n' "$label" "$?" "$(date '+%H:%M:%S')"
}
run_job mp_pin swarm/X11/high_precision.py swarm/X11/runs/unit_pin_coefficients.txt pin_refined --refine 8
run_job tight_pin swarm/X11/unit_chart.py swarm/X11/runs/pin_refined.npy tight_pin --unit-input --its 15 --tr .002 --tol 1e-14 --accept-tol 3e-13
run_job mp_face_B swarm/X11/high_precision.py swarm/X11/runs/face_B_coefficients.txt face_B_refined --refine 8
run_job face_B_finer swarm/X11/unit_chart.py swarm/X11/runs/face_B.npy face_B_finer --unit-input --E-face .004 --k-min .0003 --condition-min 1e-12 --strain-min .001 --its 20 --tr .005
run_job unit_M2_more swarm/X11/unit_chart.py swarm/X11/runs/unit_M2.npy unit_M2_more --unit-input --its 30 --tr .1 --tr-max .5 --predict-correction
run_job unit_x5_more swarm/X11/unit_chart.py swarm/X11/runs/unit_x5.npy unit_x5_more --unit-input --its 20 --tr .1 --tr-max .5 --predict-correction
run_job unit_C_more swarm/X11/unit_chart.py swarm/X11/runs/unit_C.npy unit_C_more --unit-input --its 25 --tr .2 --tr-max .5 --predict-correction
run_job structured_D swarm/X11/structured_seed.py swarm/X11/runs/br15_freshD_N9.npy freshD .5 1.4 --seconds 600
if test -f swarm/X11/runs/freshD_unitN10.npy; then
    run_job unit_D_new swarm/X11/unit_chart.py swarm/X11/runs/freshD_unitN10.npy unit_D_new --unit-input --its 20 --tr .02
fi
if test -f swarm/X11/runs/br15_freshE_N9.npy && ! test -f swarm/X11/runs/br15_freshE_N10.npy; then
    run_job structured_E swarm/X11/structured_seed.py swarm/X11/runs/br15_freshE_N9.npy freshE -.3 1.2 --seconds 600
    if test -f swarm/X11/runs/freshE_unitN10.npy; then
        run_job unit_E_new swarm/X11/unit_chart.py swarm/X11/runs/freshE_unitN10.npy unit_E_new --unit-input --its 20 --tr .02
    fi
fi
run_job summary swarm/X11/summarize.py
printf 'all followup jobs finished\n'
