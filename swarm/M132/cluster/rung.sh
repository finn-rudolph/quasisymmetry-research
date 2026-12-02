#!/bin/bash
# M132 requests R2-R4: ladder rung D of the symmetric (R4) (k = 1 chart, constants on a random integer D-plane, seed 7,
# N_2..N_K with K = 2D + 10), one prime.  Usage (repository root): bash swarm/M132/cluster/rung.sh D P OUTDIR
# Generates the inputs on the node (python-flint prolongation with all five constants symbolic to order K: about
# 1.5 GB at K = 14, more at 16, 18), prints their sha256 (and checks them against cluster/SHA256SUMS_rung<D>.txt when
# that file exists: exit 4 on a difference), runs the controls kill, ctl exactly (g2, -l 2) and the decisive rab
# (g1, -l 44; expected [1]).  Exit status of the last gen_solve (0: every target has an answer).
set -u
D=$1; P=$2; OUT=$3; K=$((2 * D + 10)); HG=""; [ "$D" -ge 5 ] && HG="--helguard"
mkdir -p "$OUT/in"
python -B swarm/M132/lane/census_slice.py --p "$P" --K "$K" --prepare --cache "$OUT/polys_p${P}_K${K}.pkl" || exit 2
python -B swarm/M132/lane/gen_rung.py --d "$D" --seed 7 --p "$P" --K "$K" --cache "$OUT/polys_p${P}_K${K}.pkl" \
  --out "$OUT/in" --kinds rab,ctl,kill $HG || exit 2
( cd "$OUT/in" && sha256sum rung${D}_*.ms )
SUMS=swarm/M132/cluster/SHA256SUMS_rung${D}.txt
if [ -f "$SUMS" ]; then ( cd "$OUT/in" && sha256sum -c --ignore-missing "$OLDPWD/$SUMS" ) || exit 4; fi
T=rung${D}_s7_p${P}_K${K}_g4; [ -n "$HG" ] && T=${T}_hel
bash qslib/cluster/gen_solve.sh -G g2 -l 2 -t 14400 -o "$OUT" -- "$OUT/in/${T}_kill.ms" "$OUT/in/${T}_ctl.ms"
bash qslib/cluster/gen_solve.sh -G g1 -l 44 -t 160000 -o "$OUT" -- "$OUT/in/${T}_rab.ms"
