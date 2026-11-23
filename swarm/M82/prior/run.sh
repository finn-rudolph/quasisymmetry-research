#!/bin/bash
# M82 prior-art check: run a project Python script on cores 4-7 under the lane limits of swarm/sw run
# (address space MEM_GB GB, default 3; OMP threads 4; timeout T s, default 3600). Run from the repository root.
# usage: [MEM_GB=3] [T=3600] swarm/M82/prior/run.sh script.py args...
ROOT=/home/d92/Code/mhd
mem=${MEM_GB:-3}; t=${T:-3600}
ulimit -v $((mem * 1024 * 1024))
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4 NUMEXPR_NUM_THREADS=4
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$ROOT"
export M82_SCR=${M82_SCR:-/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad/m82}
exec taskset -c 4-7 timeout "$t" "$ROOT/.venv/bin/python" "$@"
