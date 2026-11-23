#!/bin/bash
# M82 prior-art check: as run.sh, but the memory cap is a cgroup limit on RESIDENT memory (systemd user scope,
# MemoryMax=MEM_GB, no swap) instead of ulimit -v: the stage-11 core build failed twice under ulimit -v 3 / 6 GB
# with FLINT "Unable to allocate memory" at 0.8 / 1.3 GB RSS (address space, not resident memory, ran out).
# usage: [MEM_GB=3] [T=3600] swarm/M82/prior/run_cg.sh script.py args...
ROOT=/home/d92/Code/mhd
mem=${MEM_GB:-3}; t=${T:-3600}
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4 NUMEXPR_NUM_THREADS=4 MALLOC_ARENA_MAX=2
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$ROOT"
export M82_SCR=${M82_SCR:-/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad/m82}
exec systemd-run --user --scope --quiet -p MemoryMax=${mem}G -p MemorySwapMax=0 \
  taskset -c 4-7 timeout "$t" "$ROOT/.venv/bin/python" "$@"
