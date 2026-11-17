#!/usr/bin/env bash
# Regression for swarm/M35/theorem.md (Lemma F_p).  Run from the repository root:  swarm/M35/lemmaFp_check.sh
# About 3 minutes, < 2 GB.  Every line printed must end in OK / ALL OK / True.
set -u
run() { SW_MEM_GB=2 SW_TIMEOUT=1800 swarm/sw run M35 "$@" 2>&1; }
rm -f swarm/M35/runs/engine_L6.pkl swarm/M35/runs/lin_L6.pkl swarm/M35/runs/crossF_K3_NA12_NP11_v0.pkl
echo "== 1. engine, levels 1-6 (residual assertions inside)"; run swarm/M35/pline.py 6 | grep -E "^E[46]|Error|assert" 
echo "== 2. vacuum limit = M25's R1"; run swarm/M35/v1_vacuum.py | tail -1
echo "== 3. Fact 1_p"; run swarm/M35/v2_symfam.py 6 | tail -1
echo "== 4. linearisation about the Killing family"; run swarm/M35/lin.py 6 | grep -E "Killing|Error"
echo "== 5. table at the crossing, all parameters symbolic"; run swarm/M35/cross.py --K 3 --C 2 --emax -9 --NA 12 --NP 11 --tag crossF | tail -1
run swarm/M35/fz2_lemma.py crossF_K3_NA12_NP11_v0.pkl | sed -n '/assertions/,$p'
echo "== 6. remainder orders, homogeneity"; run swarm/M35/rem.py | cut -c1-110
echo "== 7. table against the nonlinear conditions"; run swarm/M35/fz3_check.py 2,3,4,5 1 | tail -1
echo "== 8. independent Cartesian check (sympy)"; run swarm/M35/v3_cartesian.py 2 | tail -1
echo "== 9. X36's exact stage-8 jet with pressure"; run swarm/M35/v4_x36jet.py | tail -1
echo "== 10. Solov'ev"; run swarm/M35/v6_solovev.py | tail -1
echo "== 11. redundant component of (C)_4"; run swarm/M35/v5_crest.py | head -1
