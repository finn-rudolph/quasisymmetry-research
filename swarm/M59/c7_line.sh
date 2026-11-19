#!/bin/bash
# Last updated 2026-11-19 17:45 by M59
# Closure on the curve C7 = (3h - 4s)(4h + 3s)(32h^5 + 32h^3 + 48h^2 s + 3s): one-parameter certificates over Q(t)
# (M53's line tool cert_line.py, M57's identical copy) for the line system work/c7_<name>.json (mkline59.py):
# structs, series mod NP primes, recon, flint check (cert_line verify --control), Singular check (M53's verify2_sing.py),
# gcd over Q of the denominators with the guard polynomials.
# usage (repository root): bash swarm/M59/c7_line.sh <name> <N> <NP> '<guards>' <order1> <order2> [...]
set -e
n=$1; N=$2; NP=$3; G=$4; shift 4
R=swarm/M59/runs; W=swarm/M59/work; V=$W/vals_c7; mkdir -p $V
run() { SW_TIMEOUT=${T:-7200} swarm/sw run M59 "$@" 2>&1 | grep -v '^\[sw\]'; }
certs=""
for o in "$@"; do
  [ -f $R/c7_$n.$o.struct.json ] || run swarm/M57/cert_line.py struct $W/c7_$n.json $R/c7_$n.supp.json $R/c7_$n.$o.struct.json --order $o | tail -1
  run swarm/M57/cert_line.py series $W/c7_$n.json $R/c7_$n.$o.struct.json $V/${n}_$o --primes 0:$NP --N $N | tail -1
  run swarm/M57/cert_line.py recon $W/c7_$n.json $R/c7_$n.$o.struct.json $V/${n}_$o $W/c7_$n.$o.cert.json | tail -1
  run swarm/M57/cert_line.py verify $W/c7_$n.json $W/c7_$n.$o.cert.json --control | tail -2
  run swarm/M53/verify2_sing.py $W/c7_$n.$o.cert.json --sys $W/c7_$n.json | tail -1
  certs="$certs $W/c7_$n.$o.cert.json"
done
run swarm/M57/cert_line.py gcd $certs --guards "$G" | tail -4
