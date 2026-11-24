#!/usr/bin/env bash
# Last updated 2026-11-24 10:17 by M83 (Claude Fable 5.2)
# M83 (extension): local cost probes (p = 65521, 2 threads, short limits) for the order-1 units, before cluster requests.
# Run from the repository root; log on stdout.
. swarm/M83/work/units.sh
S=swarm/M83/scratch
fam() { # name spec order k limit
  M83_ORDER=$3 SW_TIMEOUT=$(($5+40)) swarm/sw run M83 swarm/M83/work/tfam.py $S/g6_N10_65521.json 65521 $1 "$2" $4 $S 2 $5 2>&1 | grep -v "^\[sw\]\|variable order" | cut -c1-420
}
cert() { # name spec order k limit extra
  M83_EXTRA="$6" M83_ORDER=$3 SW_TIMEOUT=$(($5+300)) swarm/sw run M83 swarm/M83/work/t1cert.py $S/g6_N10_65521.json 65521 $1 "$2" $4 $S 2 $5 2>&1 | grep -v "^\[sw\]" | cut -c1-700
}
echo "== batch_probe3.sh: cost probes of the order-1 units, p = 65521; $(date)"
echo "-- families J'_1 (block order):"
fam utT "$U_utT" "Q,V,R,U,zg,T" 1 100
fam rtT "$U_rtT" "Q,Up,Vp,Z,zg,T" 1 100
fam Z2 "$U_Z2" "V,R,Y,U,zg,T" 1 100
fam Bn "$U_Bn" "a2,a3,sig,mp,zg,n" 1 100
echo "-- (T1) certificates (degrevlex, t a variable):"
cert Bs "$U_Bs" "a2,a3,sig,m,zg,n" 1 240 ""
cert Bn "$U_Bn" "a2,a3,sig,mp,zg,n" 1 240 ""
cert a2vwt "$U_a2vwt" "y3,ys,yn2,yn3,zg,tau" 1 240 "yn2"
cert vtT "$U_vtT" "Q,Up,R,W,zg,T" 1 240 "W"
echo "== end $(date)"
