#!/bin/bash
# final transcripts (repository root): all M155 certificates, then the M155 controls with every certificate
C=swarm/M155/cert
out=swarm/M155/work/check_all_m155.txt
: > $out
for f in alt1_R1_first_exponent alt1_R1_finite alt1_R2_first_exponent alt1_R2_finite alt1_R4_3_sqrt_first_exponent alt1_R4_3_sqrt_finite alt1_R2_sqrt_first_exponent alt1_R2_sqrt_finite_W2ne1 alt1_R2_sqrt_finite_W0p1 alt1_R2_sqrt_finite_W0m1 alt3_first_exponent alt3_finite; do
  /usr/bin/time -f "  $f: wall %e s, max rss %M KB" swarm/sw run M155 swarm/M155/check.py $C/$f.json 2>&1 | grep "^PASS\|^FAIL\|wall" >> $out
done
T='R1_W12:ti*c^3'
swarm/sw run M155 swarm/M155/controls_m155.py --certs $C/alt1_R2_first_exponent.json:$T $C/alt1_R1_first_exponent.json:$T $C/alt1_R2_finite.json:$T $C/alt1_R1_finite.json:$T $C/alt1_R4_3_sqrt_first_exponent.json:$T $C/alt1_R2_sqrt_first_exponent.json:$T $C/alt1_R4_3_sqrt_finite.json:$T $C/alt1_R2_sqrt_finite_W2ne1.json:$T $C/alt1_R2_sqrt_finite_W0p1.json:$T $C/alt3_first_exponent.json:$T $C/alt3_finite.json:$T > swarm/M155/work/controls_m155_final.txt 2>&1
sed -i 's|/tmp/m155ctl_[a-z0-9_]*/|TMP/|g; s|'"$PWD"'/||g' swarm/M155/work/controls_m155_final.txt $out
echo FINAL DONE
