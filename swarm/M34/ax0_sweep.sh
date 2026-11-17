#!/usr/bin/env bash
# (AX0), simple zero of g, stage 9, (chi,u) jet model: slices in h (part ii, s = 0) and in (h, s) (part i), with g_1 FREE
# (guard T2*g_1 = 1): each line is a statement for ALL g_1 != 0 and all higher free coordinates, mod p.
# usage: ax0_sweep.sh <part: i|ii> <prime> [stage=9]
cd "$(dirname "$0")/../.."
part=$1; p=$2; L=${3:-9}
run() { # h s tests tag
  out=$(SW_MEM_GB=2 swarm/sw run M34 swarm/M34/ax0_par.py --stage $L --h=$1 --s=$2 --tests $3 --prime $p --tag sw_$4 2>&1)
  if echo "$out" | grep -q '"constant_equation": true'; then echo "h=$1 s=$2 p=$p L=$L: constant equation: UNIT"; return; fi
  res=""
  for f in $(echo "$out" | grep '^TESTFILE' | awk '{print $3}' | grep '\.ms$'); do
    r=$(swarm/M34/msrun.sh $f 300 2000 | sed -E 's/^msrun: [^:]*_L[0-9]+_([a-z0-9]+)\.ms: rc ([0-9]+), ([0-9]+) s, peak RSS [0-9]+ MB: (.{0,60}).*/\1:\4/')
    res="$res | $r"
    rm -f $f $f.out
  done
  echo "h=$1 s=$2 p=$p L=$L$res"
}
if [ "$part" = ii ]; then
  for h in 1 -1 2 1/2 -3/2 1/3 5 -1/4 2/3 7/5 1/8 -1/8 3/7 -5/2 1/10 10 4/9 -7/3 11/13 1/100; do
    run $h 0 base,ay,az,s1,uy3,uz3 ii_${p}
  done
else
  for hs in "1 1" "1 -1" "2 1/2" "-1/2 2" "1 1/100" "3 -2/3" "1/3 5" "-2 -1/7" "1 2" "2 2" "1/2 1/2" "-3 -3" "1 1/2" "2 1" "1 -2" "5 1/3" "1/8 1" "-1/8 3/2" "7/5 -4/3" "1/10 1/10" "2/3 -1" "10 7" "3/7 2/9" "-5/2 1/5"; do
    set -- $hs; run $1 $2 base i_${p}
  done
fi
