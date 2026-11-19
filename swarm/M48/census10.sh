#!/usr/bin/env bash
# M48: plane census (h, s) in F_p^2 on the symbolic core, half plane s = 1..(p-1)/2 (the core is invariant under
# (h, s, g1, k3v1) -> -(h, s, g1, k3v1)), every h in F_p^*, g1 over the closure (guard g1).
# Last updated 2026-11-19 05:10 by M48 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M48/census10.sh "<primes>" [stage=10] [workers=2]
# Builds cache/core<stage>_sym_p<p>.out if missing; appends rows to runs/plane_core<stage>_sym_p<p>.txt (resumable);
# one PLANE summary line per prime to runs/census<stage>_planes.txt
primes=${1:-"101"}; L=${2:-10}; W=${3:-2}
for p in $primes; do
  tag=core${L}_sym_p${p}
  [ -f swarm/M48/cache/$tag.out ] || SW_TIMEOUT=900 swarm/sw run M48 swarm/M48/core.py --stage $L --prime $p --tag $tag 2>&1 | grep '^CORE' | cut -c1-200
  SW_TIMEOUT=7200 swarm/sw run M48 swarm/M48/census_plane.py --core $tag --srange 1:$(( (p - 1) / 2 )) --workers $W 2>&1 \
    | grep -E '^(ROW|PLANE)' | tee -a swarm/M48/runs/census${L}_planes.txt | cut -c1-300
done
