#!/usr/bin/env bash
# M48: hunt for F_p-rational stage-10 exceptional points on lines s = const (h symbolic line core, then all h in F_p).
# usage: bash swarm/M48/hunt10.sh "<primes>" "<s values>" [stage]      (from the repository root)
# Appends the CENSUS lines to swarm/M48/runs/hunt<stage>.txt
primes=${1:-"101 103 107"}; svals=${2:-"1 2"}; L=${3:-10}
for p in $primes; do for s in $svals; do
  tag=hl${L}_s${s}_p${p}
  SW_TIMEOUT=900 swarm/sw run M48 swarm/M48/core.py --stage $L --h sym --s $s --prime $p --tag $tag 2>&1 | grep '^CORE' | cut -c1-200
  SW_TIMEOUT=1800 swarm/sw run M48 swarm/M48/census_line.py --core $tag --par h 2>&1 | grep -E '^(HIT|NOANS|CENSUS)' | tee -a swarm/M48/runs/hunt${L}.txt | cut -c1-300
  rm -f swarm/M48/cache/$tag.out
done; done
