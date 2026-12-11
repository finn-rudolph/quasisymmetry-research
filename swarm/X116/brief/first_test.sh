#!/bin/sh
# X116 brief, first test: the region of QS.GermCellII (x bounded, l polar) in the M158 referee's two-chart fan,
# with the rows of the frozen data (field.txt; rows_jet.txt).  Run from the repository root.  About 1 min in all.
set -e
B=swarm/X116/brief
R=$B/runs
mkdir -p $R
swarm/sw run X116 $B/check_field_A.py                       # D_u = A + e - u^2, D_v = A - e - v^2 in field.txt
swarm/sw run X116 $B/check_engA_frozen.py                   # wrapper sanity: S == Sz; raw C3 = 16 cd/t * frozen C3
for S in field frozen; do
  if [ $S = field ]; then MA="S,g:c,g:d;C3;W11"; M4="Lin,S;C3;W11"; else
    MA="S,g:c,g:d;C3;W11;R1_W12;R2_W21"; M4="Lin,S;C3;W11;R1_W12;R2_W21"; fi
  for ch in xz z; do
    FAN_TMO=120 swarm/sw run X116 swarm/M158/review/run_fan.py $ch "$M4" $R/${ch}_$S.json > $R/${ch}_$S.txt 2>&1
    swarm/sw run X116 $B/m4_region_lp.py $R/${ch}_$S.json
  done
  for ch in A Ax0 Az0; do
    FAN_TMO=120 swarm/sw run X116 $B/run_fan_frozen.py $ch "$MA" $R/${ch}_$S.json > $R/${ch}_$S.txt 2>&1
    swarm/sw run X116 $B/m4_region_lp.py $R/${ch}_$S.json
  done
  swarm/sw run X116 $B/e1_survivors.py A $R/A_$S.json "$MA"
  swarm/sw run X116 $B/e1_survivors.py Az0 $R/Az0_$S.json "$MA"
  swarm/sw run X116 $B/e1_survivors.py xz $R/xz_$S.json "$M4" | grep "'lam': '1', 'gam': '1'"
done
swarm/sw run X116 $B/region_census.py                       # M158 lane's stored fan, restricted to the region
