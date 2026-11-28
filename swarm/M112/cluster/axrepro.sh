#!/usr/bin/env bash
# M112/AXREPRO: reproduce the astra-AX experiment's certificates with its final code (copies in swarm/M112/astra/,
# sha256 in swarm/M112/astra/SHA256SUMS.txt). Run from the repository root:  bash swarm/M112/cluster/axrepro.sh
# Needs: python3 >= 3.10 (standard library only for the experiment's scripts), Singular on PATH, a C compiler with
# OpenMP and FLINT >= 3 + GMP headers and libraries (the scripts compile rank_check.c and parameter_rank.c with
# `cc -O2 -pipe [-fopenmp] SRC -lflint -lgmp`; under conda set CPATH, LIBRARY_PATH and LD_LIBRARY_PATH to
# $CONDA_PREFIX/include and $CONDA_PREFIX/lib). Exit status 0 only if every step succeeds.
set -u
cd "$(git rev-parse --show-toplevel)" || exit 3
echo "commit $(git rev-parse HEAD)"
(cd swarm/M112/astra && sha256sum -c SHA256SUMS.txt) || { echo "copies differ from SHA256SUMS.txt"; exit 3; }
fail=0
timer=(); [ -x /usr/bin/time ] && timer=(/usr/bin/time -f "[time] %e s wall, %M KB peak")
step() {
  echo "=== $* ($(date '+%F %T'))"
  "${timer[@]}" "$@" || { echo "[FAILED] $*"; fail=1; }
}
step python3 swarm/M112/astra/generic.py ii-a
step python3 swarm/M112/astra/generic.py i
step python3 swarm/M112/astra/verify.py points
step env PYTHONPATH=. python3 swarm/M112/review/run_symII.py swarm/M112/review/symII.sing 7200
echo "=== done ($(date '+%F %T')), failures: $fail"
[ "$fail" -eq 0 ] || exit 3
