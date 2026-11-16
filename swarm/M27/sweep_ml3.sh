#!/usr/bin/env bash
# levels <= 3 only: umbilic line (dimension test up to nominal stage 11) and zero-strain line (U in the radical at stage 11)
cd "$(dirname "$0")/../.."
out=swarm/M27/runs/sweep_ml3.txt
for p in 65521 32009; do
  for pars in "7,11,13" "3,5,2" "20,29,4" "2,9,17"; do
    echo "## umbilic maxlevel 3, p=$p (a0,g0,s0)=$pars" >> $out
    SW_TIMEOUT=900 swarm/sw run M27 swarm/M27/u3_umb_dim.py --L 11 --maxlevel 3 --p $p --pars $pars --tag sw_u_$p 2>&1 | grep maxlevel >> $out
  done
done
for p in 65521 32009; do
  for pars in "6 20 29" "3 7 11" "5 2 13"; do
    set -- $pars
    echo "## zero strain maxlevel 3 stage 11, p=$p (h0,a0,g0)=$pars" >> $out
    SW_TIMEOUT=1700 swarm/sw run M27 swarm/M27/e1_s0_complex.py --L 11 --maxlevel 3 --p $p --h0 $1 --a0 $2 --g0 $3 --timeout 900 --tag sw_s_$p 2>&1 | grep -E "base ideal|Rabinowitsch" | cut -c1-150 >> $out
  done
done
echo "## done" >> $out
