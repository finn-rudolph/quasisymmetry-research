#!/bin/bash
# Last updated 2026-11-19 09:19 by M53
# Reproduce M53 Theorem 2 ((AX0_2)(ii), stage 10, all h != 0) from the repository root: ~25 min, < 1 GB.
# 1. exact export over Q (M34's exporter path, ax0/ax0_q.py), compared with the committed one;
# 2. exact target check (ax0/targets_check.py);
# 3. the six links of the chain (line files rebuilt and compared; committed supports and structures), each with two
#    column orders, both exact checks (flint, Singular) and the gcd of the two denominators.
set -e
R=swarm/M53/runs/ax0; W=${M53_WORK:-/tmp/m53_ax0}; mkdir -p $W
run() { SW_TIMEOUT=3000 swarm/sw run M53 "$@" 2>&1 | grep -v '^\[sw\]'; }
run swarm/M53/ax0/ax0_q.py --stage 10 --M 2 --h sym --s 0 --elim 1 --prime 0 --tag m2q | grep -E 'GUARD|EXPORTED'
cmp <(xz -dc $R/m2q_L10.json.xz) $R/m2q_L10.json && echo "export identical to the committed one"; rm -f $R/m2q_L10.json
run swarm/M53/ax0/targets_check.py $R/m2q_L10.json.xz $R/m2sym_p65521_L10_ay.ms | tail -2
z=""
for c in k4v4 k3v3 k4v2 k3v1 k5v1 k6v2; do
  zo=""; [ -n "$z" ] && zo="--zero ${z#,}"
  run swarm/M53/mkline_ax0.py $R/m2q_L10.json.xz $W/ch_$c.json $c $zo > /dev/null
  .venv/bin/python -c "import json,sys; a=json.load(open('$W/ch_$c.json')); b=json.load(open('$R/ch_$c.json'));
sys.exit(0 if (a['vars'], a['polys']) == (b['vars'], b['polys']) else 1)" && echo "link $c: line file identical"
  z="$z,$c"
done
M53_WORK=$W bash swarm/M53/chain_link.sh k4v4 600 170 degasc_r1 degasc_lex
M53_WORK=$W bash swarm/M53/chain_link.sh k3v3 600 120 nat degasc
for c in k4v2 k3v1 k5v1; do M53_WORK=$W bash swarm/M53/chain_link.sh $c 300 80 nat rev; done
M53_WORK=$W bash swarm/M53/chain_link.sh k6v2 200 60 nat rev
