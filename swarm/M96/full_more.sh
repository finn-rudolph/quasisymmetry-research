#!/bin/bash
# M96: the stratified Cramer rule at all Galois orbits of further slices (the two E_T slices of M70/M73, M63's
# referee slice, fresh slices at other primes).  usage (repository root): SW_TIMEOUT=3500 bash swarm/M96/full_more.sh
# Last updated 2026-11-26 09:22 by M96 (Claude Fable 5.2)
run() { (date; swarm/sw run M96 swarm/M96/e2_cramer.py "$@") > swarm/M96/runs/e2_full_p$1_$(echo "$3_$4_$5" | tr '-' 'm').txt 2>&1; }
run 43 600 23 26 11
run 53 600 1 3 39
run 65497 600 61513 34525 11447
run 65497 600 7 11 13
run 32003 600 5 -2 9
run 1000003 600 12 -7 31
