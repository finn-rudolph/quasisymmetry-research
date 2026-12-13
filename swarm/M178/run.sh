#!/usr/bin/env bash
# Stand-in for `swarm/sw run M178 ...` inside a sandbox that hides the .venv interpreter (it links into ~/.local).
# Same caps as sw run: cores 4-7, address-space cap, timeout; system python3 (numpy, scipy) plus the venv's pure-Python
# mpmath through a symlink in $TMPDIR. Usage from the repository root:  swarm/M178/run.sh script.py [args]
# Under the project .venv the same files run with `swarm/sw run M178 script.py` (or `-m pytest -q swarm/M178`).
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT" || exit 1
EXT="${TMPDIR:-/tmp}/m178_pyext"
mkdir -p "$EXT"
[ -e "$EXT/mpmath" ] || ln -s "$ROOT/.venv/lib/python3.12/site-packages/mpmath" "$EXT/mpmath"
ulimit -v $(( ${SW_MEM_GB:-1} * 2 * 1024 * 1024 ))   # address space; resident stays below SW_MEM_GB
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$ROOT/swarm/M178:$ROOT:$EXT"
exec taskset -c 4-7 timeout "${SW_TIMEOUT:-900}" python3 "$@"
