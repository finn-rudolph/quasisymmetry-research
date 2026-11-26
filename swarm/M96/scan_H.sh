#!/bin/bash
# M96: scan lines of parameter space mod small primes for points of H (rank S < 2) with e2_cramer.py.
# usage (repository root): bash swarm/M96/scan_H.sh p maxdeg "h g s dh dg ds n" ["h g s dh dg ds n" ...]
# Last updated 2026-11-26 09:50 by M96 (Claude Fable 5.2)
p=$1; maxdeg=$2; shift 2
for spec in "$@"; do
  tag=$(echo "$spec" | tr ' -' '_m')
  out=swarm/M96/runs/scanH_p${p}_${tag}.txt
  (date; swarm/sw run M96 swarm/M96/e2_cramer.py $p $maxdeg line $spec) > $out 2>&1
done
