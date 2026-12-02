#!/usr/bin/env bash
# M123 referee, CONES addendum (1 Dec): write the ten cone-plane inputs of the CONES request with the referee's own
# exporter (review/export_ms.py; no code shared with the lane's param_system.py), reweight the guards to 4 with
# qslib.msolve, and compare the sha256 with the inputs the cluster solved (the `out:` lines of the CONES logs).
#
# usage (repository root; PY = a python with python-flint, default .venv/bin/python):
#   bash swarm/M123/review/cones_export.sh RESIDUALS OUTDIR
set -euo pipefail
R=$1; OUT=$2; PY=${PY:-.venv/bin/python}
mkdir -p "$OUT"
LOGS="rounds/R13/cluster_out/M123_CONES/CONES_31055221.txt rounds/R13/cluster_out/M123_CONES/p65519_31055222.txt"
fails=0
one() {   # tag h g s guards
  local tag=$1 p f fz want got
  for p in 65521 65519; do
    f="$OUT/${tag}_p$p.ms"; fz="$OUT/${tag}_p${p}_zg4.ms"
    $PY swarm/M123/review/export_ms.py "$R" a,c "$2" "$3" "$4" c "$f" "$p" --guards "$5" > "$f.txt"
    $PY -B -m qslib.msolve reweight "$f" "$fz" --guards 4 > /dev/null
    got=$(sha256sum "$fz" | cut -d' ' -f1)
    want=$(grep -h -E "^out: .*/${tag}_p${p}_zg4.ms sha256 " $LOGS | sed -E 's/.* sha256 ([0-9a-f]+).*/\1/')
    if [ -n "$want" ] && [ "$got" = "$want" ]; then
      echo "EQUAL   ${tag}_p${p}_zg4.ms $got  ($(sed -E 's/.*; (lint .*)$/\1/' "$f.txt"))"
    else
      echo "DIFFER  ${tag}_p${p}_zg4.ms referee $got cluster ${want:-none}"; fails=$((fails + 1))
    fi
  done
}
one cone_hs 1 a 1 a,c
one cone_g2h 1 "(-2)" a a,c
one cone_g2hp 1 2 a a,c
one cone_g4h 1 "(-4)" a a,c
one cone_3g7h 3 "(-7)" a a,c
one cone_2h3s 3 a 2 a,c
one cone_2g7s a "(-7)" 2 a,c
one cone_s2h 1 a "(-2)" a,c
one cone_v0 1 "4-4*a" a "1-a,a,c"
one cone_M60 "3+5*a" "(-7)+2*a" "2+11*a" "3+5*a,(-7)+2*a,2+11*a,c"
echo "cones_export: $((20 - fails)) of 20 equal"
