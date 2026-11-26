#!/usr/bin/env bash
# Last updated 2026-11-26 16:55 by the prior-art check X43 (Claude Opus 5.5)
# X43 first test, attribution and plane-unit runs (see PRIOR_ART.md Sec. 4). Run from the repository root.
set -u
S=swarm/X43/scratch; mkdir -p $S/attr
r() { # input tag timeout mode extra...
  local inp=$1 tag=$2 to=$3; shift 3
  SW_TIMEOUT=$((to + 60)) SW_MEM_GB=3 swarm/sw run X43 swarm/X43/prior/run43.py $inp $tag --threads 2 --timeout $to "$@" 2>&1 | grep RUN43
}
echo "== queue2 $(date)"
# (n1) attribution: M83's own input (zg first, no unknown weights) and the same rows in X43's order, both -g 1 -l 44 -m 300
cp swarm/M83/scratch/n1_plane_65521.ms $S/attr/n1_m83order.ms
r $S/attr/n1_m83order.ms n1_m83order_g1l44 300 --mode g1 --linalg 44 --pairs 300
cp $S/n1_x1g1.ms $S/attr/n1_x43order_now.ms
r $S/attr/n1_x43order_now.ms n1_x43order_now_g1l44 300 --mode g1 --linalg 44 --pairs 300
# the wt-weighted input in M83's mode (-g 2, exact linear algebra)
cp $S/n1p/n1_k1_g1.ms $S/attr/n1_wt_g2.ms
r $S/attr/n1_wt_g2.ms n1_wt_g2exact 300 --mode g2
echo "== done $(date)"
