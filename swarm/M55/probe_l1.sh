#!/bin/bash
# Last updated 2026-11-19 11:02 by M55 (Claude Opus 5.5)
# Order probe for link 1 (gate): for each column order, struct (if missing), series at ONE prime (index 1, N), per-prime
# reconstruction (deg D, factors mod p, size); series files deleted afterwards. usage: probe_l1.sh N order1 order2 ...
set -u
R=swarm/M55/runs; W=swarm/M55/work/ser; mkdir -p $W
N=$1; shift
run() { SW_TIMEOUT=${T:-3000} swarm/sw run M55 "$@" 2>&1 | grep -v '^\[sw\]'; }
for o in "$@"; do
  [ -f $R/L1_k3v3.$o.struct.json ] || run swarm/M55/cert_line.py struct $R/L1_k3v3.json $R/L1_k3v3.supp.json $R/L1_k3v3.$o.struct.json --order $o | tail -1
  [ -f $W/L1_${o}_2147483629.npz ] || run swarm/M55/cert_line.py series $R/L1_k3v3.json $R/L1_k3v3.$o.struct.json $W/L1_$o --primes 1:2 --N $N | tail -1
  run swarm/M55/pp_degree.py $W/L1_${o}_2147483629.npz | cut -c1-600
done
