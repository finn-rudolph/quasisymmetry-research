#!/bin/bash
W=${W:?set W to a git-archive copy of HEAD (swarm/X78 X75 X73 X64 M126, qslib) with swarm/X78/scratch/res_L6.json}
L=$W/logs; cd $REPO
run() { env PYTHONPATH=$W SW_CORES=12-13 SW_MEM_GB=2 SW_TIMEOUT=${T:-1200} swarm/sw run X78 "$@"; }
gen() { tag=$1; shift; s=$(date +%s.%N); run $W/swarm/X78/torus_level6.py "$@" --seconds 0 > $L/$tag.gen 2>&1; rc=$?; echo "$tag gen rc=$rc $(echo "$(date +%s.%N)-$s"|bc) s" >> $L/summary.txt; }
solve() { s=$(date +%s.%N); T=$(( $3 + 120 )) run -m qslib.msolve run $2 --timeout $3 --mode g1 --threads 2 --linalg 44 --out $2.ref.out --head 200 > $L/$1.solve 2>&1; rc=$?; echo "$1 solve rc=$rc $(echo "$(date +%s.%N)-$s"|bc) s: $(grep -E 'UNIT|BASIS|NO ANSWER' $L/$1.solve | head -1)" >> $L/summary.txt; }
S=$W/swarm/X78/scratch
gen tower_coord_65521 65521 tower --top 8 --section coordinate
solve tower_coord_65521 $S/torus_coordinate_65521_tower8_guard0.in 600
gen tower_prod_65537 65537 tower --top 8
solve tower_prod_65537 $S/torus_product_65537_tower8_guard0.in 600
gen tower_coord_65537 65537 tower --top 8 --section coordinate
solve tower_coord_65537 $S/torus_coordinate_65537_tower8_guard0.in 600
echo DONE1b >> $L/summary.txt
