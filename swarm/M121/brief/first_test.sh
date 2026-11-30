#!/usr/bin/env bash
# M121 brief writer's first test (30 Nov 2026), from the repository root:  bash swarm/M121/brief/first_test.sh
# Every probe is mod p = 2147483647 (M120's luprobe.py, unchanged), so every "nothing" below is CLAIM (one prime).
# --zero r2 is needed: M120's line_generators adds a variable r2 even when the system has none (it would only
# inflate the matrices). ABCD_S32=1 stores the dense block in 32 bits. About 10 min in all on 8 cores, < 5 GB.
set -euo pipefail
B=swarm/M121/brief; O=$B/out; P=$B/probe; mkdir -p $O $P
R="swarm/sw run ${SW_ID:-M121}"   # needs swarm/<ID>/BRIEF.md: run it under your own lane ID
# 1. M119's raw stage-10 and stage-11 systems (all rows, top modes eliminated, 1/g = iiG), then M120's json format
#    (1/g cleared row by row; a_kj renamed with its dilation weight k-1 and its z-parity; (h,g,s) -> (b,g,a))
$R $B/gen_raw.py 10 $O/raw10.txt; $R $B/gen_raw.py 11 $O/raw11.txt
$R $B/to_json.py $O/raw10.txt $O/c10.json; $R $B/to_json.py $O/raw11.txt $O/c11.json
# the same stage-10 system with the weights of lp_weights.py (minimal kappa spreads on the line (0,2,1))
$R $B/lp_weights.py $O/raw10.txt 0,2,1
$R $B/to_json.py $O/raw10.txt $O/c10_lp.json 1,1,3,2,2,5,4,3,6,5,5,7,6,6,9,8,7,9
# 2. controls at points (Singular std mod 32003): unit at (0,2,1); not unit at (0,2,0), (1,3,0)
for pt in "0 2 1" "0 2 0" "1 3 0"; do SW_MEM_GB=4 SW_TIMEOUT=700 $R $B/point_unit.py $O/c10.json $pt 32003 600; done
# 3. probes. Lines A:B1:B0 = (h,g,s) = t (B1, B0, A): 1:0:2 = (0,2,1) (M120 E7), 1:0:-4 ~ (0,2,-1/2) (E8),
#    1:2:-4 ~ (-1,2,-1/2) (ILINE7). K_D = 0 at D implies K_D' = 0 for all D' < D (multiply by kappa).
pr() { ABCD_S32=1 SW_MEM_GB=5 SW_TIMEOUT=2400 $R swarm/M120/lane/luprobe.py "$1" "$2" "$P/$3_$2" --raw "$4" --mult 1 --zero r2 --threads 8 $5 | grep -E "RESULT|K_D: total"; }
for L in 1:0:2 1:0:-4 1:2:-4; do pr $L 22 L${L//:/_} $O/c10.json; done      # stage 10, dilation weights
pr 1:0:2 22 S11 $O/c11.json                                                    # stage 11, dilation weights
pr 1:0:2 19 LP $O/c10_lp.json                                                  # stage 10, LP weights
# 4. positive control of the pipeline: the model a30 = a31 = a40 = a41 = a42 = 0 has kappa^a t^c at degree 10
SW_MEM_GB=4 $R swarm/M120/lane/luprobe.py 1:0:2 10 $P/ctl_10 --raw $O/c10.json --mult 1 --zero r2,i2x30,e2x31,i3x40,e3x41,i3x42 --threads 8 | grep -E "RESULT"
# 5. sizes for comparison (no elimination): M120's E7 line system at its certificate degree 18; universal and
#    h0 = 0 plane of the Cauchy system at 18, 20, 22 (c10_h0.json = c10.json with every term containing b dropped)
$R swarm/M120/lane/luprobe.py 0:1 18 $P/szM120 --raw swarm/M120/lane/raw_i_m7_Lm201.json --mult 1 --sizes | grep "abcd probe"
$R $B/h0_json.py $O/c10.json $O/c10_h0.json
for D in 18 20 22; do for F in c10 c10_h0; do $R swarm/M120/lane/luprobe.py univ $D $P/sz_$F --raw $O/$F.json --mult 1 --zero r2 --sizes | grep "abcd probe"; done; done
