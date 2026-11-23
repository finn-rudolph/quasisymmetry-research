# Last updated 2026-11-22 20:48 by X41 (Codex)
#!/usr/bin/env bash
# Cluster-only driver; run from repository root. Local Python uses swarm/sw.
set -euo pipefail
export MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python -B swarm/X41/rur_newton.py --prime 65521 --precision 1024 --resume rur_newton_p65521_k64.json.gz --rss-limit-kb 0 > swarm/X41/runs/rur_newton_p65521_k1024_cluster.txt 2>&1
python -B swarm/X41/rur_reconstruct.py --prime 65521 --precision 1024 > swarm/X41/runs/rur_reconstruct_p65521_k1024_cluster.txt 2>&1
