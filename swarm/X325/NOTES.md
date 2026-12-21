STATUS 05:52 | now: 757d2a2 provisional NL1a and 25C, 26′ build | since last: M329 probe passes | next: 25E and proposed 25F per NL2a, then recheck

Use branch X325, lean-pressure/. No inbox yet. The brief gives the dependencies. D1 and D2
share QS/Defs/PressureConic.lean and statements/ThirdSpeedExclusion.md. The proved iff with
22 is QS/Lib/ConicType.lean. Run SW_MEM_GB=4 swarm/sw lean-pressure X325 lake build
QS.Lib.ConicType QS.Proofs.ThirdSpeedExclusion. Only the requested proof placeholder adds sorryAx.
26C uses just regular data and j₂ = 0, keeping B₀₃ free per X158 C and its review lines 226–244.
X313's implementation sets B₀₃ = 0, so retain the extra variable in the lower pivots as X158 did.
For the P4 witness run swarm/sw run X325 swarm/X325/third_witness.py to reproduce third_witness.txt.

Read INBOX through 05:37. Found NL1a d427098 and NL2a 671b3da on swarm. No change to D1, D2 or 26C.
Provisional decisions per NL1a are P5 in 19π and the coefficient definitions in Defs, subject
to orchestrator decision. The generator in gen/conic_fifth.py uses X313's lower adjoints and
checks the packed inputs in the scaled Frenet recursion. Output matches X324's file except
the generator comment. Π includes RegularOn S for the subinterval, so P6 implies Π without
ambient regularity. Call 19π for existence as well as 23F/H to contradict Π.
M329's probe NL2aStatements.lean at 671b3da passed under lake lean in scratch with autoImplicit off.
M329's updated proposal moves the low cubic test out of 25E. I favor the split with 25F.
The worktree can read swarm but its own .git index is mounted read-only for ordinary shell calls.
Use approved Git directly to commit as well as swarm/sw sync X325 (check git status).
