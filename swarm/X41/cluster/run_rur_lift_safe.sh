# Last updated 2026-11-22 21:30 by X41 (Codex)
#!/usr/bin/env bash
# Recovery wrapper only; original submitted driver is preserved.
set -euo pipefail
export MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export PYTHONINTMAXSTRDIGITS=0
resume=rur_newton_p65521_k64.json.gz
if test -f swarm/X41/runs/rur_newton_p65521_k512.json.gz; then
    resume=rur_newton_p65521_k512.json.gz
fi
python -B swarm/X41/rur_newton.py --prime 65521 --precision 1024 --resume "$resume" --rss-limit-kb 0 > swarm/X41/runs/rur_newton_p65521_k1024_recovery.txt 2>&1
python -B swarm/X41/rur_reconstruct.py --prime 65521 --precision 1024 > swarm/X41/runs/rur_reconstruct_p65521_k1024_recovery.txt 2>&1
python -B swarm/X41/rur_derivative_reconstruct.py --prime 65521 --precision 1024 > swarm/X41/runs/rur_derivative_reconstruct_p65521_k1024_recovery.txt 2>&1
