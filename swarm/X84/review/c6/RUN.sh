#!/bin/bash
# Fork V5 (late check of X84 REVIEW_3 verdict 5). From the repository root. Cores 12-13, 1 GB.
set -e
R="env SW_CORES=12-13 SW_MEM_GB=1 swarm/sw run X84"
D=swarm/X84/review/c6
$R $D/laurent_probe.py > $D/laurent_probe.txt 2>&1
$R $D/angular_own.py 5 > $D/angular_own_5.txt 2>&1      # writes ang_5.pkl (regenerable)
$R $D/analyse.py 5 > $D/analyse_5.txt 2>&1
$R $D/lin_exact.py > $D/lin_exact.txt 2>&1
$R $D/affine_exact.py > $D/affine_exact.txt 2>&1
# extension (coordinator): line 11 axial point, item (c) entries
$R $D/extra.py > $D/extra.txt 2>&1          # uses ang_5.pkl, ang1_5.pkl from angular_own.py (13 s)
$R $D/affine_r.py > $D/affine_r.txt 2>&1    # 107 s
