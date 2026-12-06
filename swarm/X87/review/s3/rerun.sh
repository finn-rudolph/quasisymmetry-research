#!/usr/bin/env bash
# Referee rerun (X87 session 3) of the lane's committed scripts on a clean copy (git archive HEAD -> /tmp/x87s3).
# Transcripts and times into swarm/X87/review/s3/rerun/.
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)" || exit 1
C=/tmp/x87s3/swarm/X87
out=swarm/X87/review/s3/rerun
mkdir -p $out
ODD="--set b11=0 --set c21=0 --set c03=0 --set e13=0 --set e31=0 --set g41=0 --set g05=0"
run() { tag=$1; shift; t0=$(date +%s)
  SW_CORES=8-11 SW_MEM_GB=${MEM:-6} SW_TIMEOUT=${TO:-3000} swarm/sw run X87 "$@" > "$out/$tag.txt" 2>&1
  echo "$tag: exit $?, $(( $(date +%s) - t0 )) s" >> "$out/times.txt"; }
: > $out/times.txt
run full_jets $C/full_jets.py 7 --tag full7
run elim_fullg $C/full_elim.py 7 --ix --disc --set c21=0 --tag fullg
run scalar_fullg $C/full_scalar.py fullg7
run elim_exc0 $C/full_elim.py 7 --set X1=0 --set c21=0 --tag exc0_
run elim_exc1 $C/full_elim.py 7 --set X1=1 --set c21=0 --tag exc1_
run elim_excm1 $C/full_elim.py 7 --set X1=-1 --set c21=0 --tag exc-1_
run elim_sym0 $C/full_elim.py 7 --set X1=0 $ODD --tag sym0_
run elim_symnz $C/full_elim.py 5 --ix $ODD --tag symnonzero_
run scalar_symnz $C/full_scalar.py symnonzero_5 --keep-discriminant --out symnonzeroscalar
run reality $C/reality.py
run pole_system $C/pole_system.py 5 --file /tmp/x87s3/ps5.ms
run physical_cert $C/physical_cert.py
run mac_real $C/macaulay_pole.py real 'N^5*ht^9'
run mac_axis $C/macaulay_pole.py axis 'N^4*ht^6'
run full_rank $C/full_rank.py
run exceptional_core $C/exceptional_core.py
run mac_e0closed $C/macaulay_pole.py e0closed 'W^4*ht^6'
run mac_e0open $C/macaulay_pole.py e0open 'W*ht^17'
run exceptional_unit $C/exceptional_unit.py
run mac_e111 $C/macaulay_pole.py e111 1 --depth 6
run mac_e110 $C/macaulay_pole.py e110 'L*ht^10' --depth 6
run unit_resultants $C/unit_resultants.py
run mac_e1main $C/macaulay_pole.py e1main 'S^3*N^3*(12*S^2-4*S*N-16*L*N-9*N^2)^3*ht^8' --depth 6
run slope_signs $C/slope_signs.py
run paired_poles $C/paired_poles.py
run generic_face $C/generic_face.py
run generic_boundary $C/generic_boundary.py
run generic_reduced $C/generic_reduced.py 6
run generic_projection $C/generic_projection.py
run stationary_cert $C/stationary_cert.py
run complex_g0 $C/complex_g0.py
run g0_local $C/g0_local.py
run full_m23 $C/full_m23.py
run finite_mod $C/finite_mod.py
run cluster_return $C/cluster_return.py
echo ALLDONE >> $out/times.txt
