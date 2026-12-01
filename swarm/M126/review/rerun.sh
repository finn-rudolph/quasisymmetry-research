#!/usr/bin/env bash
# Rerun of the lane's Section-9 commands on a copy of its code (referee of M126).
SP=/tmp/claude-1000/-home-d92-Code-mhd/ce3cb3c6-2a0f-496f-bc52-357754ca67eb/scratchpad
C=$SP/lanecopy/code
export TMPDIR=$SP/tmp; mkdir -p $TMPDIR
cd /home/d92/Code/mhd
run() { local t0=$(date +%s); echo "=== $*"; SW_MEM_GB=1 SW_TIMEOUT=900 swarm/sw run M126 "$@" > "$SP/rerun_out/$(basename "$1" .py)${2:+_$2}${3:+_$3}.txt" 2>&1; local rc=$?; echo "rc=$rc time=$(( $(date +%s) - t0 ))s"; }
mkdir -p $SP/rerun_out
run $C/theorem4_check.py
run $C/rigidity_cert.py 11 p0
run $C/rigidity_cert.py 11 p1
run $C/rigidity_cert.py 11 hyp
run $C/rigidity_cert.py 11 axi
for m in 5 6 7 8 9 10 12 13; do run $C/rigidity_cert.py $m p0; done
run $C/q0_kernel.py 11
run $C/q0_kernel.py 12
run $C/sym_cert.py
for x in cx cx2 cx3 cx4; do run $C/rigidity_cert.py 11 $x; done
run $C/sym_extra.py 11
for j in B A C D E H T; do run $C/sym_rigidity.py 12 $j; done
run $C/sym_rigidity.py 11 A
run $C/sym_rigidity.py 13 B
run $C/r4_test.py
run $C/rigidity_random.py 12
run $C/toroidal_check.py
run $C/multipole_sym.py
run $C/multipole_sym5.py
run $C/multipole_exc_check.py
run $C/xpoint_sym.py
run $C/xpoint_lin.py
run $C/multipole_lin.py
run $C/thin_tube.py
run $C/thin_tube2.py
run $C/total_torsion_check.py
run $C/thin_tube_num.py
run $C/small_w.py
run $C/thin_tube3.py
run $C/thin_tube4.py
run $C/thin_tube4_num.py
run $C/shear_exact.py
run $C/shear_num.py
run $C/thm10_num.py
run $C/check_riccati.py
run $C/first_order_rank.py
run $C/nbhd_symbol.py
run $C/thin_tube7.py
run $C/thin_tube5.py
run $C/thin_tube6.py
run $C/thin_tube5_num.py
run $C/detuned_family.py
run $C/check_hyperbolic_form.py
run $C/reduce4.py
run $C/check_complex_solution.py
run $C/test_helical.py
run $C/test_level4.py
run $C/check_firstorder.py
run $C/level4.py
echo ALLDONE
