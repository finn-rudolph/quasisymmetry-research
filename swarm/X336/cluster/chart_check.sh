#!/usr/bin/env bash
# Compare all the chart tables used in the quadratic reduction with the original definitions.
set -euo pipefail
out=lean-pressure/scratch
mkdir -p "$out"
{
    cat <<'LEAN'
module
public import QS.Lib.ClockQuadraticExample
@[expose] public section
namespace QS.Quartic.Ellipse
open QS.Cert Tables PressureInput
noncomputable section
namespace Prior
LEAN
    git show 258c29327aab11d1539d7085d245d966472bcb54:lean-pressure/QS/Proofs/QuarticRigidityChart.lean |
        sed -n '/^def rates /,/^variable /{ /^variable /!p; }'
    cat <<'LEAN'
end Prior
example : rates = Prior.rates := rfl
example : consts = Prior.consts := rfl
example : sig = Prior.sig := rfl
example : tau = Prior.tau := rfl
#print rates
#print consts
#print sig
#print tau
end
end QS.Quartic.Ellipse
namespace QS.ClockQuadraticExample
open PressureInput
example : zeroRow [(-1, 0), (1, 256^2 + 256^3)] = true := by decide +kernel
set_option maxHeartbeats 6000000 in
theorem degree_two : columns 2 (terminalO 2 inputs second 2) = true := by decide +kernel
#print axioms degree_two
end QS.ClockQuadraticExample
LEAN
} > "$out/X336chart.lean"
SW_MEM_GB=4 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X336 lake lean scratch/X336chart.lean
