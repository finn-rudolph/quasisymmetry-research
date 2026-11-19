#!/bin/bash
# Last updated 2026-11-19 09:09 by M53
# One link of the (AX0_2)(ii) chain: certificates over Q(h) in two column orders for the line system
# runs/ax0/ch_<c>.json (made by mkline_ax0.py; its support by cert_line.py support), exact checks, gcd.
# usage: chain_link.sh <c> <N> <nprimes> [order2=rev]      (from the repository root)
set -e
c=$1; N=$2; NP=$3; O2=${4:-rev}
R=swarm/M53/runs/ax0; V=swarm/M53/runs/vals_ax0; mkdir -p $V
run() { SW_TIMEOUT=${T:-3000} swarm/sw run M53 "$@" 2>&1 | grep -v '^\[sw\]'; }
for o in nat $O2; do
  [ -f $R/ch_$c.$o.struct.json ] || run swarm/M53/cert_line.py struct $R/ch_$c.json $R/ch_$c.supp.json $R/ch_$c.$o.struct.json --order $o | tail -1
  run swarm/M53/cert_line.py series $R/ch_$c.json $R/ch_$c.$o.struct.json $V/${c}$o --primes 0:$NP --N $N | tail -1
  run swarm/M53/cert_line.py recon $R/ch_$c.json $R/ch_$c.$o.struct.json $V/${c}$o $R/ch_$c.$o.cert.json | tail -2
  run swarm/M53/cert_line.py verify $R/ch_$c.json $R/ch_$c.$o.cert.json --control | tail -2
  run swarm/M53/verify2_sing.py $R/ch_$c.$o.cert.json --sys $R/ch_$c.json | tail -2
done
run swarm/M53/cert_line.py gcd $R/ch_$c.nat.cert.json $R/ch_$c.$O2.cert.json --guards '0,1' | tail -4
