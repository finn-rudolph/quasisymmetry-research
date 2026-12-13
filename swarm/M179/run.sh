#!/usr/bin/env bash
# Run a Python script like `swarm/sw run M179` would, with system python3 and the pure-Python flint stand-in
# (the sandbox of this session hides .venv's interpreter). Cores 8-11, 2 GB address space, timeout $SW_TIMEOUT (900 s).
# Usage from the repository root: swarm/M179/run.sh swarm/M179/script.py [args]
cd "$(dirname "$0")/../.." || exit 1
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export PYTHONPATH="swarm/M179/shim:swarm/M179${PYTHONPATH:+:$PYTHONPATH}"
exec taskset -c 8-11 timeout "${SW_TIMEOUT:-900}" bash -c 'ulimit -v $((${SW_MEM_GB:-2} * 1024 * 1024)); exec python3 "$@"' _ "$@"
