#!/usr/bin/env bash
# Last updated 2026-11-22 00:45 by the brief writer of M66 (Claude Opus 5.5)
# Reproduces the logs of the M66 prior-art test (about 2 min in all). From the repository root.
set -u
R="swarm/sw run M66 swarm/M66/prior/general_pooled.py"
O=swarm/M66/prior
{ SW_TIMEOUT=600 $R exact 8 9 10 11; SEED=2 SW_TIMEOUT=600 $R exact 10
  INV=1 J2="0,2,0,1/2,7/2" SW_TIMEOUT=600 $R exact 8 9 10 11; } 2>&1 | grep -v "^levels" > $O/run1_general_and_inv.txt
for j in "0,2,0,1/2,7/2" "3/2,2,-1/3,1/2,-1/2" "3/2,0,-1/3,1/2,5/2" "0,0,-1/3,1/2,5/2" "3/2,2,-1/3,2,5/2" \
         "0,2,0,1/2,-1/2" "3/2,2,0,1/2,-1/2" "0,2,-1/3,1/2,-1/2" "3/2,2,-1/3,1/2,5/3"; do
  J2="$j" SW_TIMEOUT=300 $R exact 10 2>&1 | grep "^L "; done > $O/run2_special_2jets.txt
for f in real_jet9_a real_jet9_ell; do
  J4=swarm/M36/runs/$f.json FULL=1 SVD=1 DIG=40 SW_TIMEOUT=600 $R exact 9 10 2>&1 | grep -v "^levels" \
    | sed 's/2-jet (P,h,u11,u12,u21)=([^)]*)/2-jet = M36 jet (40 digits)/'; done > $O/run3_m36_jets.txt
Q=2305843009213693921; I=583529827753931384
U=$(python3 -c "q=$Q;i=$I;print(3*i*pow(2,q-2,q)%q)")
run4(){ PRIME=$Q MODBG=1 J2="$1" SW_TIMEOUT=300 $R modp 10 2>&1 | grep "^L " | sed "s|^L 10 modp 2-jet ([^)]*)=([^)]*)|[$2]|"; }
{ echo "prime $Q, i = sqrt(-1) = $I; label = the 2-jet (P, h, u11, u12, u21) chosen mod p"
  run4 "3/2,2,-1/3,1/2,5/2" "generic control"
  run4 "$((2*I % Q)),2,-1/3,1/2,5/2" "P = i h (h = 2)"
  run4 "$(( (Q-2*I) % Q )),2,-1/3,1/2,5/2" "P = -i h (h = 2)"
  run4 "0,0,-1/3,1/2,5/2" "P = h = 0"
  run4 "3/2,2,-1/3,2,5/2" "W = 0 (u12 = h)"
  run4 "3/2,2,0,1/2,-1/2" "S = 0 (u11 = 0, u12 + u21 = 0)"
  run4 "3/2,2,$U,1/2,5/2" "u11 = i s2 (s2 = 3/2), P h generic"
  run4 "0,2,$U,1/2,5/2" "u11 = i s2, P = 0"
  run4 "3/2,2,$(( (Q - U) % Q )),1/2,5/2" "u11 = -i s2 (s2 = 3/2), P h generic"
  run4 "0,0,0,1/2,7/2" "invariant type, h = 0 (P = u11 = 0)"
  run4 "0,0,-1/3,1/2,-1/2" "h = P = 0, s2 = 0, u11 != 0"; } > $O/run4_complex_loci.txt
