#!/usr/bin/env bash
# X64 referee: record the c = d sub-branch analysis and the control-point check of the constant-curvature branch.
# Usage: bash swarm/X64/review/run_curv_records.sh LANE_COPY   (from the repository root)
L="$1"
OUT=swarm/X64/review
{
  echo "=== constants: seed-64 (the lane's random point)"
  SW_CORES=0-7 SW_MEM_GB=1 PYTHONPATH=$OUT swarm/sw run X64 $OUT/curv_cd_branch.py "$L"
  echo "=== constants: M126 control"
  SW_CORES=0-7 SW_MEM_GB=1 PYTHONPATH=$OUT swarm/sw run X64 $OUT/curv_cd_branch.py "$L" --control
  SW_CORES=0-7 SW_MEM_GB=1 swarm/sw run X64 $OUT/cd_points.py
} > $OUT/curv_cd_branch.txt 2>&1
SW_CORES=0-7 SW_MEM_GB=2 swarm/sw run X64 $OUT/curv_general.py "$L" --control --fix-t 1 --fix-e 50996 --K 4 --run \
  --threads 2 > $OUT/curv_control_point.txt 2>&1
