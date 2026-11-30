#!/usr/bin/env bash
# M123: probe the Macaulay degrees D = DMIN, DMIN+1, ..., DMAX of one family (lane/affcert.py, mod p, 32-bit dense
# block) and, at the first D where a target lies in the row span, compute the exact certificate (Dixon) and check it
# twice (affcert.py's own exact check, then lane/certcheck.py, standard library only).
#
# usage (repository root; python with python-flint: PY, default python3):
#   bash swarm/M123/lane/auto_cert.sh OUTDIR TAG DMIN DMAX RESIDUALS "PARAMS H G S EPS" [affcert options ...]
# e.g. the line (1, g, 1) with target g^k, k <= 16:
#   bash swarm/M123/lane/auto_cert.sh ../out/M123/LINES 1g1 24 30 full_residuals.txt "t 1 t 1 1" \
#        --weights 4,3,2,2,1,1 --tvar t --tmax 16 --threads 32
# Output: OUTDIR/TAG_D<D>.probe.log per degree, OUTDIR/TAG_D<D>.cert, .log, .check, .sha256.
# Exit status: 0 certificate verified by both checkers; 3 otherwise (no D found, a failed solve or check).
set -u
OUT=$1; TAG=$2; DMIN=$3; DMAX=$4; RES=$5; FAM=$6; shift 6
PY=${PY:-python3}
mkdir -p "$OUT"
read -r PARAMS H G SS EPS <<< "$FAM"
for D in $(seq "$DMIN" "$DMAX"); do
  $PY swarm/M123/lane/affcert.py "$RES" "$PARAMS" "$H" "$G" "$SS" "$EPS" "$D" "$OUT/${TAG}_D$D.cert" --s32 "$@" \
      > "$OUT/${TAG}_D$D.probe.log" 2>&1
  rc=$?
  grep -E "rows,|RESULT" "$OUT/${TAG}_D$D.probe.log"
  if [ $rc -eq 0 ]; then
    echo "== $TAG: a target lies in the row span at D = $D (mod p); exact certificate"
    $PY swarm/M123/lane/affcert.py "$RES" "$PARAMS" "$H" "$G" "$SS" "$EPS" "$D" "$OUT/${TAG}_D$D.cert" --s32 --solve "$@" \
        > "$OUT/${TAG}_D$D.log" 2>&1
    grep -E "RESULT|EXACT|solving" "$OUT/${TAG}_D$D.log"
    [ -f "$OUT/${TAG}_D$D.cert" ] || { echo "== $TAG: no certificate at D = $D"; exit 3; }
    $PY swarm/M123/lane/certcheck.py "$OUT/${TAG}_D$D.cert" "$RES" | tee "$OUT/${TAG}_D$D.check"
    grep -q "^CERTIFICATE OK" "$OUT/${TAG}_D$D.check" || exit 3
    sha256sum "$OUT/${TAG}_D$D.cert" | tee "$OUT/${TAG}_D$D.sha256"
    exit 0
  fi
  [ $rc -eq 1 ] || { echo "== $TAG: probe failed at D = $D (exit $rc)"; exit 3; }
done
echo "== $TAG: no target in the row span up to D = $DMAX (mod p)"
exit 3
