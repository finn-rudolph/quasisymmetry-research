#!/usr/bin/env bash
# M197: profiler times of every AngularEight module (warm Mathlib, dependencies built), one `lake lean` each.
# Run from the checkout root:  bash swarm/M197/bench/profile.sh <ID> > swarm/M197/bench/profile.txt
# Reports the per-declaration lines over the profiler threshold ("... took ..."), the cumulative block (elaboration,
# tactic execution, type checking = kernel, ...) and wall time / peak RSS of the whole `swarm/sw` call.
set -uo pipefail
id=${1:?usage: profile.sh <ID>}
mods=(QS/Data/AngularEightData.lean QS/Data/AngularEightMinors.lean QS/Data/AngularEightJets.lean
  QS/Data/AngularEightLead.lean
  QS/Lib/AngularEightPoly.lean QS/Lib/AngularEightMinors.lean QS/Lib/AngularEightJets.lean
  QS/Lib/AngularEightInput.lean QS/Lib/AngularEightDirect.lean QS/Lib/AngularEightFactors.lean
  QS/Lib/AngularEightFactored.lean QS/Lib/AngularEightLink.lean QS/Lib/AngularEightWeights.lean
  QS/Lib/AngularEightTruncated.lean QS/Tests/AngularEightNegative.lean
  QS/Tests/AngularEightTruncatedNegative.lean)
for f in "${mods[@]}"; do
  echo "== $f"
  /usr/bin/time -f "   whole call: wall %e s, user %U s, max RSS %M KB" \
    swarm/sw lean-pressure "$id" lake lean "$f" -- -Dprofiler=true 2>&1 \
    | grep -v '^\[sw\]' \
    | grep -E 'took|whole call|^	(elaboration|tactic execution|type checking|typeclass inference|simp|ring|norm_num|interpretation|import|share common exprs|process pre-definitions|compilation)' \
    | sed 's/^	/   /'
done
