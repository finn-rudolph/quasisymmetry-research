#!/usr/bin/env bash
# Last updated 2026-11-26 16:53 by the prior-art check X43 (Claude Opus 5.5)
# X43 first test, part A: stratum (n) of the one-prime route on the PLANE (M83's (n1): the 23 chart-N rows on nr2 = 0,
# h0, g0 unknowns, guard zg h0 g0 (8h0 + g0) - 1), unweighted M83's run was unfinished at 4.2 GB after 19 min.
# Variants of swarm/X43/scratch/n1_wt.ms (gen43.py n1 ... --w a2v=2,a3v=4,nr3=2, sha256 35a4b9d9...): scale k (the
# unknowns' weights x k) and guard weight g, msolve -g 1 -l 44 -m 300, 2 threads, 900 s cap, 3 GB. A [1] is a CLAIM
# mod 65521 (Kummer substitution is sound for [1], fact 7ec0b7a5).
set -u
S=swarm/X43/scratch/n1p; mkdir -p $S
one() { # k g
  local k=$1 g=$2 dst=$S/n1_k$1_g$2.ms w=""
  [ $k = 2 ] && w="a2v=2,a3v=2,s1v=2,nr3=2,"
  swarm/sw run X43 swarm/M104/prof104.py swarm/X43/scratch/n1_wt.ms --par h0,g0 --rekummer $dst --w "${w}zg=$g" 2>&1 | grep -v '^\[sw\]' | grep -v rekummer
  sha256sum $dst | cut -c1-16
  SW_TIMEOUT=960 SW_MEM_GB=3 swarm/sw run X43 swarm/X43/prior/run43.py $dst n1plane_k${k}_g$g --mode g1 --linalg 44 --pairs 300 --threads 2 --timeout 900 2>&1 | grep RUN43
}
echo "== n1plane43.sh $(date)"
one 2 8
one 2 4
one 1 4
one 1 1
echo "== done $(date)"
