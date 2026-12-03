#!/bin/bash
# M137: regenerate every transcript (from the repository root)
set -u
for f in B B0 U2b U2u U2b0 U2u0 U U1 U10 B2b B2u B2b0 B2u0; do
  SW_MEM_GB=3 SW_TIMEOUT=3000 swarm/sw run M137 swarm/M137/a_fam.py $f > swarm/M137/a_$f.txt 2>&1
done
SW_MEM_GB=3 SW_TIMEOUT=900 swarm/sw run M137 swarm/M137/b_cert.py > swarm/M137/b_cert.txt 2>&1
SW_MEM_GB=3 SW_TIMEOUT=900 swarm/sw run M137 swarm/M137/b_zero.py > swarm/M137/b_zero.txt 2>&1
