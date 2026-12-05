#!/usr/bin/env bash
# Late check of X84 REVIEW_3 V6 and V7 (addendum 2 of REVIEW_3). From anywhere; runs from the repo root, cores of X84.
cd "$(dirname "$0")/../../../.." || exit 1
R="env SW_MEM_GB=2 swarm/sw run X84"
D=swarm/X84/review/c5
# V6: contraction test on both raw tables (2-3 s each), denominators, own-engine samples (24 runs, 5-7 s each)
for e in review lane; do $R $D/V6_contract.py $e > $D/V6_contract_$e.txt 2>&1; done
$R $D/V6_dens.py > $D/V6_dens.txt 2>&1
$D/V6_own_runs.sh > $D/V6_own_runs.txt 2>&1
# V7: bounded chart in the own engine at orders 4 and 5 (42-44 s each)
for o in 4 5; do $R $D/V7_bounded.py $o > $D/V7_bounded_$o.txt 2>&1; done
# V7: X86 fork E's weight-four identity and Gamma at six more positions (1 s each), Gamma comparison
for cd in "5/2 -7/3" "-4 11/5" "13/7 2/9" "1/3 8" "-9/4 -5/6" "7 3/11"; do
  set -- $cd; $R swarm/X86/review/E/own_double.py $1 $2 2>&1
done > $D/V7_own_double_more_full.txt
.venv/bin/python $D/V7_gamma_check.py $D/V7_own_double_more_full.txt swarm/X86/review/E/own_double_2_3.txt \
  swarm/X86/review/E/own_double_3_7.txt > $D/V7_gamma_check.txt
# V7: dense-chart identity at six rates (3 s each; order 5 at r = 2, 11 s)
for a in "2 4" "2 5" "-3 4" "1/2 4" "5 4" "7/3 4" "-2/5 4"; do
  set -- $a; $R $D/V7_dense.py $1 $2 2>&1 | grep "^r =\|E H30\|time"
done > $D/V7_dense_runs.txt
