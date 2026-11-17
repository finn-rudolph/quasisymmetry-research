#!/usr/bin/env bash
# M32 gx5: small-prime test "the stage-<st> fibre over a general axis-type second jet has no F_p-rational point"
# usage: gx5_run.sh "P,T,u11,u12,u21" <stage> p1 p2 ...     (from the repository root; output appended to runs/gx5.txt)
jet=$1; st=$2; shift 2
tag=$(echo "$jet" | sed 's/,/_/g; s/-/m/g')
for p in "$@"; do
  SW_MEM_GB=2 SW_TIMEOUT=900 swarm/sw run M32 swarm/M32/gx1_export.py "axis:$jet" $p A63 > /dev/null 2>&1
  red=$(SW_MEM_GB=2 swarm/sw run M32 swarm/M32/gx2_reduce.py core_axis_${tag}_p${p}_A63 $st 2>&1 | grep "^left")
  f=swarm/M32/runs/core_axis_${tag}_p${p}_A63_red${st}.ms
  vars=$(head -1 $f)
  v1=$(echo $vars | tr ',' '\n' | tail -1); v2=$(echo $vars | tr ',' '\n' | tail -2 | head -1)
  echo "jet ($jet) stage $st p=$p: $red" >> swarm/M32/runs/gx5.txt
  # the driver spawns msolve, which must not run under ulimit -v: plain shell, pinned to this lane's cores
  GX5_TMP=${GX5_TMP:-/tmp} PYTHONDONTWRITEBYTECODE=1 taskset -c 6-9 timeout 3000 .venv/bin/python swarm/M32/gx5_fp_points.py $f $v1 $v2 30 >> swarm/M32/runs/gx5.txt 2>&1
  rm -f swarm/M32/runs/core_axis_${tag}_p${p}_A63*.xz swarm/M32/runs/core_axis_${tag}_p${p}_A63_red${st}.sing
done
