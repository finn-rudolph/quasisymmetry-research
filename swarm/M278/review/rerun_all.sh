#!/usr/bin/env bash
# Referee rerun of the lane's commands on copies (swarm/M278/review/rerun/), outputs to *.out
cd /home/d92/Code/mhd
export SW_MEM_GB=2
D=swarm/M278/review/rerun
for f in circle0 circle_pairs curve cross_check x31_match res43 points43 cross_check_43 audit_log audit_lift audit_lift2 quad_shear quad_shear_m1
do
  s=$(date +%s)
  swarm/sw run M278 $D/$f.py > $D/$f.out 2>&1; rc=$?
  echo "$f rc=$rc $(( $(date +%s) - s ))s"
done
for a in "4 1" "2/3 3"; do
  s=$(date +%s); swarm/sw run M278 $D/conic_shear.py $a > "$D/conic_shear_${a/\//_}.out" 2>&1; echo "conic_shear $a rc=$? $(( $(date +%s) - s ))s"; done
s=$(date +%s); swarm/sw run M278 $D/cross_check_sigma.py $D/sigma_closed_2_3.json > $D/cross_check_sigma.out 2>&1; echo "cross_check_sigma rc=$? $(( $(date +%s) - s ))s"
s=$(date +%s); swarm/sw run M278 $D/sigma_closed_hp.py $D/sigma_closed_2_3.json > $D/sigma_closed_hp.out 2>&1; echo "sigma_closed_hp rc=$? $(( $(date +%s) - s ))s"
s=$(date +%s); swarm/sw run M278 $D/sinusoid.py 2,3,4 1 3 > $D/sinusoid.out 2>&1; echo "sinusoid rc=$? $(( $(date +%s) - s ))s"
s=$(date +%s); swarm/sw run M278 $D/sinusoid_solve.py "$D/sinusoid_eqs_2,3,4_13.json" 3 > $D/sinusoid_solve.out 2>&1; echo "sinusoid_solve rc=$? $(( $(date +%s) - s ))s"
s=$(date +%s); swarm/sw run M278 $D/sinusoid_p4.py "$D/sinusoid_solved_2,3,4_13.json" > $D/sinusoid_p4.out 2>&1; echo "sinusoid_p4 rc=$? $(( $(date +%s) - s ))s"
s=$(date +%s); swarm/sw run M278 $D/sinusoid_p4_gcd.py > $D/sinusoid_p4_gcd.out 2>&1; echo "sinusoid_p4_gcd rc=$? $(( $(date +%s) - s ))s"
s=$(date +%s); swarm/sw run M278 $D/cross_check_sinusoid.py > $D/cross_check_sinusoid.out 2>&1; echo "cross_check_sinusoid rc=$? $(( $(date +%s) - s ))s"
echo ALLDONE
