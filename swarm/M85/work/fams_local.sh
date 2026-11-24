#!/usr/bin/env bash
# Last updated 2026-11-24 12:38 by M85 (Claude Fable 5.2)
# M85: local loop over primes for work/ffam.py (full Groebner bases of J_K with t a variable), inside swarm/sw run.
# Systems g6_N10_<P>.json are taken from swarm/M83/scratch or generated into swarm/M85/scratch (5 s each).
# usage: fams_local.sh UNIT K drl|block N [threads] [timeout]     primes: 65521, 65519, 1000003, then the first N
#        of CRT28, CRT_MORE (72 at most here).  Existing pickles in swarm/M85/scratch are kept.
set -u
. swarm/M85/work/units85.sh
UNIT=$1; K=$2; MO=$3; N=$4; TH=${5:-3}; TMO=${6:-600}
v=U_$UNIT; SPEC=${!v:?unknown unit}; ORDER=${ORD[$UNIT]:?no order}
S=swarm/M85/scratch; pre=ffam; [ "$MO" = block ] && pre=tfam
CRT=$(echo "$CRT28,$CRT_MORE" | cut -d, -f1-"$N")
echo "== fams_local.sh $UNIT k=$K $MO, $N CRT primes; $(date)"
for P in 65521 65519 1000003 ${CRT//,/ }; do
  [ -s "$S/${pre}_g6_${P}_${UNIT}_k$K.pkl" ] && continue
  sys=swarm/M83/scratch/g6_N10_$P.json
  if [ ! -s "$sys" ]; then
    sys=$S/g6_N10_$P.json
    [ -s "$sys" ] || M83_SCRATCH=$S swarm/sw run M85 swarm/M83/work/jobrun.py gen "$P" > /dev/null 2>&1
    [ -s "$sys" ] || { echo "no system for $P"; continue; }
  fi
  M83_ORDER=$ORDER swarm/sw run M85 swarm/M85/work/ffam.py "$sys" "$P" "$UNIT" "$SPEC" "$K" "$S" "$MO" "$TH" "$TMO" 2>&1 | grep -v '^\[sw\]' | cut -c1-230
done
echo "== done: $(ls $S/${pre}_g6_*_${UNIT}_k$K.pkl 2>/dev/null | wc -l) pickles; $(date)"
