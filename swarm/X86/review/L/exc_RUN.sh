#!/bin/bash
# Fork L (X86 late check, verdict 12: exceptional fibre, completeness of the 8 solutions). Run from the repository root.
set -e
R="env SW_CORES=14-15 SW_MEM_GB=1 SW_TIMEOUT=1200 swarm/sw run X86"
L=swarm/X86/review/L
$R $L/exc_lim.py P1 2 3 > $L/exc_lim_P1_2-3.txt                    # 169 s
$R $L/exc_lim.py P1 3 5 1 4 > $L/exc_lim_P1_3-5_1-4.txt            # 337 s
$R $L/exc_lim.py P2 2 3 > $L/exc_lim_P2_2-3.txt                    # 173 s
$R $L/exc_elim.py P1_23=$L/exc_lim_P1_2-3.txt > $L/exc_elim_P1_2-3.txt   # 2 s
$R $L/exc_elim.py P1_35=$L/exc_lim_P1_3-5_1-4.txt:@3,5 P1_14=$L/exc_lim_P1_3-5_1-4.txt:@1,4 P1_23=$L/exc_lim_P1_2-3.txt \
   P1_all=$L/exc_lim_P1_2-3.txt+$L/exc_lim_P1_3-5_1-4.txt P2_23=$L/exc_lim_P2_2-3.txt \
   P1_23_H30_DH30_H41=$L/exc_lim_P1_2-3.txt:H30@+$L/exc_lim_P1_2-3.txt:H41 > $L/exc_elim_all.txt   # 2 s
$R $L/exc_elim.py --prop $L/exc_lim_P1_2-3.txt $L/exc_lim_P2_2-3.txt > $L/exc_prop_P1_P2.txt    # 2 s
$R $L/exc_cmp.py $L/exc_lim_P1_2-3.txt 2,3 > $L/exc_cmp_P1_2-3.txt   # 2 s
$R $L/exc_cov.py P1 > $L/exc_cov_P1.txt                              # 3 s
$R $L/exc_ord.py P1 2 3 2/3 5/7 -3 1/2 > $L/exc_ord_P1_2-3.txt       # 8 s
$R $L/exc_ord.py P1 3 5 5 -2/9 1/7 3 -1/2 -4/3 7/2 2/5 > $L/exc_ord_P1_3-5.txt
$R $L/exc_ord.py P2 2 3 2/3 5/7 5 -2/9 > $L/exc_ord_P2_2-3.txt
$R $L/exc_cov.py P2 > $L/exc_cov_P2.txt
