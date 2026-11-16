#!/usr/bin/env bash
# Slices of the special line branches (numeric parameters), two primes: zero strain (S), umbilic (U),
# zero strain + umbilic, zero strain + (8kh+g = 0).  usage: sweep_branches.sh "<seeds>" "<primes>"
cd "$(dirname "$0")/../.." || exit 1
out=swarm/M25/runs/sweep_branches.txt
for p in $2; do
  for s in $1; do
    for opt in "--strain0 1" "--h0 1" "--strain0 1 --h0 1" "--strain0 1 --e0 1"; do
      M25_CORES=16-19 M25_THREADS=1 swarm/sw run M25 swarm/M25/slice_branch.py $opt --L 9 --p $p --seed $s --tag sw_$$ --timeout 600 2>&1 | grep -E '^branch|RESULT' | tr '\n' ' ' >> $out
      echo >> $out
    done
  done
done
echo "== SWEEP BRANCHES DONE" >> $out
