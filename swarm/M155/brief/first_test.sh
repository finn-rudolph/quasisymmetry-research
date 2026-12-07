#!/bin/bash
# M155 brief writer, first test: X75 alternative 1 (pole type (i), h_F != 0, bounded spin) in the canonical chart.
# Run from the repository root:  SW_CORES=6-11 bash swarm/M155/brief/first_test.sh > swarm/M155/brief/first_test.txt
set -e
B=swarm/M155/brief
echo "## 1. First-exponent (indicial) step, dual part t^rho, R = 2 (w0 = 0) and R = 1 (w0 free)"
for R in 2 1; do
  extra=""; [ $R = 2 ] && extra="--w0zero"
  swarm/sw run M155 $B/curve_i.py --indicial $R 1 $extra $B/ind_R$R.pkl | grep -E "clearing|eps-part|^time"
  SW_TIMEOUT=700 swarm/sw run M155 $B/indicial_elim.py $B/ind_R$R.sing 3 | grep -v lead_basis
done
echo "## 2. Finite test (integral exponents, x0 = 1, l0 = R), coefficients through t^N, dl != 0"
swarm/sw run M155 $B/curve_i.py --finite 2 3 --w0zero $B/fin_R2_N3.txt | tail -1
SW_TIMEOUT=700 swarm/sw run M155 $B/finite_std.py $B/fin_R2_N3.txt 600
swarm/sw run M155 $B/curve_i.py --finite 2 4 --w0zero $B/fin_R2_N4.txt | tail -1
SW_TIMEOUT=700 swarm/sw run M155 $B/finite_std.py $B/fin_R2_N4.txt 600
swarm/sw run M155 $B/curve_i.py --finite 2 3 $B/fin_R2w_N3.txt | tail -1
SW_TIMEOUT=700 swarm/sw run M155 $B/finite_std.py $B/fin_R2w_N3.txt 600
swarm/sw run M155 $B/curve_i.py --finite 1 3 $B/fin_R1w_N3.txt | tail -1
SW_TIMEOUT=900 swarm/sw run M155 $B/pivot_std.py $B/fin_R1w_N3.txt 600
echo "## 3. Leading equations with R symbolic (no constraint on R at t^0)"
swarm/sw run M155 $B/curve_i.py --finite sym 0 $B/lead_Rsym.txt | tail -1
cut -c1-160 $B/lead_Rsym.txt
