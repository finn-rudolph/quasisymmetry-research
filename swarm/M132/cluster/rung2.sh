#!/bin/bash
# M132 request R2: ladder rung 2 (k = 1 chart, constants on a random integer 2-plane, N_2..N_14), one prime.
# Usage (repository root): bash swarm/M132/cluster/rung2.sh P OUTDIR
# Generates the inputs (2.7 MB each: not in git), checks them against cluster/SHA256SUMS_rung2.txt (exit 4 on any
# difference), runs the controls kill, ctl exactly (g2, -l 2) and the decisive rab (g1, -l 44; expected [1]).
set -u
P=$1; OUT=$2
mkdir -p "$OUT/in"
python -B swarm/M132/lane/census_slice.py --p "$P" --K 14 --prepare --cache "$OUT/polys_p${P}_K14.pkl" || exit 2
python -B swarm/M132/lane/gen_rung.py --d 2 --seed 7 --p "$P" --K 14 --cache "$OUT/polys_p${P}_K14.pkl" \
  --out "$OUT/in" --kinds rab,ctl,kill || exit 2
( cd "$OUT/in" && sha256sum -c --ignore-missing "$OLDPWD/swarm/M132/cluster/SHA256SUMS_rung2.txt" ) || exit 4
T=rung2_s7_p${P}_K14_g4
bash qslib/cluster/gen_solve.sh -G g2 -l 2 -t 7200 -o "$OUT" -- "$OUT/in/${T}_kill.ms" "$OUT/in/${T}_ctl.ms"
bash qslib/cluster/gen_solve.sh -G g1 -l 44 -t 160000 -o "$OUT" -- "$OUT/in/${T}_rab.ms"
