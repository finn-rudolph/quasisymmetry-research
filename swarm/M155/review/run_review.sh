#!/bin/bash
# M155 referee: the independent re-derivation, from the repository root.  Writes review/rederive.txt.
# Order: twisted rows (Singular) -> first-exponent equations (fe.py) -> eliminants (fe_elim.py) -> finite equations
# (finite.py) -> comparison with check.py's equations (compare_dump.py) -> closings (close.py / pivot.py + close_piv.py)
set -u
R=swarm/M155/review
C=swarm/M155/cert
run() { SW_CORES=0-11 SW_MEM_GB=4 SW_TIMEOUT=1800 swarm/sw run M155 "$@" 2>&1; }
out=$R/rederive.txt
: > $out
log() { echo "### $*" >> $out; /usr/bin/time -f "    (wall %e s, max rss %M KB)" bash -c "SW_CORES=0-11 SW_MEM_GB=4 SW_TIMEOUT=1800 swarm/sw run M155 $*" >> $out 2>&1; }
log $R/twist_rows.py
for c in R1 R2 S43 S2 III; do log $R/fe.py $c; done
log $R/fe_elim.py R1
log $R/fe_elim.py R2
log $R/fe_elim.py S43
log $R/fe_elim.py S2
G=$(python3 -c "import json; c=json.load(open('$C/alt3_first_exponent.json')); print([s for s in c['steps'] if s['op']=='exponent_identity'][0]['target'])")
log $R/fe_elim.py III rows=Du,De,Da "g=$G"
log $R/fe_elim.py III
for c in R1 R2 S43 S2nz S2p1 S2m1 III; do log $R/finite.py $c prec; done
log $R/compare_dump.py $C/alt1_R1_first_exponent.json $R/fe_R1.json fe
log $R/compare_dump.py $C/alt1_R2_first_exponent.json $R/fe_R2.json fe
log $R/compare_dump.py $C/alt1_R4_3_sqrt_first_exponent.json $R/fe_S43.json fe
log $R/compare_dump.py $C/alt1_R2_sqrt_first_exponent.json $R/fe_S2.json fe
log $R/compare_dump.py $C/alt3_first_exponent.json $R/fe_III.json fe
log $R/compare_dump.py $C/alt1_R1_finite.json $R/fin_R1.json no xlw
log $R/compare_dump.py $C/alt1_R2_finite.json $R/fin_R2.json no xlw
log $R/compare_dump.py $C/alt1_R4_3_sqrt_finite.json $R/fin_S43.json no xlW
log $R/compare_dump.py $C/alt1_R2_sqrt_finite_W2ne1.json $R/fin_S2nz.json no xlW
log $R/compare_dump.py $C/alt1_R2_sqrt_finite_W0p1.json $R/fin_S2p1.json no xlW
log $R/compare_dump.py $C/alt1_R2_sqrt_finite_W0m1.json $R/fin_S2m1.json no xlW
log $R/compare_dump.py $C/alt3_finite.json $R/fin_III.json no XMW
log $R/close.py R2 hyp=dl
log $R/close.py S43 hyp=dl,w0 gb=3
log $R/close.py S2p1 hyp=dl gb=3
log $R/close.py S2m1 hyp=dl gb=3
log $R/pivot.py R1 hyp=dl units=dl
log $R/close_piv.py R1 gb=3.8
mkdir -p scratch/M155_review && mv $R/piv_R1.json scratch/M155_review/   # 33 MB, regenerable
log $R/pivot.py S2nz "hyp=dl,w0,w0^2-1" units=dl,w0
log $R/close_piv.py S2nz gb=3
log $R/pivot.py III hyp=dl,x0 units=dl,x0 avoid=x0,w0
log $R/close_piv.py III gb=3.8
log $R/residues_III.py
echo DONE >> $out
