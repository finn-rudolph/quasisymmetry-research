#!/bin/bash
# Last updated 2026-11-19 15:29 by M57
# Rerun of M57 (theorem.md): the three chart-B certificates of (AX)(ii-a), stage 10, over Z[h0, g0], their exact checks
# (flint, Singular, faults), the exact local bounds and the modular part of Lemma C, and the controls K57, K64.
# From the repository root:  bash swarm/M57/rerun.sh [W]
# W = work directory (default swarm/M57/work; about 1.6 GB of per-prime files and certificates; the per-prime files are
# deleted at the end unless KEEP=1).  Time: about 1.5-2 h on cores 8-11; every process < 1 GB (Singular checks < 0.8 GB).
# The per-prime engine is deterministic (seeded per prime index): a rerun gives the same certificates; compare the
# content hashes with runs/manifest.json.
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
  $RUN swarm/M57/verify_sing.py "$W/cert_$o.json" --seconds 7000 --rss 2.5 | grep RESULT
  $RUN swarm/M57/verify_flint.py "$W/cert_$o.json" --fault N:1000 | grep RESULT || true      # must FAIL
  $RUN swarm/M57/verify_sing.py "$W/cert_$o.json" --fault 2000 --seconds 7000 --rss 2.5 | grep RESULT || true   # must FAIL
done
$RUN swarm/M57/manifest.py "$W/cert_degasc.json" "$W/cert_nat.json" "$W/cert_degasc_rev.json"
# Lemma C: exact local bounds, then the modular part at three primes, then Singular's resultant at random points
$RUN swarm/M57/exact_geom.py "$W/cert_degasc.json" "$W/cert_nat.json" "$W/cert_degasc_rev.json"
$RUN swarm/M57/origin_exact.py "$W/cert_degasc.json" "$W/cert_nat.json"
$RUN swarm/M57/lemma_c_check2.py "$W/cert_degasc.json" "$W/cert_nat.json"
for P in 2147483647 2147483587 536870909; do
  $RUN swarm/M57/closure_check.py "$W/cert_degasc.json" "$W/cert_nat.json" "$W/cert_degasc_rev.json" \
       --prime $P --LB0 2425 --LBinf 4368 --save "$W/cc"
done
$RUN swarm/M57/control/res_xcheck.py "$W/cert_degasc.json" "$W/cert_nat.json" "$W/cert_degasc_rev.json" \
     "$W/cc_S12_536870909.npz" "$W/cc_S13_536870909.npz" 3
$RUN swarm/M57/factor_modp.py "$W/cert_degasc.json" 2147483647 2147483629 1000003
# K57: second engine (M50's e50) against M31's export at two points
$RUN swarm/M57/control/k57_point.py 5 -23
$RUN swarm/M57/control/k57_point.py -7 11 2147483587
# K64: stage-9 chart-B plane: D9 mod 2147483587 must be divisible by the stage-9 eliminant on g0 = 6
$RUN swarm/M57/control/build_plane.py 9 "$W/planeB9_Q.json"
cmp <(python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(json.dumps([d['rows'], d['guard']]))" "$W/planeB9_Q.json") \
    <(python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(json.dumps([d['rows'], d['guard']]))" swarm/M57/control/planeB9_Q.json)
$RUN swarm/M57/biv_cert.py swarm/M57/control/gen9.degasc.struct.json "$W/bp9" --plane swarm/M57/control/planeB9_Q.json \
     --Donly --primes 2:3 --L 476 --NV 1000 --NH 1000
$RUN swarm/M57/control/elim_line.py swarm/M57/control/gen9_g6.json 2147483587 "$W/elim9_g6.npz" --seconds 3000
$RUN swarm/M57/control/k64_check.py "$W/bp9/bp_2147483587.npz" "$W/elim9_g6.npz" "$W/bp_degasc/bp_2147483587.npz" \
     "$W/bp_nat/bp_2147483587.npz" "$W/bp_degasc_rev/bp_2147483587.npz"
[ "${KEEP:-0}" = 1 ] || rm -rf "$W"/bp_degasc "$W"/bp_nat "$W"/bp_degasc_rev "$W"/bp9
