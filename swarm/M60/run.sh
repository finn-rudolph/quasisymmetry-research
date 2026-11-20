#!/usr/bin/env bash
# M60 runner (swarm/sw run would put M60 on another lane's cores: no swarm/.state/M60.cores).
# Cores 0-3, address space M60_MEM_GB (default 3, max 3) GB, 4 OpenMP threads, project Python, repository root and
# swarm/M60 on PYTHONPATH, timeout M60_TIMEOUT seconds (default 900).
# usage (from the repository root): swarm/M60/run.sh script.py [args]
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT" || exit 1
mem=${M60_MEM_GB:-3}; [ "$mem" -le 3 ] || mem=3
t=${M60_TIMEOUT:-900}
ulimit -v $((mem * 1024 * 1024))
export OMP_NUM_THREADS=${M60_THREADS:-4} OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg MALLOC_ARENA_MAX=2
export PYTHONPATH="$ROOT/swarm/M60:$ROOT${PYTHONPATH:+:$PYTHONPATH}"
export M60_SCR=${M60_SCR:-/tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/m60}
mkdir -p "$M60_SCR"
taskset -c 0-3 timeout "$t" "$ROOT/.venv/bin/python" "$@"
rc=$?
[ "$rc" -ne 124 ] || echo "[run.sh] stopped after ${t}s"
exit $rc
