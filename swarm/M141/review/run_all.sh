#!/usr/bin/env bash
# M141 referee: regenerate the review outputs (cores 8-11, 3 GB; about 15 min in all).
cd "$(dirname "$0")/../../.."
R=swarm/M141/review
run() { SW_CORES=8-11 SW_THREADS=1 SW_TIMEOUT=2400 swarm/sw run M141 "$@"; }
run $R/generic_rank.py 7 40 20 > $R/generic_rank_p7.txt 2>&1
run $R/generic_rank.py 13 40 10 > $R/generic_rank_p13.txt 2>&1
run $R/pcurv.py 13 rounds/R16/cluster_out/M141_C13b/merged_other.json swarm/M141/lane/scratch/x31_p13.json swarm/M141/lane/runs/hel_enum_p13.json --random 300 > $R/pcurv_p13.txt 2>&1
run $R/pcurv.py 11 rounds/R16/cluster_out/M141_C11b/merged_other.json --random 300 > $R/pcurv_p11.txt 2>&1
run $R/pcurv_identity.py 7 20000 40 > $R/pcurv_identity_p7.txt 2>&1
for s in 1 2 3; do run $R/hel_direct.py $s; done > $R/hel_direct_out.txt 2>&1
run $R/hel_resolve.py > $R/hel_resolve_out.txt 2>&1
run $R/hel_nonsym.py > $R/hel_nonsym_out.txt 2>&1
run $R/split_class.py 13 rounds/R16/cluster_out/M141_C13b/merged_other.json $R/c13b_other > $R/split_c13b.txt 2>&1
echo DONE
