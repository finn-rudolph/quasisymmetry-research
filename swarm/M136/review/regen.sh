#!/bin/bash
# M136 referee: regenerate every cluster input of the stratified requests from the committed generator (HEAD) and
# compare with cluster/SHA256SUMS_strat.txt (which strat.sh checks on the node).
# Usage (repo root): bash swarm/M136/review/regen.sh OUTDIR   (OUTDIR holds top_p<P>_X8_R9.pkl from build_l5.py --top)
set -u
OUT=$1
run() { SW_MEM_GB=1 swarm/sw run M136 swarm/M136/lane/stratum.py "$@" > /dev/null 2>"$OUT/err.txt" || { echo "FAIL $*"; tail -3 "$OUT/err.txt"; }; }
for P in 65537 65521; do
  PK=$OUT/top_p${P}_X8_R9.pkl
  for J in 1 2 3 4; do run "$PK" $J "$OUT" --kinds kill,ctl,rab; done
  run "$PK" 2 "$OUT" --plane 2 --seed 7 --kinds kill,ctl,rab
  for D in 3; do for J in 1 2; do run "$PK" $J "$OUT" --plane $D --seed 7 --kinds kill,ctl,rab; done; done
  for J in 1 2; do
    VARS=$(python3 -c "import sys; j=int(sys.argv[1]); s=('hF','rho','hFF','lGG')[:j-1]; print(' '.join(v for v in ('gam','bet','rho','hF','hFF','omF','lFF','lGG') if v not in s))" "$J")
    for V in $VARS; do
      VAL=$(python3 -c "import random,sys; r=random.Random('M136'+sys.argv[1]+sys.argv[2]); print(r.randrange(2, int(sys.argv[3])-1))" "$V" "$J" "$P")
      run "$PK" $J "$OUT" --fix "$V=$VAL" --tag "_c$V" --kinds rab
    done
  done
done
run "$OUT/top_p65537_X8_R9.pkl" 3 "$OUT" --Kxi 8 --nmax 9 --kinds kill,ctl,rab
run "$OUT/top_p65537_X8_R9.pkl" 1 "$OUT" --Kxi 8 --nmax 9 --plane 2 --seed 7 --kinds kill,ctl,rab
( cd "$OUT" && sha256sum -c "$OLDPWD/swarm/M136/cluster/SHA256SUMS_strat.txt" 2>&1 | sort | uniq -c | sort -rn | head -100 )
