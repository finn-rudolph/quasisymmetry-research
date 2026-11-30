#!/bin/bash
# M120: universal degree of a MODEL of the first-target problem: the ideal of RAW plus the variables ZERO (set to 0).
# The model's ideal contains the real one, so `K_D = 0` for the model implies `K_D = 0` for the real universal ideal
# (mod p): a lower bound for the real universal degree; the model's own degree shows the gap to its line degree.
# Probes D = D0..D1 (lane/lucert_auto.py --probe-only --all-parities) and stops at the first degree with a form.
# Exit status: 0 = a form was found (see the last log: `K_D: dimension N ..; target chosen ..` or `.. but no monomial`);
#              1 = K_D = 0 for every degree D0..D1;  2 = a probe failed (not a result).
# Usage: swarm/M120/lane/model_probe.sh OUT_DIR RAW ZERO D0 D1 [THREADS]
cd "$(dirname "$0")/../../.." || exit 2
OUT=$1; RAW=$2; ZERO=$3; D0=$4; D1=$5; TH=${6:-32}
mkdir -p "$OUT"
for D in $(seq "$D0" "$D1"); do
  python3 swarm/M120/lane/lucert_auto.py univ "$D" "$OUT/D$D" --raw "$RAW" --zero "$ZERO" --threads "$TH" --probe-only --all-parities 2>&1 | tee "$OUT/probe_D$D.log"
  if grep -q "target chosen\|but no monomial" "$OUT/probe_D$D.log"; then echo "MODEL: a form at degree $D (zero: $ZERO)"; exit 0; fi
  grep -q "^RESULT: K_D = 0" "$OUT/probe_D$D.log" || { echo "MODEL: the probe at degree $D failed"; exit 2; }
done
echo "MODEL: K_D = 0 for D = $D0..$D1 (zero: $ZERO)"; exit 1
