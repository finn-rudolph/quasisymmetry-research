#!/bin/bash
# Fork L (X86 late check, verdict 11): run from the repository root. Cores 14-15, 1 GB.
set -e
R="env SW_CORES=14-15 SW_MEM_GB=1 SW_TIMEOUT=1700 swarm/sw run X86"
L=swarm/X86/review/L
$R $L/cov.py > $L/cov_P1.txt                                   # 7 s
$R $L/ang.py 4 P1 2 3 3 5 1 4 > $L/ang_4_P1_2-3_3-5_1-4.txt     # 15 s
$R $L/ang.py 4 P2 2 3 3 5 1 4 > $L/ang_4_P2_2-3_3-5_1-4.txt     # 19 s
$R $L/ang.py 5 P1 2 3 > $L/ang_5_P1_2-3.txt                     # 13 s
$R $L/ang_solve.py > $L/ang_solve.txt                           # 56 s
$R $L/ang_poles.py > $L/ang_poles.txt                           # 27 s
$R $L/trans.py > $L/trans.txt                                   # 201 s
