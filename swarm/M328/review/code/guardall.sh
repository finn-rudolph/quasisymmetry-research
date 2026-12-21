#!/bin/bash
# M328. Close every pivot guard of the 21 short form at order N: two primes with a root, both signs of T.
# usage: swarm/M328/review/code/guardall.sh N primes_csv
N=$1; PR=$2
for q in "2*g-1" "g+1" "14*g+1" "2*g+1" "4*g+1" "6*g+1" "7*g+1" "28*g**2-21*g-8" "362*g**4-15*g**3+33*g**2-25*g-3" "6*g**2+115*g+10" "2*g**2+21*g+2"; do
  echo "== guard $q"
  # first primes where q has a root that is a square
  SW_TIMEOUT=900 swarm/sw run M328 swarm/M328/review/code/guard5.py $N "$q" $PR 2>&1 | grep -v "no root\|not a square" | head -8
done
