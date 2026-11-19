#!/bin/bash
# Last updated 2026-11-19 08:20 by M47 (Claude Opus 5.5)
# M47: the guard loci of the four-parameter statements as separate three-parameter statements, from the same cache
# (nr2 = 0, coordinates hh, g0, c0, p0, all four symbolic).  Each locus is a substitution; on hh = t g0 every pivot of
# the chart eliminations is a monomial in g0 (the pivots are homogeneous in (hh, g0)), so g0 is declared a unit.
# Usage (repository root):  bash swarm/M47/cluster/guards.sh <prime> <outdir> <locus> [<locus> ...]
#   locus: hh0 (hh = 0), L16 (16 hh + g0 = 0), L32 (32 hh + g0 = 0), or t=<number> (hh = t g0, e.g. t=5/4)
# Writes, per locus X: <outdir>/G3_X_b_s1.ms, _br_chart.ms, _bi_chart.ms ((ii-b)) and _B_chart.ms (chart B, X37's
# b-variables, chart b1).
set -eu
P=$1; OUT=$2; shift 2
for L in "$@"; do
  case $L in
    hh0) S="hh=0"; U="g0" ;;
    L16) S="g0=-16*hh"; U="hh" ;;
    L32) S="g0=-32*hh"; U="hh" ;;
    t=*) S="hh=${L#t=}*g0"; U="g0" ;;
    *) echo "unknown locus $L" >&2; exit 64 ;;
  esac
  T=$(echo "$L" | tr '=/-' 'eom')
  G=(python -B swarm/M47/pgen.py --coords hc --L 10 --p "$P" --zero nr2 --hh sym --g0 sym --c0 sym --p0 sym
     --subs "$S" --units "$U" --allow prefer --out "$OUT")
  # s1: chart s1 != 0 (Lemma C; a unit answer = s1 forced), written under the file name the queued job expects
  # (the native Rabinowitsch target s1 is too heavy on 16 hh + g0 = 0: killed at 2.6 GB on a (c0, p0)-plane locally,
  # while the chart took 14 s)
  "${G[@]}" --zero2 ni2 --chart s1 --tag "G3_${T}_b"
  mv -f "$OUT/G3_${T}_b_chart.ms" "$OUT/G3_${T}_b_s1.ms"
  "${G[@]}" --zero2 ni2,s1 --chart nr3 --tag "G3_${T}_br"
  "${G[@]}" --zero2 ni2,s1,nr3 --chart ni3 --tag "G3_${T}_bi"
  "${G[@]}" --bvars 1 --chart s1 --tag "G3_${T}_B"
done
