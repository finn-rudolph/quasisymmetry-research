#!/usr/bin/env bash
# X29's pointwise umbilic slice (a,h,k,r,t) = (1,0,1,1,1): s = 1, k1 = 2 + g0, W = 2 g0 free.  Nominal stage 10, msolve.
# usage: sweep_umbpt.sh "<g0 values>" "<primes>"
cd "$(dirname "$0")/../.." || exit 1
out=swarm/M25/runs/sweep_umbpt.txt
for p in $2; do
  for g in $1; do
    k1=$((2 + g))
    swarm/sw run M25 swarm/M25/slice.py --L 10 --p $p --pars 0,1,$g,1 --fix k1=$k1 --msolve 0 --export 1 --tag umbpt_$$ > /dev/null 2>&1
    res=$(swarm/M25/msrun.sh swarm/M25/runs/umbpt_$$_L10.ms 16-19 1 900 2 | tr '\n' ' ' | cut -c1-200)
    echo "p=$p (a,h,k,r,t)=(1,0,1,1,1) g0=$g W=$((2*g)) k1=$k1 : $res" >> $out
    rm -f swarm/M25/runs/umbpt_$$_L10.ms swarm/M25/runs/umbpt_$$_L10.ms.out
  done
done
