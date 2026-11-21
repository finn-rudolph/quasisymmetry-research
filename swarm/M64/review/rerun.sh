#!/bin/bash
# Run from the root of a `git archive` copy of swarm/M64, swarm/M31/qexp.py, swarm/M43/cluster and qslib (paths are relative to this script).
# M64 referee: rerun the lane's scripts from git HEAD on a scratch copy (cores 12-15, 3 GB virtual memory).
cd "$(dirname "$0")"
R=$PWD
PY=/home/d92/Code/mhd/.venv/bin/python
export PYTHONPATH="$R/swarm/M64:$R"
export MALLOC_ARENA_MAX=2
ulimit -v $((3 * 1024 * 1024))
run() {  # name, args...
  local name=$1; shift
  local t0=$(date +%s.%N)
  taskset -c 12-15 timeout 1800 "$PY" "$@" > out/$name.txt 2>&1
  local rc=$?
  local t1=$(date +%s.%N)
  printf '%s %-28s rc=%d  %.1fs\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$name" $rc "$(echo "$t1 - $t0" | bc)" >> out/timings.txt
}
run syz_d4 swarm/M64/syz.py 4 1
run dict_L10 swarm/M64/dict.py 10
run dict2_L10 swarm/M64/dict2.py 10
run u6_L10 swarm/M64/u6.py 10
run piv18_L10 swarm/M64/piv18.py 10
run piv18_table swarm/M64/piv18_table.py
run strata_s0_L9 swarm/M64/strata.py 9 sym sym 0 1,-2,0 nr2
run strata_h0_L9 swarm/M64/strata.py 9 0 sym sym 0,-2,3/2
run e0_s0_L8 swarm/M64/e0.py
run strata_s0_line-24_L9 swarm/M64/strata.py 9 sym '*-24' 0 1,0,0 nr2
M64_N2ZERO=1 run strata_iib16_L9 swarm/M64/strata.py 9 sym '*-16' 0 1,0,0 s1v
run dict_L11 swarm/M64/dict.py 11
run dict2_L11 swarm/M64/dict2.py 11
echo ALLDONE >> out/timings.txt
