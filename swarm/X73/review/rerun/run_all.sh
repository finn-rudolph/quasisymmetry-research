#!/bin/bash
# Referee rerun of the lane checks on a clean copy (git archive HEAD of swarm/X73 in the scratchpad, symlinks to X64, M126, M132).
SP=/tmp/claude-1000/-home-d92-Code-mhd/ce3cb3c6-2a0f-496f-bc52-357754ca67eb/scratchpad
C=$SP/repo/swarm/X73
O=$SP/rerun
cd /home/d92/Code/mhd
run() { local out=$1; shift; local t0=$(date +%s); SW_MEM_GB=2 SW_TIMEOUT=1800 SW_CORES=0-3 swarm/sw run X73 "$@" > $O/$out 2> $O/$out.err; echo "$out exit=$? $(( $(date +%s)-t0 ))s" >> $O/times.txt; }
: > $O/times.txt
run one_slope_certificate.txt $C/one_slope_certificate.py
run constant_curvature_certificate.txt $C/constant_curvature_certificate.py
run small_curvature_certificate.txt $C/small_curvature_certificate.py
run zero_quadrupole.txt $C/zero_quadrupole.py
run curvature_ends_certificate.txt $C/curvature_ends_certificate.py
run first_derivative.txt $C/first_derivative.py
run compatibility_check.txt $C/compatibility_check.py
run fiber_rank.txt $C/fiber_rank.py
run fiber_symmetric.txt $C/fiber_rank.py --point symmetric
run fiber_pstar.txt $C/fiber_rank.py --full --point pstar --prime 67108709
run height_three.txt $C/height_three.py
run constant_curvature.txt $C/constant_curvature.py
run one_slope.txt $C/one_slope.py
echo DONE >> $O/times.txt
