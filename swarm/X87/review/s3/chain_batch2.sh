#!/usr/bin/env bash
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)" || exit 1
out=swarm/X87/review/s3
run() { tag=$1; shift; t0=$(date +%s)
  SW_CORES=8-11 SW_MEM_GB=${MEM:-4} SW_TIMEOUT=2400 swarm/sw run X87 "$@" > "$out/$tag.txt" 2>&1
  echo "$tag ($*): exit $?, $(( $(date +%s) - t0 )) s, $(tail -1 $out/$tag.txt)" >> "$out/chain_times.txt"; }
echo "--- batch 2 (after the depth filter, X1 resampling and lane-free constants)" >> $out/chain_times.txt
run chain_sym0_s1 $out/m23_chain.py sym0_7 5 --seed 1 --x1 0
run chain_sym0_s2 $out/m23_chain.py sym0_7 5 --seed 2 --x1 0
run chain_fullg_s1 $out/m23_chain.py fullg7 5 --seed 1 --complex
run chain_fullg_s2 $out/m23_chain.py fullg7 5 --seed 2 --complex
run chain_exc0_s1 $out/m23_chain.py exc0_7 5 --seed 1 --complex --x1 0
run chain_exc1_s1 $out/m23_chain.py exc1_7 6 --seed 1 --complex --x1 1
run chain_excm1_s2 $out/m23_chain.py exc-1_7 6 --seed 2 --complex --x1 -1
run chain_fullg6_s4 $out/m23_chain.py fullg7 6 --seed 4 --complex
run chain_symnz_s5 $out/m23_chain.py symnonzero_5 5 --seed 5
echo ALLDONE >> $out/chain_times.txt
