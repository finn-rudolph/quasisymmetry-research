#!/usr/bin/env bash
# M104: the calibration tool cal104.py on the lines of the five systems (deliverable 3), one after another.
# Last updated 2026-11-26 15:23 by lane M104 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M104/tooltest.sh <which ...>   (which: i ip z0 z0p w3 et0s2 iial2)
# Runs every cal104.py through `swarm/sw run M104` (cores 12-15, 4 threads); output -> swarm/M104/runs/cal_<which>.txt,
# the per-run JSON lines and F4 profiles -> swarm/M104/scratch/cal/<tag>/ (regenerable). Inputs (all 65521):
#   i     (i) at stage 11, M88's in-plane line of h0 = 3, x1 = (2,1,3,2,5): swarm/M88/scratch/gen/w11h3l_65521.ms
#         (b46b6227; W11H3's mode -m 300)
#   ip    the same plane input W11H3 (83fe8365) restricted by the tool to two random lines (tests the restriction)
#   z0    Z_0 (core + F1..F4) on the generic line h = 1234 + 567 s, DRL: swarm/M104/scratch/z0_gl_Z0_x1.ms
#         (gen104.py; Z0W's mode -m 2000)
#   z0p   Z_0's DRL plane input (6690799b, M97's z0_65521_Z0.ms) restricted to two random lines
#   w3    W11ALL's core on its calibration line at W3 = (3,2,4,3,5): swarm/M88/scratch/gen3/w11alll_65521.ms (-m 300)
#   et0s2 ET0 on the line s = 2 at WL: swarm/M88/scratch/et0/et0_s2_w.ms (5444d896; -m 300)
#   iial2 (ii-a)'s chart AN plane at x1 (d2b7b554, M61's gen.sh) restricted to M61's l2 (31415 + 9265t,
#         35897 + 9323t): the repeat of l1's comparison on a second line (-m 300)
set -uo pipefail
run() { local w=$1; shift; echo "== $w: cal104.py $*" > swarm/M104/runs/cal_$w.txt
  SW_MEM_GB=${MEM:-4} SW_TIMEOUT=3600 swarm/sw run M104 swarm/M104/cal104.py "$@" --tag "$w" 2>&1 \
    | grep -v '^\[sw\]' >> swarm/M104/runs/cal_$w.txt; echo "rc=${PIPESTATUS[0]}" >> swarm/M104/runs/cal_$w.txt; }
for w in "$@"; do
  case $w in
    i) run i swarm/M88/scratch/gen/w11h3l_65521.ms --par t --guard zg0 --pairs 300 --cap 3.5 --noguard ;;
    ip) run ip swarm/M88/scratch/gen/w11h3_65521.ms --par t,u --guard zg0 --line random --line random --pairs 300 \
          --cap 3.5 ;;
    z0) run z0 swarm/M104/scratch/z0_gl_Z0_x1.ms --par ss --guard zg0,zg1 --pairs 2000 --cap 3.5 --noguard ;;
    z0p) run z0p swarm/M104/scratch/m97plane/z0_65521_Z0.ms --par hh,ss --guard zg0,zg1 --line random --line random \
          --pairs 2000 --cap 3.5 ;;
    w3) run w3 swarm/M88/scratch/gen3/w11alll_65521.ms --par t --guard zg0 --pairs 300 --cap 3.5 --noguard ;;
    et0s2) run et0s2 swarm/M88/scratch/et0/et0_s2_w.ms --par t --guard z --pairs 300 --cap 3.5 --timeout 900 --noguard ;;
    iial2) run iial2 swarm/M104/scratch/iia/iiaW_65521_AN.ms --par h0,g0 --guard zt --line 31415,9265,35897,9323 \
          --scales 2 --guards 1,2,4,8 --pairs 300 --cap 5.5 --timeout 1200 --noguard ;;
    *) echo "tooltest: unknown $w"; exit 64 ;;
  esac
done
