#!/usr/bin/env bash
# Typecheck the witness locally with the four large cluster results as arguments.
set -euo pipefail
out=lean-pressure/scratch
mkdir -p "$out"
sed -e '/^import QS.Proofs.ClockQuadraticExampleChecks$/cpublic import QS.Lib.ClockQuadraticExample' \
    -e 's/^import QS.Proofs.ConicFifthSlots$/public import QS.Statements.ConicFifthSlots/' \
    -e 's/^import QS.Proofs.FullSpeedTest$/public import QS.Statements.FullSpeedTest/' \
    -e 's/^public theorem PressureP5Rigidity_witness.proof :/public theorem X336probe\n    (hi : zeroRow [(-1, 0), (1, 256^2 + 256^3)] = true) (hr : check = true)\n    (slots : ConicFifthSlots) (full : FullSpeedTest) :/' \
    -e 's/p.p5 inverse rows/p.p5 hi hr/' \
    -e 's/ConicFifthSlots.proof/slots/' -e 's/FullSpeedTest.proof/full/' \
    lean-pressure/QS/Proofs/PressureP5Rigidity_witness.lean > "$out/X336probe.lean"
echo '#print axioms QS.X336probe' >> "$out/X336probe.lean"
SW_MEM_GB=4 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X336 lake lean scratch/X336probe.lean
