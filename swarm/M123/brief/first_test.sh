#!/usr/bin/env bash
# M123 brief writer's first test (30 Nov 2026), from the repository root:  bash swarm/M123/brief/first_test.sh
# Everything is mod p = 2147483647 (CLAIM; (1, t, 1) also mod 2147483629). About 1 h on cores 0-7, < 4 GB.
# Memory: an OOM kill inside a swarm/sw run scope stops the whole run with status 143 ('Terminated'): give SW_MEM_GB room.
# Needs swarm/M123/BRIEF.md (swarm/sw run checks the ID). Data go to $O (git-ignored scratch).
set -euo pipefail
B=swarm/M123/brief; O=swarm/M123/scratch/brief; mkdir -p $O/m119
R="swarm/sw run M123"
cc -O2 -o $O/price_series $B/price_series.c -lflint
cc -O2 -o $O/capped $B/capped.c -lflint

# 1. M119's ten stage-10 residual numerators (sha256 f75c7748...), written by the M119 referee's gen_full.py
cp swarm/M119/lane/* $O/m119/
$R swarm/M119/review/incopy.py $O/m119 python3 $PWD/swarm/M119/review/gen_full.py
F=$O/m119/full_residuals.txt

# 2. (AX)(i): M119's degree-18 Macaulay matrix (1560 x 1461, rank 1402) on lines (h, g, s) = P + t Q, as a polynomial
#    matrix in t; power series of preconditioned solutions of z^T A(t) = e_0^T at a random point; Pade reconstruction
#    of the denominators of u.z (u random); their gcd. d_l divides the denominator of every solution z.
$R $B/line_matrix.py $F $O/L1g1.txt 1,0,1 0,1,0                  # (1, t, 1)               M119's PARAMETER_LINE
$R $B/line_matrix.py $F $O/L1g1_p2.txt 1,0,1 0,1,0 2147483629    # the same, second prime
$R $B/line_matrix.py $F $O/Lray112.txt 0,0,0 -1,2,-1/2           # t (-1, 2, -1/2)         M112's point; ILINE7's line
$R $B/line_matrix.py $F $O/LrA.txt 1,3,2 2,-1,3                  # (1,3,2) + t (2,-1,3)    random, base point in D_ell
$R $B/line_matrix.py $F $O/LrB.txt -2,5,1 1,1,-3                 # (-2,5,1) + t (1,1,-3)   random, base point in D_ell
$R $B/line_matrix.py $F $O/L1m2t.txt 1,-2,0 0,0,1                # (1, -2, t)              graph [0ffe66e9] (CLAIM)
$R $B/line_matrix.py $F $O/LM60g.txt 3,-7,2 5,2,11               # (3+5t, -7+2t, 2+11t)    M60's line [1de2d8ff] (CLAIM)
J=$O/jobs.txt; : > $J
for k in 0 1 2; do echo "$O/L1g1.txt 30000 $O/L1g1 $k" >> $J; done
for k in 0 1; do
  echo "$O/Lray112.txt 30000 $O/Lray112 $k" >> $J
  for L in LrA LrB; do echo "$O/$L.txt 40000 $O/$L $k" >> $J; done
  for L in L1m2t LM60g; do echo "$O/$L.txt 16000 $O/$L $k" >> $J; done
done
SW_TIMEOUT=3600 $R $B/run_jobs.py $O/price_series 1 $J                # at most 8 at a time, about 0.2 GB each
printf "%s\n" "$O/L1g1_p2.txt 9000 $O/L1g1_p2 0" "$O/L1g1_p2.txt 9000 $O/L1g1_p2 1" > $O/jobs_p2.txt
SW_TIMEOUT=1200 $R $B/run_jobs.py $O/price_series 7 $O/jobs_p2.txt
for L in L1g1 L1g1_p2 Lray112 LrA LrB L1m2t LM60g; do SW_TIMEOUT=900 $R $B/recon.py $O/$L.K*.txt --out $O/${L}_gcd.txt; done
# a particular solution (rows R only, no mixing): its denominator carries spurious factors
SW_TIMEOUT=900 $R $B/run_bin.py $O/price_series $O/L1g1.txt 1 -1 12000 $O/L1g1.Kneg.txt
SW_TIMEOUT=900 $R $B/recon.py $O/L1g1.Kneg.txt
# a certificate y of degree <= 6 with d = t^7 on (1, t, 1)?  (none: rank 10893 of 10920 rows)
SW_MEM_GB=3 SW_TIMEOUT=1500 $R $B/run_bin.py $O/capped $O/L1g1.txt 6 7

# 3. (ii-a)(b), models only: M120's line system with the slope beta = b/g as the parameter, target column 0.
#    Model 1: stage 15, t_{2..6,1} = 0 (E4's model), line degree 14, targets k^10 s^2 r2 and k^2 s^10 r2.
#    Model 2: stage 15, t_{2,1} = t_{3,1} = 0 (MODELCERT's model), line degree 15, target k^9 s^4 r2.
$R swarm/M120/lane/luprobe.py 1:1 14 $O/m0_L11_14 --raw swarm/M120/lane/raw29.json --zero t2j1,t3j1,t4j1,t5j1,t6j1 --threads 2
$R swarm/M120/lane/luprobe.py 1:1 15 $O/m23_L11_15 --raw swarm/M120/lane/raw29.json --zero t2j1,t3j1 --threads 2
$R $B/beta_matrix.py swarm/M120/lane/raw29.json 14 "k^10*s^2*r2" $O/m0_14.txt --zero t2j1,t3j1,t4j1,t5j1,t6j1
$R $B/beta_matrix.py swarm/M120/lane/raw29.json 14 "k^2*s^10*r2" $O/m0_14b.txt --zero t2j1,t3j1,t4j1,t5j1,t6j1
$R $B/beta_matrix.py swarm/M120/lane/raw29.json 15 "k^9*s^4*r2" $O/m23_15.txt --zero t2j1,t3j1
printf "%s\n" "$O/m0_14.txt 20000 $O/m0_14 0" "$O/m0_14.txt 20000 $O/m0_14 1" > $O/jobs_b.txt
SW_TIMEOUT=3000 $R $B/run_jobs.py $O/price_series 1 $O/jobs_b.txt
for k in 0 1; do SW_MEM_GB=4 SW_TIMEOUT=1800 $R $B/run_bin.py $O/price_series $O/m23_15.txt 1 $k 12000 $O/m23_15.K$k.txt; done  # 1.9 GB each
SW_TIMEOUT=900 $R $B/recon.py $O/m0_14.K*.txt; SW_TIMEOUT=900 $R $B/recon.py $O/m23_15.K*.txt
# polynomial family certificates (d = 1) with cofactors of beta-degree <= K, model 1 (none up to K = 3)
for K in 1 2 3; do SW_MEM_GB=3 SW_TIMEOUT=900 $R $B/run_bin.py $O/capped $O/m0_14.txt $K; done
SW_MEM_GB=3 SW_TIMEOUT=900 $R $B/run_bin.py $O/capped $O/m0_14b.txt 3
