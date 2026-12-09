#!/bin/bash
# M172 referee copy of swarm/M172/run_all.sh (outputs to swarm/M172/review/rerun/): rerun all 23 certificates and all negative controls of M152 and M155 with the pivot guard (repository root).
# Usage: swarm/M172/run_all.sh m152_certs|m152_controls|m155_certs_controls|m155_m152_controls
# The commands are those of the lanes (M152 NOTES.md l. 67, M155 work/run_final.sh); only the agent id is M172.
export SW_CORES=0-3 SW_MEM_GB=2 SW_TIMEOUT=3600
clean() { sed -i 's|[^ ]*/m15[25]ctl[a-z0-9_]*/|TMP/|g; s|'"$PWD"'/||g' "$@"; }
C=swarm/M152/cert
CERTS152="$C/static_M148_prop2.json $C/static_M146_6.4_scaling.json $C/static_M148_prop3_side1_w1.json $C/static_M148_prop3_side1_w2.json $C/static_M148_prop3_side1_w3.json $C/static_M148_prop3_side2_w1.json $C/static_M148_prop3_side2_w2.json $C/static_M148_prop3_side2_w3.json $C/dreg_a5f03b8f_first.json $C/curve_ii_alt2.json $C/curve_ii_full.json"
ROWS152="R3_H04:u^5 R0_Xi:a^3*omF R0_Xi:t^2*c*d*v^2*a^2 R0_Xi:t^2*c*d*v^2*a^2 R0_Xi:t^2*c*d*v^2*a^2 R0_Xi:t^2*c*d*u^2*a^2 R0_Xi:t^2*c*d*u^2*a^2 R0_Xi:t^2*c*d*u^2*a^2 D_v:ti*ci*di*a^2 R1_W12:a^5 R1_W12:a^5"
case $1 in
  m152_certs)          # all eleven M152 certificates, full checker output
    out=swarm/M172/review/rerun/check_all.txt
    swarm/sw run M172 swarm/M152/check.py $C/*.json > $out 2>&1; clean $out ;;
  m152_controls)       # M152: as is, row and certificate perturbations, 36 exploits (35 wrong certificates + rule probe)
    out=swarm/M172/review/rerun/controls.txt
    swarm/sw run M172 swarm/M152/controls.py $CERTS152 $ROWS152 --exploits > $out 2>&1; clean $out ;;
  m155_m152_controls)  # the same controls against M155's checker (controls_m152_copy.py)
    out=swarm/M172/review/rerun/controls_m152_final.txt
    swarm/sw run M172 swarm/M155/controls_m152_copy.py $CERTS152 $ROWS152 --exploits > $out 2>&1; clean $out ;;
  m155_certs_controls) # all twelve M155 certificates, then controls_m155.py (as in M155 work/run_final.sh)
    D=swarm/M155/cert
    out=swarm/M172/review/rerun/check_all_m155.txt
    : > $out
    for f in alt1_R1_first_exponent alt1_R1_finite alt1_R2_first_exponent alt1_R2_finite alt1_R4_3_sqrt_first_exponent alt1_R4_3_sqrt_finite alt1_R2_sqrt_first_exponent alt1_R2_sqrt_finite_W2ne1 alt1_R2_sqrt_finite_W0p1 alt1_R2_sqrt_finite_W0m1 alt3_first_exponent alt3_finite; do
      /usr/bin/time -f "  $f: wall %e s, max rss %M KB" swarm/sw run M172 swarm/M155/check.py $D/$f.json 2>&1 | grep "^PASS\|^FAIL\|wall" >> $out
    done
    T='R1_W12:ti*c^3'
    swarm/sw run M172 swarm/M155/controls_m155.py --certs $D/alt1_R2_first_exponent.json:$T $D/alt1_R1_first_exponent.json:$T $D/alt1_R2_finite.json:$T $D/alt1_R1_finite.json:$T $D/alt1_R4_3_sqrt_first_exponent.json:$T $D/alt1_R2_sqrt_first_exponent.json:$T $D/alt1_R4_3_sqrt_finite.json:$T $D/alt1_R2_sqrt_finite_W2ne1.json:$T $D/alt1_R2_sqrt_finite_W0p1.json:$T $D/alt3_first_exponent.json:$T $D/alt3_finite.json:$T > swarm/M172/review/rerun/controls_m155_final.txt 2>&1
    clean swarm/M172/review/rerun/controls_m155_final.txt $out ;;
  *) echo "usage: $0 m152_certs|m152_controls|m155_certs_controls|m155_m152_controls"; exit 2 ;;
esac
echo "DONE $1"
