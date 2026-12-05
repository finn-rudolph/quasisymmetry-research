#!/bin/bash
# c7: late check of the ratios F/(VL) = -1/3, 1/4, 1 on p = 2 delta, 1 < p < 2 (X84 REVIEW_3 Addendum 3, Next steps).
# From the repository root. Cores 0-3, 1 GB. Times go to TIMES.txt. The .pkl files are regenerable (ang.py writes them).
set -e
R="env SW_CORES=0-3 SW_MEM_GB=1 swarm/sw run X84"
D=swarm/X84/review/c7
C6=swarm/X84/review/c6
: > $D/TIMES.txt
run() { out=$1; shift; s=$(date +%s); $R "$@" > $D/$out 2>&1; echo "$out: $(( $(date +%s) - s )) s" >> $D/TIMES.txt; }
run ang_plain.txt $D/ang.py 5                    # own s -> 0 angular polynomials, c, d, V symbolic; ang_plain.pkl
run ang_reflect.txt $D/ang.py 5 reflect          # reflected orientation; ang_reflect.pkl
run ratios_plain.txt $D/ratios.py plain          # the three ratios at s = 0, o and k symbolic
run ratios_reflect.txt $D/ratios.py reflect
run ratios_plain_fp_1_97.txt $D/ratios.py plain fp=1/97      # low-order identities off the ratios (samples)
run ratios_plain_fp_-2_89.txt $D/ratios.py plain fp=-2/89
run lam_exact.txt $D/lam_exact.py                # lambda_B exact in L (every s), all profiles
run lin_exact_rerun.txt $C6/lin_exact.py         # Addendum 3 inputs: base models exact in L, F
run affine_exact_rerun.txt $C6/affine_exact.py   # Addendum 3 inputs: unrestricted-speed identities exact in L, U
