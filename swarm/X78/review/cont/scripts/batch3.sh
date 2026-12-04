#!/bin/bash
W=${W:?set W to a git-archive copy of HEAD (swarm/X78 X75 X73 X64 M126, qslib) with swarm/X78/scratch/res_L6.json}
L=$W/logs3; mkdir -p $L; cd $REPO
run() { env PYTHONPATH=$W SW_CORES=12-13 SW_MEM_GB=2 SW_TIMEOUT=${T:-1200} swarm/sw run X78 "$@"; }
gen() { tag=$1; shift; s=$(date +%s.%N); run $W/swarm/X78/torus_level6_sym.py "$@" --seconds 0 > $L/$tag.gen 2>&1; rc=$?; echo "$tag gen rc=$rc $(echo "$(date +%s.%N)-$s"|bc) s" >> $L/summary.txt; }
solve() { s=$(date +%s.%N); T=$(( $3 + 120 )) run -m qslib.msolve run $2 --timeout $3 --mode g1 --threads 2 --linalg 44 --out $2.ref.out --head 200 > $L/$1.solve 2>&1; rc=$?; echo "$1 solve rc=$rc $(echo "$(date +%s.%N)-$s"|bc) s: $(grep -E 'UNIT|BASIS|NO ANSWER' $L/$1.solve | head -1)" >> $L/summary.txt; }
S=$W/swarm/X78/scratch
for p in 65521 65537; do
  gen sym_five_prod_$p $p five --top 8
  solve sym_five_prod_$p $S/torus_sym_product_${p}_five8_guard0.in 600
  gen sym_five_coord_$p $p five --top 8 --section coordinate
  solve sym_five_coord_$p $S/torus_sym_coordinate_${p}_five8_guard0.in 600
done
echo DONE3 >> $L/summary.txt
