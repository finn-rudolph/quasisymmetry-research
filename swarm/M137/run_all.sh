#!/bin/bash
# M137: regenerate every transcript (from the repository root)
set -u
for f in B B0 U2b U2u U2b0 U2u0 U U1 U10 B2b B2u B2b0 B2u0; do
  SW_MEM_GB=3 SW_TIMEOUT=3000 swarm/sw run M137 swarm/M137/a_fam.py $f > swarm/M137/a_$f.txt 2>&1
done
SW_MEM_GB=3 SW_TIMEOUT=600 swarm/sw run M137 swarm/M137/a_coroll.py > swarm/M137/a_coroll.txt 2>&1
SW_MEM_GB=3 SW_TIMEOUT=900 swarm/sw run M137 swarm/M137/b_cert.py > swarm/M137/b_cert.txt 2>&1
SW_MEM_GB=3 SW_TIMEOUT=900 swarm/sw run M137 swarm/M137/b_zero.py > swarm/M137/b_zero.txt 2>&1
for f in C1 CU CU1 CU10 CU2b CU2u CU2b0 CU2u0 CB CB0 CB2b CB2u CB2b0 CB2u0 CB3b CB3u CB4b CB4u CB4b0 CB4u0; do
  SW_MEM_GB=3 SW_TIMEOUT=3000 swarm/sw run M137 swarm/M137/c_fam.py $f > swarm/M137/c_$f.txt 2>&1
done
for f in CU2b CU2u CU2b0 CU2u0; do
  SW_MEM_GB=3 SW_TIMEOUT=3000 swarm/sw run M137 swarm/M137/c_fam.py $f --omG0 > swarm/M137/c_${f}_g0.txt 2>&1
done
