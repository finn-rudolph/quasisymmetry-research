#!/usr/bin/env bash
# M24: (R*) xxy test on the helical hypersurface, (h, s, omega) free, for several fixed a and two primes.
# usage: swarm/M24/rstar_batch.sh <test: xxy|phi> "<a values>" "<primes>" [timeout]
cd "$(dirname "$0")/../.." || exit 1
test=$1; avals=$2; primes=$3; to=${4:-1500}
S=swarm/M24/runs/batch_in; mkdir -p $S
for p in $primes; do for a in $avals; do
  tag="Rs_hsw_a$(echo $a | tr '/-' 'om')"
  extra="--onphi"; [ "$test" = phi ] && extra="--cguard"
  gen=$(SW_TIMEOUT=1500 swarm/sw run M24 swarm/M24/cluster/gen_rstar.py --free h,s,omega --pars=$a,1,1,1,1 --prime $p --test $test $extra --pseudo all --tag $tag --out $S 2>&1 | grep -E "EXPORTED|Error|error" | cut -c1-400)
  f=$S/${tag}_p${p}_L9_${test}
  res=$( { /usr/bin/time -f "%es %MKB" taskset -c 16-19 timeout $to msolve -f $f.ms -o $f.ans -t 4 -g 1 ; } 2>&1 | tail -1)
  ans=$(grep -v '^#' $f.ans 2>/dev/null | cut -c1-200)
  echo "a=$a p=$p test=$test | $gen | msolve: $res | answer: $ans"
  rm -f $f.ms
done; done
