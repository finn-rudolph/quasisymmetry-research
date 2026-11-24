#!/usr/bin/env bash
# Last updated 2026-11-24 10:17 by M83 (Claude Fable 5.2)
# M83 (extension): the local part of the computations that finish the line g0 = 6 (the cluster part: cluster/README.md).
# Sequential; every step writes its own log in runs/. Run from the repository root.
R=swarm/M83/runs
J() { swarm/sw run M83 swarm/M83/work/jobrun.py "$@" 2>&1 | grep -v "^\[sw\] \(appended\|read\|bulletin\)" ; }
step() { echo "-- $1 $(date '+%H:%M:%S')"; }
case ${1:-all} in
 quick|all)
  step "corner certificates"
  ( SW_TIMEOUT=900 J cert 65521 utT 1 2 600 "U"; SW_TIMEOUT=900 J cert 65521 rtT 1 2 600 "Z"; SW_TIMEOUT=900 J cert 65521 vtT 1 2 600 "W" ) > $R/cert_corners_65521.txt 2>&1
  step "corner emptiness"
  ( echo "== corner.py, line mode, p = 65521: triple corners of Z2, Z3, ZN; Z3 with W = 0; $(date)"
    for u in Z2 Z3 ZN; do SW_TIMEOUT=900 J corner 65521 $u; done
    M83_CORNER_EXTRA="W" SW_TIMEOUT=900 J corner 65521 Z3 ) > $R/corner_Z_line.txt 2>&1
  step "certificates of the order-1 charts (again, for the record)"
  ( SW_TIMEOUT=900 J cert 65521 Bn 1 2 600; SW_TIMEOUT=900 J cert 65521 a2vwt 1 2 600 "yn2"; SW_TIMEOUT=900 J cert 65521 a3vwt 1 2 600 ) > $R/cert_order1_65521.txt 2>&1
  ;;&
 recon|all)
  for u in rtT utT vtT Bn; do
    step "Lemma G' for $u, k = 1"
    SW_TIMEOUT=7000 SW_MEM_GB=4 J recon $u 1 28 3 900 > $R/trecon_${u}_k1.txt 2>&1
  done
  step "Lemma G' for Bs, k = 1, 72 primes"
  SW_TIMEOUT=9000 SW_MEM_GB=4 J recon Bs 1 72 3 900 > $R/trecon_Bs_k1_72.txt 2>&1
  ;;&
 heavy|all)
  M=${M83_LOCAL_GB:-6}
  step "certificate Bs ($M GB)"
  SW_TIMEOUT=2400 SW_MEM_GB=$M J cert 65521 Bs 1 3 1800 > $R/cert_Bs_65521.txt 2>&1
  step "certificate nr3wt at the axis ($M GB)"
  SW_TIMEOUT=3000 SW_MEM_GB=$M J cert 65521 nr3wt 5 3 2400 "y2;y3;yn2" > $R/cert_nr3wt_axis_65521.txt 2>&1
  step "certificate nr2wt at Pb ($M GB)"
  SW_TIMEOUT=3000 SW_MEM_GB=$M J cert 65521 nr2wt 4 3 2400 "3*y2+16;3*ys+16;y3;yn3" > $R/cert_nr2wt_Pb_65521.txt 2>&1
  ;;
esac
step "end"
