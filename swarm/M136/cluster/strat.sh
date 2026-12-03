#!/bin/bash
# M136: exact stratified decision of the stellarator-symmetric level-5 system (k = 1 chart), one stratum, one prime.
# Usage (repository root): [KX=6] [NM=7] [TMO=160000] bash swarm/M136/cluster/strat.sh MODE P OUTDIR
#   MODE S1, S2, S3, S4 : top rung (all five constants unknown), stratum j (KC1..KC_(j-1) = 0 substituted, target
#                         KC_j; equations N_2..N_KX, pure conditions E_1..E_(j-1), det(rows 0, j, n), n = j+1..NM;
#                         swarm/M136/lane/stratum.py)
#   MODE S<j>c          : the coordinate slices of stratum j: for each unknown x of the stratum, x := a random value
#                         (seed 7); [1] on all of them excludes every positive-dimensional non-Killing component of
#                         the stratum (some coordinate is non-constant on it, and a generic value is taken)
#   MODE S1d2           : stratum 1 on M132's random 2-plane of constants (seed 7): build_l5.py --d 2 --tgt KC1
#   MODE S<j>p<d>       : stratum j with its free constants on a random integer d-plane (seed 7; stratum.py --plane d;
#                         for j = 1 the same plane and the same input as build_l5.py --d d --tgt KC1)
# Generates the inputs on the node (< 1 min, < 2 GB), prints and checks their sha256 against
# swarm/M136/cluster/SHA256SUMS_strat.txt (exit 4 on a difference), runs kill, ctl exactly (g2, -l 2; top strata
# only) and the decisive rab (g1, -l 44; expected [1]).
set -u
MODE=$1; P=$2; OUT=$3; KX=${KX:-6}; NM=${NM:-7}; TMO=${TMO:-160000}
mkdir -p "$OUT/in"
case $MODE in
  S[1-4]) J=${MODE#S}
     python -B swarm/M136/lane/build_l5.py --top --p "$P" --nmax 9 --Kxi 8 --gw 4 --kinds kill --out "$OUT/in" \
       --dump "$OUT/in/top_p${P}_X8_R9.pkl" || exit 2
     python -B swarm/M136/lane/stratum.py "$OUT/in/top_p${P}_X8_R9.pkl" "$J" "$OUT/in" --Kxi "$KX" --nmax "$NM" \
       --kinds kill,ctl,rab || exit 2
     T=S${J}_p${P}_X${KX}_R${NM}_g4; CTL="$OUT/in/${T}_kill.ms $OUT/in/${T}_ctl.ms" ;;
  S[1-4]p[1-4]) J=${MODE:1:1}; DP=${MODE:3:1}
     python -B swarm/M136/lane/build_l5.py --top --p "$P" --nmax 9 --Kxi 8 --gw 4 --kinds kill --out "$OUT/in" \
       --dump "$OUT/in/top_p${P}_X8_R9.pkl" || exit 2
     python -B swarm/M136/lane/stratum.py "$OUT/in/top_p${P}_X8_R9.pkl" "$J" "$OUT/in" --Kxi "$KX" --nmax "$NM" \
       --plane "$DP" --seed 7 --kinds kill,ctl,rab || exit 2
     T=S${J}_p${P}_X${KX}_R${NM}_g4_d${DP}_s7; CTL="$OUT/in/${T}_kill.ms $OUT/in/${T}_ctl.ms" ;;
  S[1-4]c) J=${MODE:1:1}
     python -B swarm/M136/lane/build_l5.py --top --p "$P" --nmax 9 --Kxi 8 --gw 4 --kinds kill --out "$OUT/in" \
       --dump "$OUT/in/top_p${P}_X8_R9.pkl" || exit 2
     VARS=$(python -B -c "import sys; j=int(sys.argv[1]); s=('hF','rho','hFF','lGG')[:j-1]; print(' '.join(v for v in ('gam','bet','rho','hF','hFF','omF','lFF','lGG') if v not in s))" "$J")
     RAB=""
     for V in $VARS; do
       VAL=$(python -B -c "import random,sys; r=random.Random('M136'+sys.argv[1]+sys.argv[2]); print(r.randrange(2, int(sys.argv[3])-1))" "$V" "$J" "$P")
       python -B swarm/M136/lane/stratum.py "$OUT/in/top_p${P}_X8_R9.pkl" "$J" "$OUT/in" --Kxi "$KX" --nmax "$NM" \
         --fix "$V=$VAL" --tag "_c$V" --kinds rab || exit 2
       RAB="$RAB $OUT/in/S${J}_p${P}_X${KX}_R${NM}_g4_c${V}_rab.ms"
     done
     ( cd "$OUT/in" && sha256sum S${J}_*_c*_rab.ms )
     ( cd "$OUT/in" && sha256sum -c --ignore-missing "$OLDPWD/swarm/M136/cluster/SHA256SUMS_strat.txt" ) || exit 4
     bash qslib/cluster/gen_solve.sh -G g1 -l 44 -t "$TMO" -o "$OUT" -- $RAB
     exit $? ;;
  S1d2) python -B swarm/M136/lane/build_l5.py --d 2 --seed 7 --p "$P" --nmax "$NM" --Kxi "$KX" --gw 4 --tgt KC1 \
       --kinds rab --out "$OUT/in" || exit 2
     T=l5_d2_s7_p${P}_X${KX}_W${NM}_g4_KC1; CTL="" ;;
  *) echo "unknown mode $MODE"; exit 64 ;;
esac
( cd "$OUT/in" && sha256sum ${T}_*.ms )
( cd "$OUT/in" && sha256sum -c --ignore-missing "$OLDPWD/swarm/M136/cluster/SHA256SUMS_strat.txt" ) || exit 4
[ -z "$CTL" ] || bash qslib/cluster/gen_solve.sh -G g2 -l 2 -t 3600 -o "$OUT" -- $CTL
bash qslib/cluster/gen_solve.sh -G g1 -l 44 -t "$TMO" -o "$OUT" -- "$OUT/in/${T}_rab.ms"
