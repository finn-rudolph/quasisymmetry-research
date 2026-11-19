#!/bin/bash
# Last updated 2026-11-19 09:19 by M53
# One link of the (AX0_2)(ii) chain: certificates over Q(h) in two column orders for the line system
# runs/ax0/ch_<c>.json (made by mkline_ax0.py; support by cert_line.py support), exact checks, gcd.
# usage: chain_link.sh <c> <N> <nprimes> [order1=nat] [order2=rev]     (repository root; certificates in $W)
set -e
c=$1; N=$2; NP=$3; O1=${4:-nat}; O2=${5:-rev}
R=swarm/M53/runs/ax0; W=${M53_WORK:-$R}; V=$W/vals; mkdir -p $V
run() { SW_TIMEOUT=${T:-3000} swarm/sw run M53 "$@" 2>&1 | grep -v '^\[sw\]'; }
for o in $O1 $O2; do
  [ -f $R/ch_$c.$o.struct.json ] || run swarm/M53/cert_line.py struct $R/ch_$c.json $R/ch_$c.supp.json $R/ch_$c.$o.struct.json --order $o | tail -1
  run swarm/M53/cert_line.py series $R/ch_$c.json $R/ch_$c.$o.struct.json $V/${c}_$o --primes 0:$NP --N $N | tail -1
  run swarm/M53/cert_line.py recon $R/ch_$c.json $R/ch_$c.$o.struct.json $V/${c}_$o $W/ch_$c.$o.cert.json | tail -1
  run swarm/M53/cert_line.py verify $R/ch_$c.json $W/ch_$c.$o.cert.json --control | tail -2
  run swarm/M53/verify2_sing.py $W/ch_$c.$o.cert.json --sys $R/ch_$c.json | tail -1
done
run swarm/M53/cert_line.py gcd $W/ch_$c.$O1.cert.json $W/ch_$c.$O2.cert.json --guards '0,1' | tail -2
