#!/usr/bin/env bash
# lemmaFp_check.sh steps without swarm/sw, in the scratch copy
S=swarm/M35/review_checks
cd $S/repo
PY=.venv/bin/python
run() { ( ulimit -v 3000000; PYTHONPATH=swarm/M35 timeout 900 taskset -c 16-19 $PY "$@" 2>&1 ); }
rm -f swarm/M35/runs/engine_L6.pkl swarm/M35/runs/lin_L6.pkl swarm/M35/runs/crossF_K3_NA12_NP11_v0.pkl swarm/M35/runs/engine_L4.pkl swarm/M35/runs/lin_L4.pkl
date
echo "== 1."; run swarm/M35/pline.py 6 | grep -E "^E[46]|Error|assert"
echo "== 2."; run swarm/M35/v1_vacuum.py | tail -1
echo "== 3."; run swarm/M35/v2_symfam.py 6 | tail -1
echo "== 4."; run swarm/M35/lin.py 6 | grep -E "Killing|Error"
date
echo "== 5."; run swarm/M35/cross.py --K 3 --C 2 --emax -9 --NA 12 --NP 11 --tag crossF | tail -1
run swarm/M35/fz2_lemma.py crossF_K3_NA12_NP11_v0.pkl | sed -n '/assertions/,$p'
echo "== 6."; run swarm/M35/rem.py | cut -c1-110
echo "== 7."; run swarm/M35/fz3_check.py 2,3,4,5,6 1 | tail -1
echo "== 8."; run swarm/M35/v3_cartesian.py 2 | tail -1
echo "== 8b."; run swarm/M35/v3_cartesian.py 5 | tail -1
echo "== 9."; run swarm/M35/v4_x36jet.py | tail -1
echo "== 10."; run swarm/M35/v6_solovev.py | tail -1
echo "== 11."; run swarm/M35/v5_crest.py | head -1
date
