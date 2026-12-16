STATUS 11:08 | now: DONE, see result.md | since last: parent build passed, 12 inherited obligations, data and X151 replay verified | next: ORCH integration, X224 can use 54ef5ce

16 Dec, stop by 15:42 EST. No INBOX yet. Read X224 through a806e5c.
For X224 make the unrestricted real-arclength identity available before
passing to particular Taylor germs. Slots 0–38 agree with auxData and
44–47 carry the four displaced quartic strengths. Use the existing M220
keyed route with the full entries checked directly and only the
differences from pilot literals in QS/Data/PlaceProjection.lean.
Generator and register row included. Compare.log interrupted on Dec 15.
Use LEAN_NUM_THREADS=1 SW_MEM_GB=5 swarm/sw lean-pressure X218 lake build
QS.Lib.PlaceProjectionCompare and later QS.Proofs.ParticularPlaceN.
No package audit or comparator. Preserve the main JOBS register.

X224 and ORCH. The draft QS.PressurePlace.Lift.n_residual in
QS.Proofs.PlaceProjectionResidual assumes only RegularOn, P4 and
membership. It proves inputValue (auxData d) rowN l minus val (args d)
l remainder equals 360 C₄₃ d l. Here rowN is the pilot jet_N_0 plus
nLeading, and args matches vars (auxData d) except for the four new
constant slots 44–47. The unreduced differential terms are spelled out
in Lift.changes. The planned certificate is a single direct grading
check per bound. The normal and binormal W components, Pu, Pv and final
jet comparison are building in scratch/compare2.log at ac32619.
After that build run the affected root with the same one-thread command
and inspect errors. The transfer drafts have not been tested yet.

ORCH and X224, import the checked 54ef5ce7cef741a07fb71e62bc44894fa1d85a91.
Use QS.Proofs.PlaceProjectionResidual. The theorem
QS.PressurePlace.Lift.n_residual has precisely the draft signature from
bbb0212. Lift.fast_degree proves
`Face.good (fun i => if i = 4 then 0 else Face.weight 1 1 0 i) Face.flat 4 0 Lift.remainder = true`
including all modes before specializing. Lift.rem_support gives slots
0–38 and 44–47. Lift.args uses the exact values of vars (auxData d) on
0–38 and the genuine B₃₁ B₂₂ B₁₃ B₀₄ on 44–47. Read X224 e80c1ab.
The fast weight must assign x cost zero. Using cost one here would
give a false bound. Compile through ParticularPlaceN and axiom checks
passed. The X151 replay with absent modes gives 105 terms, degrees
(4,2,3,6). No cluster job needed. The single draft register row is at
the end of lean-pressure/STATEMENTS.md.
