#!/usr/bin/env bash
# Last updated 2026-11-24 08:20 by M83 (Claude Fable 5.2)
# M83 (extension): batch of (T2) runs (Lemma G' over Q(t), work/trecon.py) for the wt cover on the line g0 = 6.
# Run from the repository root after batch_t1.sh (it waits for the PID given as $1, if any). Sequential.
. swarm/M83/work/units.sh
S=swarm/M83/scratch; R=swarm/M83/runs
if [ -n "${1:-}" ]; then while kill -0 "$1" 2>/dev/null; do sleep 20; done; fi
one() { # name spec order k rowsfile
  ( echo "== trecon.py: Lemma G' for unit $1, k = $4, order $3; 28 CRT primes, validation 65521, 65519, 1000003; $(date)"
    M83_THREADS=3 M83_ORDER=$3 SW_TIMEOUT=10000 SW_MEM_GB=4 swarm/sw run M83 swarm/M83/work/trecon.py $S $1 "$2" $4 $5 $CRT28 65521,65519,1000003 2>&1 | grep -v "^\[sw\]" | cut -c1-600
    echo "== end $(date)" ) > $R/trecon_$1_k$4.txt 2>&1
}
one nr2wt "$U_nr2wt" "y2,y3,ys,yn3,zg,tau" 4 $S/rows_Q_wt_K6.json
one nr3wt "$U_nr3wt" "y2,y3,ys,yn2,zg,tau" 5 $S/rows_Q_wt_K6.json
one a2vwt "$U_a2vwt" "y3,ys,yn2,yn3,zg,tau" 4 $S/rows_Q_wt_K6.json
one Bs    "$U_Bs"    "a2,a3,sig,m,zg,n" 1 $S/rows_Q_wB_K3.json
