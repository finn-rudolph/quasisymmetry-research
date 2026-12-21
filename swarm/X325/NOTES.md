STATUS 05:21 | now: D1, D2 and 26C committed d565447 READY FOR REVIEW | since last: cached builds and axioms pass, exact P4 witness | next: draft later boxes pending NL1a and NL2a

Use branch X325, lean-pressure/. No inbox yet. The brief gives the dependencies. D1 and D2
share QS/Defs/PressureConic.lean and statements/ThirdSpeedExclusion.md. The proved iff with
22 is QS/Lib/ConicType.lean. Run SW_MEM_GB=4 swarm/sw lean-pressure X325 lake build
QS.Lib.ConicType QS.Proofs.ThirdSpeedExclusion. Only the requested proof placeholder adds sorryAx.
26C uses just regular data and j₂ = 0, keeping B₀₃ free per X158 C and its review lines 226–244.
X313's implementation sets B₀₃ = 0, so retain the extra variable in the lower pivots as X158 did.
For the P4 witness run swarm/sw run X325 swarm/X325/third_witness.py to reproduce third_witness.txt.
