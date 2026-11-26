#!/bin/bash
# M96: the stratified Cramer rule at ALL Galois orbits of the two reference slices (maxdeg 600), one after the other.
# usage (repository root): SW_TIMEOUT=3500 bash swarm/M96/full_slices.sh
# Last updated 2026-11-26 09:20 by M96 (Claude Fable 5.2)
(date; swarm/sw run M96 swarm/M96/e2_cramer.py 65521 600 3 5 7) > swarm/M96/runs/e2_full_p65521_3_5_7.txt 2>&1
(date; swarm/sw run M96 swarm/M96/e2_cramer.py 65519 600 2 -3 5) > swarm/M96/runs/e2_full_p65519_2_m3_5.txt 2>&1
