#!/usr/bin/env bash
# M332: replay every generator of 19π, 23F, 23H and 26C in place, then compare with the committed files and
# the register. Run from the checkout root on a clean lean-pressure/QS/{Data,Defs}. Takes a few minutes.
#   bash swarm/M332/replay.sh            the generators of the conic tests and of 19π
#   bash swarm/M332/replay.sh --m330     also M330's arithmetic (X313's certificates, a few minutes more)
set -euo pipefail
cd "$(dirname "$0")/../.."
export PYTHONDONTWRITEBYTECODE=1
git diff --quiet -- lean-pressure/QS/Data lean-pressure/QS/Defs || { echo "uncommitted data: stop"; exit 2; }
run() { SW_TIMEOUT=1800 swarm/sw run M332 "$@" | grep -E '\.lean |^Fifth|lean [0-9]+ [0-9a-f]{64}' || true; }
if [[ ${1:-} == --m330 ]]; then
    mkdir -p scratch/M332
    swarm/sw run M332 -u swarm/X313/certificates.py --json >scratch/M332/certificates.json
    J=scratch/M332/certificates.json
    for g in projected_cert projected_convert projected_half_convert projected_third_convert; do
        run -u lean-pressure/gen/$g.py $J
    done
    run -u lean-pressure/gen/projected_pole.py
fi
run lean-pressure/gen/conic_fifth.py
for g in conic_lower full_speed half_speed_test conic_pivots full_speed_pivots half_speed_pivots \
         conic_shapes fifth_kinematics fifth_projection fifth_bridge; do
    run lean-pressure/gen/$g.py
done
python3 -I swarm/M332/tools/register_check.py
git diff --stat --exit-code -- lean-pressure/QS/Data lean-pressure/QS/Defs && echo "no change against the committed files"
