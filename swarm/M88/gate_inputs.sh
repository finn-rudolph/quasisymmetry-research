#!/usr/bin/env bash
# M88 T2 gate: the msolve inputs of ET0 and its control on lines of h = 0 (and the plane), DRL and weighted.
# Last updated 2026-11-25 11:07 by M88 (Claude Opus 5.5)
# usage (from the repository root, M70_TMP set to a directory with M70's h0_chart.pkl):
#   bash swarm/M88/gate_inputs.sh <prime> <OUT dir>
# Lines (g, s) = (g0 + dg t, s0 + ds t): s2 = (0, 2, 1, 0) (the line s = 2), gl = (5, 2, 3, 7) (generic).
# Weights (wsearch88.py: every unknown in some weighted top form, max degree unchanged):
#   WP: plane and generic line; WL: the line s = 2; WC: the controls (even core alone); WM: chart main; WE: charts
#   e24/e32 of ET0; W2A, W2B: charts main2A, main2B (et0.py). Controls (K64 type, expected consistent: finitely many points on a line or with e3_3 fixed):
#   ctl_* (even core alone), ctle24/ctle32 (even core with e3_3 = 1/24, 1/32 on the plane).
set -euo pipefail
P=$1; OUT=$2
mkdir -p "$OUT"
PY=${PYTHON:-python3}
E="$PY -B swarm/M88/et0.py $P"
WP="w0=3,w1=3,w2=2,w3=5,w4=4,w5=7,w6=6,w7=9,w8=8,e3_1=2,e3_2=2,e4_2=4,e4_3=4,e4_4=3,e5_3=6,e5_4=5,e6_4=8,e6_5=7,e7_5=9"
WL="w0=3,w1=2,w2=2,w3=4,w4=3,w5=6,w6=5,w7=8,w8=7,e4_2=3,e4_3=3,e4_4=2,e5_3=5,e5_4=4,e6_4=7,e6_5=6,e7_5=9"
WC="e4_2=3,e4_3=3,e4_4=2,e5_3=5,e5_4=4,e6_4=7,e6_5=6"
WM="w0=3,w1=3,w2=2,w4=5,e3_1=2,e3_2=2,e4_2=4,e4_3=4,e4_4=3,e5_3=6,e5_4=5,e6_4=8,e6_5=7,e7_5=10"
WE="w0=2,w1=2,w3=4,w4=3,w5=6,w6=5,w7=8,w8=7,e4_2=3,e4_3=3,e4_4=2,e5_3=5,e5_4=4,e6_4=7,e6_5=6,e7_5=8"
W2A="w1=3,w2=2,w4=4,e3_1=2,e3_2=2,e4_2=4,e4_3=4,e4_4=3,e5_3=6,e5_4=5,e6_4=8,e6_5=7,e7_5=10"
W2B="w0=4,w1=4,w2=3,w4=5,e3_1=3,e3_2=3,e4_2=5,e4_3=5,e4_4=4,e5_3=7,e5_4=6,e6_4=9,e6_5=8,e7_5=10"
S2=0,2,1,0; GL=5,2,3,7
$E ET0     "$OUT/et0_s2_drl_$P.ms" --line $S2
$E ET0     "$OUT/et0_s2_w_$P.ms"   --line $S2 --wsub $WL
$E ET0     "$OUT/et0_s2_wp_$P.ms"  --line $S2 --wsub $WP
$E ET0     "$OUT/et0_gl_drl_$P.ms" --line $GL
$E ET0     "$OUT/et0_gl_w_$P.ms"   --line $GL --wsub $WP
$E control "$OUT/ctl_s2_drl_$P.ms" --line $S2
$E control "$OUT/ctl_s2_w_$P.ms"   --line $S2 --wsub $WC
$E control "$OUT/ctl_gl_drl_$P.ms" --line $GL
$E control "$OUT/ctl_gl_w_$P.ms"   --line $GL --wsub $WC
$E ET0     "$OUT/et0m_gl_w_$P.ms"  --line $GL --chart main --wsub $WM
$E ET0     "$OUT/et0e24_gl_w_$P.ms" --line $GL --chart e24 --wsub $WE
$E ET0     "$OUT/et0e32_gl_w_$P.ms" --line $GL --chart e32 --wsub $WE
$E ET0     "$OUT/et0_plane_drl_$P.ms"
$E ET0     "$OUT/et0_plane_w_$P.ms" --wsub $WP
$E ET0     "$OUT/et0m_plane_w_$P.ms" --chart main --wsub $WM
$E ET0     "$OUT/et0e24_plane_w_$P.ms" --chart e24 --wsub $WE
$E ET0     "$OUT/et0e32_plane_w_$P.ms" --chart e32 --wsub $WE
$E ET0     "$OUT/et0m2A_plane_w_$P.ms" --chart main2A --wsub $W2A
$E ET0     "$OUT/et0m2B_plane_w_$P.ms" --chart main2B --wsub $W2B
$E control "$OUT/ctl_plane_drl_$P.ms"
$E control "$OUT/ctle24_plane_w_$P.ms" --chart e24 --wsub $WC
$E control "$OUT/ctle32_plane_w_$P.ms" --chart e32 --wsub $WC
"$PY" -m qslib.msolve lint "$OUT"/*_$P.ms | tail -3
(cd "$OUT" && sha256sum *_$P.ms)
