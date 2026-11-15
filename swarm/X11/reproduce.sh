#!/usr/bin/env bash
# Run from repository root. Only X11 is written; sw controls Python/resources.
set -eu
export MALLOC_ARENA_MAX=2
SW_TIMEOUT=1800 swarm/sw run X11 swarm/X11/unit_chart.py \
  swarm/X11/runs/unit_B_fd_coefficients.txt repro_B \
  --unit-input --check --fd > swarm/X11/runs/repro_B.txt 2>&1
SW_TIMEOUT=1800 swarm/sw run X11 swarm/X11/high_precision.py \
  swarm/X11/runs/pin_curve_coefficients.txt repro_pin_mp \
  --dps 60 --refine 8 > swarm/X11/runs/repro_pin_mp.txt 2>&1
SW_TIMEOUT=1800 swarm/sw run X11 swarm/X11/high_precision.py \
  swarm/X11/runs/unit_E_new3_coefficients.txt repro_newE_mp \
  --dps 60 --refine 10 > swarm/X11/runs/repro_newE_mp.txt 2>&1
SW_TIMEOUT=900 swarm/sw run X11 swarm/X11/reflection_check.py \
  > swarm/X11/runs/repro_reflection.txt 2>&1
SW_TIMEOUT=900 swarm/sw run X11 swarm/X11/trace_audit.py \
  > swarm/X11/runs/guard_rejections.txt 2>&1
SW_TIMEOUT=1800 swarm/sw run X11 swarm/X11/summarize.py \
  > swarm/X11/runs/repro_summary.txt 2>&1
