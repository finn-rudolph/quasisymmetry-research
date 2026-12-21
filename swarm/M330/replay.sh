#!/usr/bin/env bash
# M330: regenerate the nine harvested data files in order (lean-pressure/CALCULATIONS.md, "X313's ending") and
# compare them with the committed files and the register's sha256. Run from the checkout root.
set -euo pipefail
cd "$(dirname "$0")/../.."
export PYTHONDONTWRITEBYTECODE=1
mkdir -p scratch/M330
swarm/sw run M330 -u swarm/X313/certificates.py --json > scratch/M330/certificates.json
J=scratch/M330/certificates.json
for g in projected_cert projected_convert projected_half_convert projected_third_convert; do
  swarm/sw run M330 -u lean-pressure/gen/$g.py $J | tail -1
done
swarm/sw run M330 -u lean-pressure/gen/projected_pole.py | tail -1
swarm/sw run M330 -u lean-pressure/gen/projected_eval.py L | tail -1
swarm/sw run M330 -u lean-pressure/gen/projected_eval.py B | tail -1
for m in FullSpeedTestCert HalfSpeedTestCert ThirdSpeedExclusionCert FullSpeedTestConvert HalfSpeedTestConvert \
         ThirdSpeedExclusionConvert FullSpeedTestPole ConicFifthSlotsFull ConicFifthSlotsHalf; do
  f=QS/Data/$m.lean
  have=$(sha256sum "lean-pressure/$f" | cut -d' ' -f1)
  row=$(grep -F "| \`$f\` |" lean-pressure/STATEMENTS.md | awk -F'|' '{print $7}' | tr -d ' `')
  [ "$have" = "$row" ] && echo "ok  $f $have" || { echo "DIFF $f $have register $row"; exit 1; }
done
git diff --quiet -- lean-pressure/QS/Data && echo "no change against the committed files"
