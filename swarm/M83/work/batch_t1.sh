#!/usr/bin/env bash
# Last updated 2026-11-24 07:40 by M83 (Claude Fable 5.2)
# M83 (extension): batch of (T1) family runs for the cover by M72's weights wt = (2,4,1,1,2) on the line g0 = 6,
# p = 65521 (run from the repository root; sequential; msolve with 3 threads; output appended to the log given as $1).
# For every unit: J_k and J_{k+1}; equal minimal leading monomials => theta^k in I(t0) at every boundary point of the
# chart for t0 off the printed roots.
. swarm/M83/work/units.sh
S=swarm/M83/scratch; LOG=$1; P=${2:-65521}
one() { # name spec order k timeout
  M83_ORDER=$3 SW_TIMEOUT=$(($5+60)) SW_MEM_GB=4 swarm/sw run M83 swarm/M83/work/tfam.py $S/g6_N10_$P.json $P $1 "$2" $4 $S 3 $5 2>&1 | grep -v "^\[sw\]" | cut -c1-700 >> $LOG
}
echo "== batch_t1.sh, p = $P, $(date)" >> $LOG
one a3vwt "$U_a3vwt" "y2,ys,yn2,yn3,zg,tau" 1 300
one a3vwt "$U_a3vwt" "y2,ys,yn2,yn3,zg,tau" 2 300
one vtT   "$U_vtT"   "Q,Up,R,W,zg,T" 1 600
one vtT   "$U_vtT"   "Q,Up,R,W,zg,T" 2 600
one nr2wt "$U_nr2wt" "y2,y3,ys,yn3,zg,tau" 4 900
one nr2wt "$U_nr2wt" "y2,y3,ys,yn3,zg,tau" 5 1800
one nr3wt "$U_nr3wt" "y2,y3,ys,yn2,zg,tau" 5 900
one nr3wt "$U_nr3wt" "y2,y3,ys,yn2,zg,tau" 6 1800
one a2vwt "$U_a2vwt" "y3,ys,yn2,yn3,zg,tau" 4 900
one a2vwt "$U_a2vwt" "y3,ys,yn2,yn3,zg,tau" 5 1800
one utT   "$U_utT"   "Q,V,R,U,zg,T" 4 900
one utT   "$U_utT"   "Q,V,R,U,zg,T" 5 1800
one rtT   "$U_rtT"   "Q,Up,Vp,Z,zg,T" 4 900
one rtT   "$U_rtT"   "Q,Up,Vp,Z,zg,T" 5 1800
one qtT   "$U_qtT"   "Up,Vp,R,Y,zg,T" 5 900
one qtT   "$U_qtT"   "Up,Vp,R,Y,zg,T" 6 1800
one qtT   "$U_qtT"   "Up,Vp,R,Y,zg,T" 7 1800
echo "== batch_t1.sh done $(date)" >> $LOG
