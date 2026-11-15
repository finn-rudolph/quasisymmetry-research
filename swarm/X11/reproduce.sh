#!/usr/bin/env bash
# Run from repository root. Only X11 is written; sw controls Python/resources.
set -eu
export MALLOC_ARENA_MAX=2
SW_TIMEOUT=1800 swarm/sw run X11 swarm/X11/unit_chart.py \
  swarm/X11/runs/face_B_finer_coefficients.txt repro_B \
  --unit-input --E-face .004 --k-min .0003 --condition-min 1e-12 \
  --strain-min .001 --check --fd > swarm/X11/runs/repro_B.txt 2>&1
SW_TIMEOUT=1800 swarm/sw run X11 swarm/X11/high_precision.py \
  swarm/X11/runs/pin_curve_coefficients.txt repro_pin_mp \
  --dps 60 --refine 8 > swarm/X11/runs/repro_pin_mp.txt 2>&1
SW_TIMEOUT=1800 swarm/sw run X11 swarm/X11/summarize.py \
  > swarm/X11/runs/repro_summary.txt 2>&1
