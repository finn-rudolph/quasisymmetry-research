#!/bin/bash
# Last updated 2026-11-19 17:20 by M57
# Rerun of M57 (theorem.md): the three chart-B certificates of (AX)(ii-a), stage 10, over Q[h0, g0], their exact checks,
# the exact local bounds and the modular part of Lemma C.  From the repository root:  bash swarm/M57/rerun.sh [W]
# W = work directory (default swarm/M57/work; about 1.5 GB of per-prime files, deleted at the end unless KEEP=1).
# Time: about 1.5 h on 4 cores; memory < 3 GB per process.  Every step runs under swarm/sw run (cores 8-11 of M57).
set -e
W=${1:-swarm/M57/work}
RUN="swarm/sw run M57"
export SW_TIMEOUT=7200
mkdir -p "$W"
declare -A L=([degasc]=176 [nat]=240 [degasc_rev]=240)
declare -A NV=([degasc]=280 [nat]=400 [degasc_rev]=400)
declare -A NH=([degasc]=370 [nat]=500 [degasc_rev]=500)
declare -A NP=([degasc]=64 [nat]=80 [degasc_rev]=90)
for o in degasc nat degasc_rev; do
  $RUN swarm/M57/biv_cert.py swarm/M57/runs/gen.$o.struct.json "$W/bp_$o" --primes 0:${NP[$o]} \
       --L ${L[$o]} --NV ${NV[$o]} --NH ${NH[$o]} --workers 4 | tail -2
  $RUN swarm/M57/recon_biv.py swarm/M57/runs/gen.$o.struct.json "$W/bp_$o" "$W/cert_$o.json" | grep RESULT
  $RUN swarm/M57/verify_flint.py "$W/cert_$o.json" | grep RESULT
  $RUN swarm/M57/verify_sing.py "$W/cert_$o.json" --seconds 7000 | grep RESULT
  $RUN swarm/M57/verify_flint.py "$W/cert_$o.json" --fault N:1000 | grep RESULT || true
  $RUN swarm/M57/verify_sing.py "$W/cert_$o.json" --fault 2000 --seconds 7000 | grep RESULT || true
  sha256sum "$W/cert_$o.json"
done
$RUN swarm/M57/exact_geom.py "$W/cert_degasc.json" "$W/cert_nat.json" "$W/cert_degasc_rev.json"
$RUN swarm/M57/origin_exact.py "$W/cert_degasc.json" "$W/cert_nat.json"
$RUN swarm/M57/closure_check.py "$W/cert_degasc.json" "$W/cert_nat.json" "$W/cert_degasc_rev.json" \
     --prime 2147483647 --LB0 2425 --LBinf 4368
[ "${KEEP:-0}" = 1 ] || rm -rf "$W"/bp_degasc "$W"/bp_nat "$W"/bp_degasc_rev
