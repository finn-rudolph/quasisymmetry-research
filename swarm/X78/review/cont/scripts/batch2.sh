#!/bin/bash
# Referee reruns, batch 2 (copy W; cores 12-13; 2 GB).
W=${W:?set W to a git-archive copy of HEAD (swarm/X78 X75 X73 X64 M126, qslib) with swarm/X78/scratch/res_L6.json}
X=$W/swarm/X78; S=$X/scratch; L=$W/logs2; mkdir -p $L
cd "${REPO:?set REPO to the repository root}"
r() { tag=$1; shift; s=$(date +%s.%N); env PYTHONPATH=$W SW_CORES=12-13 SW_MEM_GB=${M:-2} SW_TIMEOUT=1800 swarm/sw run X78 "$@" > $L/$tag.txt 2>&1; rc=$?; echo "$tag rc=$rc $(echo "$(date +%s.%N)-$s"|bc) s" >> $L/summary.txt; }
# 1. fibre_four, seeded profile, both primes
for p in 65521 65537; do
  r fib_G_$p $X/fibre_ideal.py --prime $p --seed 781337
  r fib_GP_$p $X/fibre_ideal.py --prime $p --psi --seed 781337
  r fib_gb_G_$p $X/fibre_gb.py $S/fibre_${p}_s781337_G_w1.in
  r fib_gb_GP_$p $X/fibre_gb.py $S/fibre_${p}_s781337_GP_w1.in --unit
  r fib_solve_$p $X/fibre_gb.py $S/fibre_${p}_s781337_G_w1.in --mode solve
  r fib_etale_$p $X/fibre_etale.py --prime $p --seed 781337
done
# 2. four-dimensional (t,c,a) section
for p in 65521 65537; do
  r coord4_five_$p $X/torus_level6.py $p five --section coordinate --fix-a --guard --exact --threads 2 --memory 1.4
  r coord4_six_$p $X/torus_level6.py $p six --section coordinate --fix-a --guard --threads 2 --memory 1.4
done
# 3. SL inputs (hash check) and the a=462 sub-section
for p in 65521 65537; do
  r sl_gen_$p $X/line_ideal.py --prime $p --kind pencil --seed 79231 --profile-seed 78361 --extra Psi,Nu,Nv --weight 4
  sha256sum $S/line_pencil_${p}_79231_p78361_Psi_Nu_Nv_g4.in >> $L/summary.txt
  r l4_full_$p $X/line_four_job.py $p full --section fixed_a --span 1 --unit
  r l4_GP_$p $X/line_four_job.py $p GP --section fixed_a --span 1 --unit
  r l4_G_$p $X/line_four_job.py $p G --section fixed_a --span 1
done
# 4. audits
r scalar_audit $X/line6_scalar_audit.py
r proj6_audit $X/proj6_audit.py
echo DONE >> $L/summary.txt
