#!/bin/bash
# Last updated 2026-11-19 11:27 by M55 (Claude Opus 5.5)
# Reproduce M55's local results from the repository root (about 15 min, < 2.5 GB; link 1 is the cluster request
# L1CERT, swarm/M55/cluster/README.md):
#  1. exact export over Q[h] (M34's exporter path), compared with the committed one;
#  2. K57: M34's ORIGINAL ax0_par.py at 65521, 65519 (set-equal) and 32003 (other pivot path: ideal level);
#  3. chain line files (membership form) rebuilt and checked by independent code;
#  4. links 2-4 (k4v4 | k3v3 = 0; k3v1 | + k4v4 = 0; k4v2 | + k3v1 = 0): two certificates each, flint + Singular, gcd;
#  5. h = 0 at stage 9: export, branch k3v3 = 1/8 empty, chain k4v4, k3v1, k3v2, k4v2 (point certificates).
set -e
R=swarm/M55/runs; W=swarm/M55/work; mkdir -p $W
run() { SW_TIMEOUT=${T:-3000} swarm/sw run M55 "$@" 2>&1 | grep -v '^\[sw\]'; }
# 1
run swarm/M55/ax0_q.py --stage 10 --M 1 --h sym --s 0 --elim 1 --prime 0 --tag m1q_rerun | grep -E 'GUARD|EXPORTED'
.venv/bin/python -c "
import json, lzma
a = json.load(open('$R/m1q_rerun_L10.json')); b = json.loads(lzma.open('$R/m1q_L10.json.xz').read())
print('export identical to the committed one:', all(a[k] == b[k] for k in b if k != 'source'))"
rm -f $R/m1q_rerun_L10.json
# 2
for P in 65521 65519 32003; do
  run swarm/M55/m34_orig.py --stage 10 --h sym --s 0 --elim 1 --tests ay,az,s1,uy3,uz3 --prime $P --tag AX0P2s10 | grep -E 'sha256|ELIM'
  run swarm/M55/k57_check.py $R/m1q_L10.json.xz $W/m34root/swarm/M34/runs/AX0P2s10_p${P}_L10 $P --ideal 3 | tee $R/k57_$P.txt | tail -1
done
# 3
S6=k3v0,k3v1,k3v3,k4v4,k4v0,k4v2,k5v0,k5v1,k6v0,k6v2
run swarm/M55/mkline_mem.py $R/m1q_L10.json.xz $W/L1_k3v3.json k3v3 --vars $S6 > /dev/null
run swarm/M55/mkline_mem.py $R/m1q_L10.json.xz $W/L2_k4v4.json k4v4 --zero k3v3 > /dev/null
run swarm/M55/mkline_mem.py $R/m1q_L10.json.xz $W/L3_k3v1.json k3v1 --zero k3v3,k4v4 > /dev/null
run swarm/M55/mkline_mem.py $R/m1q_L10.json.xz $W/L4_k4v2.json k4v2 --zero k3v3,k4v4,k3v1 > /dev/null
for L in L1_k3v3 L2_k4v4 L3_k3v1 L4_k4v2; do
  .venv/bin/python -c "
import json, sys; a = json.load(open('$W/$L.json')); b = json.load(open('$R/$L.json'))
sys.exit(0 if (a['vars'], a['polys'], a.get('rhs')) == (b['vars'], b['polys'], b.get('rhs')) else 1)" && echo "$L: line file identical"
done
run swarm/M55/lines_check.py $R/m1q_L10.json.xz $R/L1_k3v3.json $R/L2_k4v4.json $R/L2c_k4v4.json $R/L3_k3v1.json $R/L4_k4v2.json | tail -1
# 4 (committed supports; certificates regenerated into $W)
for L in L2_k4v4 L2c_k4v4 L3_k3v1 L4_k4v2; do M55_WORK=$W bash swarm/M55/chain_link.sh $L 400 80 nat rev | grep -E 'RESULT|gcd'; done
run swarm/M55/cert_line.py gcd $W/L2_k4v4.nat.cert.json $W/L2c_k4v4.nat.cert.json --guards '0,1' | tail -2
# 5
run swarm/M55/ax0_q.py --stage 9 --M 1 --h 0 --s 0 --elim 1 --prime 0 --tag h0q | grep -E 'ELIM|EXPORTED'
run swarm/M55/lines_check.py $R/h0q_L9.json $R/H0a_branch.json $R/H0b_k4v4.json $R/H0c_k3v1.json $R/H0d_k3v2.json $R/H0e_k4v2.json | tail -1
for L in H0a_branch H0b_k4v4 H0c_k3v1 H0d_k3v2 H0e_k4v2; do M55_WORK=$W bash swarm/M55/chain_link.sh $L 20 60 nat rev | grep -E 'RESULT'; done
