#!/usr/bin/env bash
# M107 prior-art check: rerun the cheap measurements of PRIOR_ART.md Sec. 4 into swarm/M107/prior/runs/ (about 8 min,
# at most 1.5 GB; cores of the M107 block). From the repository root:  bash swarm/M107/prior/rerun.sh
# Last updated 2026-11-26 23:05 by the prior-art check of M107 (Claude Opus 5.5)
set -u
R=swarm/M107/prior/runs; S=swarm/M107/scratch; mkdir -p $R $S
run() { swarm/sw run M107 "$@"; }
C=$S/core_65521.pkl; Q=$S/coreQ.pkl
{ date; run swarm/M107/prior/core107.py --prime 65521 --out $C; } > $R/core_65521.txt 2>&1
{ date; run swarm/M107/prior/coreq107.py --out $Q --check $C; } > $R/coreQ.txt 2>&1
{ date; run swarm/M93/prior/wscan.py $C --at 12345,2345,34567 --box 1..8 --cores 4-7 --mem 2.0;
  for w in 5,1,4 4,1,2 4,1,1 8,2,1; do
    run swarm/M93/prior/binf.py $C --w $w --at 12345,2345,34567 --minass 1 --cores 4-7 --mem 2.0 --kmax 60; done
} > $R/fibre_boundary.txt 2>&1
{ date; for d in "h 2345,34567" "h 777,31337" "h 40001,5" "s 12345,34567" "s 999,4242" "s 61000,17" \
                 "g1 12345,2345" "g1 4242,999" "g1 17,61000" "g1 3,7"; do set -- $d
    run swarm/M107/prior/edge107.py $C --dir $1 --end zero --at $2 --minass 1; done
  for d in "h 2345,34567" "s 12345,34567" "g1 12345,2345"; do set -- $d
    run swarm/M107/prior/edge107.py $C --dir $1 --end inf --at $2; done
} > $R/edges_point.txt 2>&1
{ date; for z in "h s,g1" "s h,g1" "g1 h,s" "h,s g1" "h,g1 s" "s,g1 h"; do set -- $z
    run swarm/M107/prior/face107.py $C --zero $1 --inv $2; done
} > $R/faces.txt 2>&1
{ date; for c in 0 1 2; do k=0; [ $c = 1 ] && k=5
    run swarm/M107/prior/unit107.py $C --xinf 5,1,4 --chart $c --k $k --wk 3,1,2 --gw 4; done
  for c in 0 1; do run swarm/M107/prior/unit107.py $C --xinf 4,1,2 --chart $c --k 0; done
  run swarm/M107/prior/unit107.py $C --edge s --k 4 --wk 3,2,4 --gw 4
  run swarm/M107/prior/unit107.py $C --edge g1 --k 2 --wk 3,2,4 --gw 4
} > $R/units_3par.txt 2>&1
{ date; run swarm/M107/prior/recon107.py $Q --xinf 5,1,4 --chart 1 --k 5 --wk 3,1,2 --gw 4 --nprimes 8 \
      --out $S/reconx --save $S/Gx_w514_k5.pkl
  run swarm/M107/prior/verify107.py $Q $S/Gx_w514_k5.pkl; } > $R/xinf_unit_overQ.txt 2>&1
date >> $R/xinf_unit_overQ.txt
