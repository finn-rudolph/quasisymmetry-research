#!/bin/bash
# The workstation part of the census, from the repository root:
#   bash rounds/R25/lean_redundancy_census/run_local.sh <census dir>
# <census dir> holds the four files of the cluster job 33917256 (out/ORCH/census/main3/census on the cluster):
# consts.tsv, sizes.tsv, imports.tsv, use_edges.tsv (sha256 in README.md). Writes the tables of this directory.
set -eu
C=$1
D=rounds/R25/lean_redundancy_census
R="env SW_CORES=0-3 SW_MEM_GB=3 swarm/sw run ORCH"
$R $D/costs.py lean-pressure $D/ref_build_times.txt $D/module_costs.txt
$R $D/text_overlap.py lean-pressure $D/module_costs.txt $D/text_overlap.txt
$R $D/analyze_census.py "$C" $D/module_costs.txt lean-pressure $D
$R $D/mentions.py lean-pressure $D/unused_decls.txt $D/modules.txt $D/unused_decls.txt.tmp
mv $D/unused_decls.txt.tmp $D/unused_decls.txt
$R $D/dup_report.py . $D/duplicates.txt $D/text_overlap.txt $D/module_costs.txt $D
