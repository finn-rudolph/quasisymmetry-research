#!/bin/bash
# Last updated 2026-11-19 03:52 by M47 (Claude Opus 5.5)
# M47: derive the msolve inputs of (AX_p) (ii-b) and chart B of (ii-a) at stage 10 from a pgen.py cache with nr2 = 0
# (coordinates hh, g0, c0, p0; the parameters given as for pgen.py, e.g. "--hh sym --g0 sym --c0 sym --p0 sym").
# Usage (repository root):  bash swarm/M47/cluster/derive.sh <prime> <outdir> <tag> <parameter flags...>
# Writes <outdir>/<tag>_b_s1.ms, <tag>_br_chart.ms, <tag>_bi_chart.ms ((ii-b): s1 target; chart nr3 != 0 with s1 = 0;
# chart ni3 != 0 with s1 = nr3 = 0) and <tag>_B_chart.ms (chart B: nr2 = 0, ni2 != 0).  Pivots: numbers and the
# structural guards g0, hh, 16 hh + g0, 32 hh + g0 only (--allow default); the guards used are inverted in each file
# and printed.  A unit answer for each of the three (ii-b) files = (ii-b) off the printed guards; for the chart-B file
# = (nr2 = 0 => ni2 = 0) off its guards.  The generator (cache) must exist: interp.py assemble or pgen.py --genonly 1.
set -eu
P=$1; OUT=$2; TAG=$3; shift 3
G="python -B swarm/M47/pgen.py --coords hc --L 10 --p $P --zero nr2 $* --out $OUT"
$G --zero2 ni2 --targets s1 --tag ${TAG}_b
$G --zero2 ni2,s1 --chart nr3 --tag ${TAG}_br
$G --zero2 ni2,s1,nr3 --chart ni3 --tag ${TAG}_bi
$G --chart ni2 --tag ${TAG}_B
