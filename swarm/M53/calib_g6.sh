#!/bin/bash
# Last updated 2026-11-19 09:03 by M53
# Reproduce M53 Theorem 1 (chart B of (AX)(ii-a), stage 10, line g0 = 6): from the repository root, ~4 min, < 1 GB.
# 1. rebuild the plane system (X37 build) and the line file, compare its sha256 with the committed one;
# 2. with the committed support and pivot structures: power series mod 160 primes, Pade, CRT -> certificates nat, rev;
# 3. exact checks: cert_line.py verify (flint) and verify2_sing.py (Singular, rows rebuilt via X37 lift.generators);
# 4. gcd of the two denominators (expected: t^4, t = h0).
set -e
R=swarm/M53/runs; W=${M53_WORK:-$R/vals_s}; mkdir -p $W
run() { SW_TIMEOUT=1800 swarm/sw run M53 "$@" 2>&1 | grep -v '^\[sw\]'; }
run swarm/M53/prior/build_q.py $W/planeB_Q.json | head -1
run swarm/M53/mkline_iia.py $W/planeB_Q.json $W/g6.json 0 1 6 0
.venv/bin/python -c "import json,sys; a=json.load(open('$W/g6.json')); b=json.load(open('$R/g6.json'));
same = (a['param'], a['vars'], a['polys']) == (b['param'], b['vars'], b['polys']); print('rebuilt rows identical to $R/g6.json:', same); sys.exit(0 if same else 1)"
for o in nat rev; do
  rm -f $W/s_g6${o}_*.npz
  run swarm/M53/cert_line.py series $R/g6.json $R/g6.$o.struct.json $W/s_g6$o --primes 0:160 --N 700 | tail -1
  run swarm/M53/cert_line.py recon $R/g6.json $R/g6.$o.struct.json $W/s_g6$o $W/g6.$o.cert.json | tail -2
  run swarm/M53/cert_line.py verify $R/g6.json $W/g6.$o.cert.json --control | tail -3
  run swarm/M53/verify2_sing.py $W/g6.$o.cert.json --sys $R/g6.json --x37 0,1,6,0 | tail -5
done
run swarm/M53/cert_line.py gcd $W/g6.nat.cert.json $W/g6.rev.cert.json --guards '0,1;6,16'
