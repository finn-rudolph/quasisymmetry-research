#!/usr/bin/env bash
# M200: the combined three-row build, cold, module by module (one Lean process at a time), on the original route
# (revision ac420cd, built in lean-pressure/scratch/M200_base) or the current one. Run from the repository root:
#   bash lean-pressure/gen/rowlift_build_bench.sh base|new <label> <log>
# The build outputs of the certificate library and of every row module are deleted first (they are regenerable),
# then each module is built with `lake build` in a topological order, so that each call compiles exactly one module;
# gen/rowlift_measure.py records wall, CPU, peak RSS and peak VM per call (lake's own start-up included).
# Sequential on purpose: two big modules side by side can exceed a 4 GiB share (base RowLiftRowN alone: 2.9 GB RSS).
set -euo pipefail
side=${1:?base|new}; label=${2:?label}; log=$(realpath -m "${3:?log}")
root=$(pwd)
shared="QS.Lib.CertPoly QS.Lib.CertCheck QS.Lib.CertSum QS.Lib.CertUnit QS.Lib.CertDeriv QS.Lib.RowLiftSound
  QS.Data.RowLiftBase QS.Lib.RowLiftRates QS.Data.RowLiftJetQ2 QS.Data.RowLiftJetC32 QS.Data.RowLiftJetQ3
  QS.Data.RowLiftJetC43 QS.Data.RowLiftJetC QS.Data.RowLiftJetM QS.Data.RowLiftJetN QS.Lib.RowLiftStepsQ2
  QS.Lib.RowLiftStepsC32 QS.Lib.RowLiftStepsC QS.Lib.RowLiftStepsM"
if [ "$side" = base ]; then
  dir=scratch/M200_base
  rows="QS.Data.RowLiftCertC QS.Lib.RowLiftRowC QS.Data.RowLiftCertM QS.Lib.RowLiftRowM QS.Data.RowLiftCertN QS.Lib.RowLiftRowN"
else
  dir=.
  rows="QS.Lib.RowLiftAltLaurent QS.Data.RowLiftMultC QS.Data.RowLiftLauC QS.Lib.RowLiftRowC QS.Data.RowLiftMultM
    QS.Data.RowLiftLauM QS.Lib.RowLiftRowM QS.Data.RowLiftMultN QS.Data.RowLiftLauN QS.Lib.RowLiftRowN"
fi
b=$root/lean-pressure/$dir/.lake/build
for m in $shared $rows; do
  p=${m//.//}
  rm -f "$b/lib/lean/$p".* "$b/ir/$p".*
done
for m in $shared $rows; do
  swarm/sw lean-pressure M200 lake -d "$dir" env python3 "$root/lean-pressure/gen/rowlift_measure.py" \
    --label "$label $side $m" --log "$log" -- lake -d "$dir" build "$m" > /dev/null 2>&1 || echo "FAILED $m" >> "$log"
done
