#!/usr/bin/env bash
# Generic-branch slices: nominal stage 10, msolve leading ideal.  usage: sweep_generic.sh "<seeds>" "<primes>" [L]
# Uses cores 18-19 (2 msolve threads) so that 16-17 stay free.
cd "$(dirname "$0")/../.." || exit 1
L=${3:-10}
out=swarm/M25/runs/sweep_generic_L$L.txt
for p in $2; do
  for s in $1; do
    tag=gen_p${p}_s${s}
    M25_CORES=18-19 M25_THREADS=2 SW_TIMEOUT=3000 swarm/sw run M25 swarm/M25/slice.py --L $L --p $p --seed $s --msfrom $L --timeout 1500 --tag $tag > swarm/M25/runs/$tag.txt 2>&1
    par=$(grep '^slice:' swarm/M25/runs/$tag.txt)
    res=$(grep "msolve stage $L" swarm/M25/runs/$tag.txt | sed 's/.*rc \([-0-9]*\) \([0-9.]*\)s -> .*length of basis: *\([0-9]* element[s]*\).*/rc \1, \2 s, basis: \3/')
    unit=$(sed -n '8p' swarm/M25/runs/${tag}_L$L.ms.out 2>/dev/null | cut -c1-12)
    echo "$par | $res | first element: $unit" >> $out
    rm -f swarm/M25/runs/${tag}_L$L.ms swarm/M25/runs/$tag.txt
  done
done
