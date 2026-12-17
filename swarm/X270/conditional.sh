#!/usr/bin/env bash
# Run from the repository root before the two cluster results arrive.
# Parameterize precisely the three pending kernel results in a scratch copy.
set -euo pipefail
export SW_TIMEOUT=300 SW_MEM_GB=5
swarm/sw lean-pressure X270 lake build QS.Lib.ClockBoundedApply
mkdir -p lean-pressure/scratch
input=lean-pressure/QS/Lib/ClockEndBalanceBounded.lean
out=lean-pressure/scratch/X270Conditional.lean
sed -e '/^import QS.Lib.ClockBoundedCheck/d' \
   -e '/^import QS.Proofs.ClockDiskInputFive/c\import QS.Lib.ClockDiskInputLong\nimport QS.Lib.ClockDiskInputJac\nimport QS.Lib.ClockDiskInputSupport' \
   -e '/^import QS.Lib.ClockBoundedApply/s/^import/public import/' \
   -e '/^\/-- X152 I §4, direct/i\variable (width : Bounded.Width) (tests : Bounded.Tests)\n  (five : PressurePlace.Quintic.checkFive = true)\ninclude width tests five' \
   -e 's/Bounded.width Bounded.tests/width tests/g' \
   -e 's/u.base_five PressurePlace.Quintic.five_identity/u.base_five (fun {_ _} h hr {_} hl => PressurePlace.Quintic.five_of_checks\n      PressurePlace.Quartic.checked_long PressurePlace.Quartic.checked_jac\n      PressurePlace.Quartic.checked_support five h hr hl)/g' \
   -e 's/f\.half_four_raw hr/f.half_four_raw width tests five hr/; s/f\.half_two_raw hr/f.half_two_raw width tests five hr/;s/f\.full_four_raw hr/f.full_four_raw width tests five hr/' \
   -e '/^theorem classify/,$d' "$input" > "$out"
cat >> "$out" <<'EOT'
#print axioms half_four_raw
#print axioms half_two_raw
#print axioms three_quarters_raw
#print axioms full_four_raw
#print axioms half_quartics
#print axioms full_quartic
end Rates.Stationary
#print axioms Bounded.Frame.rows
#print axioms Bounded.Frame.valid
#print axioms Bounded.half_four
#print axioms Bounded.half_two
#print axioms Bounded.three_quarters
#print axioms Bounded.full_four
end QS.ClockCurve.Curve
EOT
swarm/sw lean-pressure X270 lake lean scratch/X270Conditional.lean
