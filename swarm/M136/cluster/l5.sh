#!/bin/bash
# M136: one ladder rung of the stellarator-symmetric level-5 system (k = 1 chart), one prime.
# Usage (repository root): [NM=7] [KX=6] [TMO=160000] bash swarm/M136/cluster/l5.sh MODE P OUTDIR
#   MODE d1..d4 : constants on a random integer d-plane (seed 7, M132's convention; swarm/M136/lane/build_l5.py)
#   MODE top    : the five symmetric constants themselves as unknowns (8 unknowns gam,bet,rho,hF,hFF,omF,lFF,lGG)
#   MODE topq   : top in the chart of the sign group (v = gam/bet, B = bet^2; swarm/M136/lane/quot.py)
# Equations N_2..N_KX (X^j Xi_4), W_2..W_NM (level-5 W determinants); guard gam*bet, target sum c_i KC_i, both at
# weight 4. Generates the inputs on the node (seconds, < 1 GB), prints and checks their sha256 against
# swarm/M136/cluster/SHA256SUMS.txt (exit 4 on a difference), runs the controls kill, ctl exactly (g2, -l 2), then
# the decisive rab (g1, -l 44; expected [1]).
set -u
MODE=$1; P=$2; OUT=$3; NM=${NM:-7}; KX=${KX:-6}; TMO=${TMO:-160000}
mkdir -p "$OUT/in"
B="python -B swarm/M136/lane/build_l5.py --p $P --nmax $NM --Kxi $KX --gw 4 --out $OUT/in"
case $MODE in
  d[1-4]) D=${MODE#d}; $B --d "$D" --seed 7 --kinds rab,ctl,kill || exit 2; T=l5_d${D}_s7_p${P}_X${KX}_W${NM}_g4 ;;
  top) $B --top --kinds rab,ctl,kill || exit 2; T=l5_top_p${P}_X${KX}_W${NM}_g4 ;;
  topq) $B --top --kinds kill --dump "$OUT/in/polys_p$P.pkl" || exit 2
        python -B swarm/M136/lane/quot.py "$OUT/in/polys_p$P.pkl" "$OUT/in" --Kxi "$KX" --nmax "$NM" --kinds rab,ctl,kill || exit 2
        T=polys_p${P}_quot_X${KX}_W${NM}_g4 ;;
  *) echo "unknown mode $MODE"; exit 64 ;;
esac
( cd "$OUT/in" && sha256sum ${T}_*.ms )
( cd "$OUT/in" && sha256sum -c --ignore-missing "$OLDPWD/swarm/M136/cluster/SHA256SUMS.txt" ) || exit 4
bash qslib/cluster/gen_solve.sh -G g2 -l 2 -t 3600 -o "$OUT" -- "$OUT/in/${T}_kill.ms" "$OUT/in/${T}_ctl.ms"
bash qslib/cluster/gen_solve.sh -G g1 -l 44 -t "$TMO" -o "$OUT" -- "$OUT/in/${T}_rab.ms"
