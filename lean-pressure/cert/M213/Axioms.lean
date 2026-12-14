import QS.Lib.PressureInputIdentification

/-! M213, axiom audit of the input row `C₄₃` and of M201's identification. Since 7e428fb (the proofs of
`swarm/M213/cluster/proofs.patch` in `QS/Lib/PressureQuarticStage{A,B,PvWN,PvWL}.lean`) every line lists only
`propext`, `Classical.choice`, `Quot.sound` or fewer (cluster job 33064148 and the workstation with the cluster's
build of those four modules). Before, with `sorry` stubs there, the last three lines listed `sorryAx` and the
others did not. The last line (M201's physical statement, added after the cluster run) lists the same three.
M220: since the keyed route replaced M213's four heavy checks, `c43_input` comes from `c43_identified_keys` (its line
below replaces M213's `c43_identified`, now `QS.PressureQuartic.M213Replay.c43_identified` in the cluster replay
`cert/M220/RouteM213.lean`, which prints its axioms); the keyed route's own audit is `cert/M220/Axioms.lean`.
Run from `lean-pressure/`:
`lake env lean cert/M213/Axioms.lean`. -/

#print axioms QS.PressureQuartic.c43_of_checksS
#print axioms QS.PressureQuartic.five_C43
#print axioms QS.PressureQuartic.c43_final
#print axioms QS.PressureQuartic.puN_check
#print axioms QS.PressureQuartic.pvT_check
#print axioms QS.PressureQuartic.pvSum_check
#print axioms QS.PressureQuartic.c43_identified_keys
#print axioms QS.PressureInput.c43_input
#print axioms QS.PressureInput.inputIdentification
#print axioms QS.PressureInput.physical_reduced_identified
