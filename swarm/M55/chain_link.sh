#!/bin/bash
# Last updated 2026-11-19 10:58 by M55 (copy of swarm/M53/chain_link.sh; M55 paths; series files deleted after recon
# (M53 referee hygiene); certificates in $W = swarm/M55/runs unless M55_WORK is set)
# One link of the chain: certificates over Q(h) in two column orders for the line system runs/<L>.json (made by
# mkline_mem.py; support by cert_line.py support), exact checks (flint + Singular), gcd with the guard h.
# usage: chain_link.sh <L> <N> <nprimes> [order1=nat] [order2=rev]     (repository root)
set -e
L=$1; N=$2; NP=$3; O1=${4:-nat}; O2=${5:-rev}
R=swarm/M55/runs; W=${M55_WORK:-$R}; V=swarm/M55/work/vals_$L; mkdir -p $V
run() { SW_TIMEOUT=${T:-3000} swarm/sw run M55 "$@" 2>&1 | grep -v '^\[sw\]'; }
for o in $O1 $O2; do
  [ -f $R/$L.$o.struct.json ] || run swarm/M55/cert_line.py struct $R/$L.json $R/$L.supp.json $R/$L.$o.struct.json --order $o | tail -1
  run swarm/M55/cert_line.py series $R/$L.json $R/$L.$o.struct.json $V/$o --primes 0:$NP --N $N | tail -1
  run swarm/M55/cert_line.py recon $R/$L.json $R/$L.$o.struct.json $V/$o $W/$L.$o.cert.json | tail -1
  rm -f $V/${o}_*.npz
  run swarm/M55/cert_line.py verify $R/$L.json $W/$L.$o.cert.json --control | tail -2
  run swarm/M55/verify2_sing.py $W/$L.$o.cert.json --sys $R/$L.json | tail -1
done
rmdir $V 2>/dev/null || true
run swarm/M55/cert_line.py gcd $W/$L.$O1.cert.json $W/$L.$O2.cert.json --guards '0,1' | tail -2
