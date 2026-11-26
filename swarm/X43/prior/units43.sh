#!/usr/bin/env bash
# Last updated 2026-11-26 16:53 by the prior-art check X43 (Claude Opus 5.5)
# X43 first test, part B: M83's and M85's (T1f) family inputs on the line g0 = 6 (t a ring variable; J_{k+1} =
# I + theta^(k+1) + (zg g(t) - 1), the degrevlex basis with t a variable that work/t1cert.py computes first), with the
# guard zg weighted (Kummer zg -> zg^g, prof104.py --rekummer, read-only use). msolve -g 2 (reduced basis, as
# t1cert.py), 2 threads, default linear algebra. Run from the repository root; output: one RUN43 line per run in
# swarm/X43/scratch/units/results43.jsonl and on stdout.
set -u
S=swarm/X43/scratch/units; mkdir -p $S
M83=swarm/M83/scratch; M85=swarm/M85/scratch
one() { # tag src guardweight timeout
  local tag=$1 src=$2 g=$3 to=$4 dst=$S/$1_g$3.ms
  swarm/sw run X43 swarm/M104/prof104.py $src --par t --rekummer $dst --w zg=$g 2>&1 | grep -v '^\[sw\]' | grep -v rekummer
  sha256sum $dst | cut -c1-16
  SW_TIMEOUT=$((to + 60)) SW_MEM_GB=3 swarm/sw run X43 swarm/X43/prior/run43.py $dst ${tag}_g$g --mode g2 --threads 2 --timeout $to 2>&1 | grep RUN43
}
echo "== units43.sh $(date)"
one a3vwt $M83/t1cert_g6_65521_a3vwt_k1.ms 1 300
one a3vwt $M83/t1cert_g6_65521_a3vwt_k1.ms 4 300
one a3vwt $M83/t1cert_g6_65521_a3vwt_k1.ms 8 300
one Bn $M83/t1cert_g6_65521_Bn_k1.ms 1 400
one Bn $M83/t1cert_g6_65521_Bn_k1.ms 4 400
one X2 $M83/t1cert_g6_65521_X2_k1.ms 4 600
one rtP $M85/t1cert_g6_65521_rtP_k1_4a7ada.ms 1 500
one rtP $M85/t1cert_g6_65521_rtP_k1_4a7ada.ms 4 500
one nr2wt4 $M83/t1cert_g6_65521_nr2wt_k4.ms 4 600
one nr2wt4 $M83/t1cert_g6_65521_nr2wt_k4.ms 1 600
echo "== done $(date)"
