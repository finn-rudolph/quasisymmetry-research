#!/bin/bash
# Last updated 2026-11-19 05:48 by M47 (Claude Opus 5.5)
# M47: derive the msolve inputs of (AX_p) (ii-b) and chart B of (ii-a) at stage 10 from a pgen.py cache with nr2 = 0
# (coordinates hh, g0, c0, p0; the parameters given as for pgen.py, e.g. "--hh sym --g0 sym --c0 sym --p0 sym").
# Usage (repository root):  bash swarm/M47/cluster/derive.sh <prime> <outdir> <tag> <parameter flags...>
# Writes <outdir>/<tag>_b_s1.ms, <tag>_br_chart.ms, <tag>_bi_chart.ms ((ii-b): s1 target; chart nr3 != 0 with s1 = 0;
# chart ni3 != 0 with s1 = nr3 = 0) and <tag>_B_chart.ms (chart B of (ii-a) in X37's form: b_j = s_j + (j+1)/2 ni_(j+1)
# replace s_j, chart b1 != 0 (which contains nr2 = 0, ni2 != 0 since (16 hh + g0) b1 = -g0 ni2), one inverse for
# b1 x guards).  hh and g0 are units (inverted; both are guards of (AX_p) anyway): the deviation pivots are monomials
# in them.  Other parameter pivots: (ii-b) only the structural 16 hh + g0, 32 hh + g0; chart B structural first, then
# non-structural ones (factors hh - t g0, printed as guards: separate statements, cluster/guards.sh).
# A unit answer for each of the three (ii-b) files = (ii-b) off the printed guards; for the chart-B file =
# (nr2 = 0 => ni2 = 0) off its guards.  The cache must exist (interp.py assemble or pgen.py --genonly 1).
set -eu
P=$1; OUT=$2; TAG=$3; shift 3
G=(python -B swarm/M47/pgen.py --coords hc --L 10 --p "$P" --zero nr2 "$@" --out "$OUT")
U=()
for v in hh g0; do
  case " $* " in *" --$v sym "*) U+=("$v") ;; esac
done
UNITS=$(IFS=,; echo "${U[*]}")
UA=()
[ -n "$UNITS" ] && UA=(--units "$UNITS")
"${G[@]}" ${UA[@]+"${UA[@]}"} --zero2 ni2 --targets s1 --tag "${TAG}_b"
"${G[@]}" ${UA[@]+"${UA[@]}"} --zero2 ni2,s1 --chart nr3 --tag "${TAG}_br"
"${G[@]}" ${UA[@]+"${UA[@]}"} --zero2 ni2,s1,nr3 --chart ni3 --tag "${TAG}_bi"
"${G[@]}" ${UA[@]+"${UA[@]}"} --bvars 1 --chart s1 --allow prefer --onez 1 --tag "${TAG}_B"
