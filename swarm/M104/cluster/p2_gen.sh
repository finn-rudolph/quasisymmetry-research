#!/usr/bin/env bash
# M104 generator for the cluster request M104/P2 (swarm/M104/cluster/README.md).
# Last updated 2026-11-26 15:05 by lane M104 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M104/cluster/p2_gen.sh <M97 input dir> <OUT dir>
# Z_0's plane (M97, (AX0) stage 9, core + F1..F4, unknowns squared, x2) at 65521 with the two guard variables zg0, zg1
# weighted 2 (Kummer substitution, K70; sound for [1]):
# 1. checks <M97 dir>/z0_65521_Z0_w2.ms against swarm/M97/cluster/z0_inputs.sha256 (2644417c...); if the file is
#    missing, rebuilds it with Z0GEN's second command (swarm/M97/cluster/README.md) into <OUT> and checks it there;
# 2. writes <OUT>/z0_65521_Z0_w2g2.ms with swarm/M104/prof104.py --rekummer --w zg0=2,zg1=2;
# 3. lints it and checks its sha256 against the workstation's (366b7bb9..., 26 Nov 14:38); exit 1 on any difference.
set -euo pipefail
SRCDIR=$1; OUT=$2
mkdir -p "$OUT"
OUT=$(cd "$OUT" && pwd)
PY=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$(pwd)${PYTHONPATH:+:$PYTHONPATH}"
SRC_EXP=2644417c9c946469fc2a725770c10688ec11ca381e03eae5c7b288a1056463d9
OUT_EXP=366b7bb9cd7a0e6b8669432414f9b96c6767ad68c31894aac563051f3f5dac8d
grep -q "^$SRC_EXP z0_65521_Z0_w2.ms$" swarm/M97/cluster/z0_inputs.sha256 || { echo "p2_gen: hash table changed"; exit 1; }
SRC="$SRCDIR/z0_65521_Z0_w2.ms"
if [ ! -s "$SRC" ]; then
  echo "p2_gen: $SRC missing: rebuilding with Z0GEN's second command (without --pkl: it builds one) into $OUT"
  "$PY" -B swarm/M97/gen_z0.py --p 65521 --out "$OUT" --tests Z0 \
    --kummer e3_1=2,e3_2=2,e3_3=2,e4_2=2,e4_4=2 --ktag w2 --hashes swarm/M97/cluster/z0_inputs.sha256
  SRC="$OUT/z0_65521_Z0_w2.ms"
fi
got=$(sha256sum "$SRC" | cut -c1-64)
[ "$got" = "$SRC_EXP" ] || { echo "SOURCE HASH MISMATCH: got $got, expected $SRC_EXP"; exit 1; }
echo "source z0_65521_Z0_w2.ms sha256 $got OK"
"$PY" -B swarm/M104/prof104.py "$SRC" --par hh,ss --rekummer "$OUT/z0_65521_Z0_w2g2.ms" --w zg0=2,zg1=2 | sed "s#$OUT/##"
"$PY" -m qslib.msolve lint "$OUT/z0_65521_Z0_w2g2.ms" | sed "s#$OUT/##" | tail -2
got=$(sha256sum "$OUT/z0_65521_Z0_w2g2.ms" | cut -c1-64)
[ "$got" = "$OUT_EXP" ] || { echo "OUTPUT HASH MISMATCH: got $got, expected $OUT_EXP"; exit 1; }
echo "z0_65521_Z0_w2g2.ms sha256 $got OK"
