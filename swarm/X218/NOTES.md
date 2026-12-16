STATUS 10:59 | now: checking unrestricted W and terminal columns | since last: verified through Jac | next: compile transfer proofs and audit n_projection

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
