#!/bin/sh
# X128 brief writer, first test. Run from the repository root; about 4 min in all (cores 12-15, < 2 GB).
# Transcripts: brief/germ_bridge.txt, raw_vs_frozen.txt, w11_identity.txt, runs/*.txt.
set -e
B=swarm/X128/brief
R=$B/runs
mkdir -p $R lean/scratch
# 1. Statement: a germ form of CurvePoleCells implies the frozen statement (Lean, kernel-checked; scratch copy).
cp $B/germ_bridge.lean lean/scratch/X128.lean
swarm/sw lean X128 lake lean scratch/X128.lean > $B/germ_bridge.txt 2>&1   # expect the axioms line, nothing else
# 2. Rows: X88's raw W12, W21 against the frozen jet rows R1_W12, R2_W21; raw W11 in the frozen field ideal.
swarm/sw run X128 $B/raw_vs_frozen.py > $B/raw_vs_frozen.txt 2>&1
swarm/sw run X128 $B/w11_identity.py > $B/w11_identity.txt 2>&1
# 3. The M158 referee's two-chart fan with frozen rows only: S, C3, W11 = D(eta) - D_e, P+-1 = R1 +- t R2.
ROWS_A="S,g:c,g:d;C3;W11;P+1;P-1"
for ch in A Az0 Ax0; do
  FAN_TMO=120 swarm/sw run X128 swarm/X116/brief/run_fan_frozen.py $ch "$ROWS_A" $R/${ch}_frozenpol.json > $R/${ch}_frozenpol.txt 2>&1
done
swarm/sw run X128 $B/e1_all.py A $R/A_frozenpol.json "$ROWS_A" > $R/A_frozenpol_E1.txt 2>&1
swarm/sw run X128 $B/e1_all.py Az0 $R/Az0_frozenpol.json "$ROWS_A" > $R/Az0_frozenpol_E1.txt 2>&1
ROWS_M4="Lin,S;C3;W11;P+1;P-1"
for ch in xz z; do
  FAN_TMO=120 swarm/sw run X128 swarm/M158/review/run_fan.py $ch "$ROWS_M4" $R/${ch}_frozenpol.json > $R/${ch}_frozenpol.txt 2>&1
  .venv/bin/python $B/m4_classify.py $R/${ch}_frozenpol.json > $R/${ch}_frozenpol_classify.txt
done
swarm/sw run X128 $B/e1_all.py xz $R/xz_frozenpol.json "$ROWS_M4" > $R/xz_frozenpol_E1.txt 2>&1
# 4. D(C3) added in chart M4 (does not remove the two type-(iii) quadrupole pieces).
FAN_TMO=120 swarm/sw run X128 $B/run_fan_m4_extra.py xz "$ROWS_M4;DC3" $R/xz_frozenpol_DC3.json > $R/xz_frozenpol_DC3.txt 2>&1
# Comparison runs, not rerun here: the M158 referee's raw-row runs swarm/M158/review/runs/fan_{A,xz}.txt (rows S, raw
# C3, raw W11, P+-1) and the X116 brief writer's frozen runs without polarization swarm/X116/brief/runs/*_frozen.txt.
