import QS.Lib.PressureInputIdentification

/-! M213, axiom audit of the input row `C₄₃` and of M201's identification. Since 7e428fb (the proofs of
`swarm/M213/cluster/proofs.patch` in `QS/Lib/PressureQuarticStage{A,B,PvWN,PvWL}.lean`) every line lists only
`propext`, `Classical.choice`, `Quot.sound` or fewer (cluster job 33064148 and the workstation with the cluster's
build of those four modules). Before, with `sorry` stubs there, the last three lines listed `sorryAx` and the
others did not. The last line (M201's physical statement, added after the cluster run) lists the same three.
Run from `lean-pressure/`:
`lake env lean cert/M213/Axioms.lean`. -/

#print axioms QS.PressureQuartic.c43_of_checksS
#print axioms QS.PressureQuartic.five_C43
#print axioms QS.PressureQuartic.c43_final
#print axioms QS.PressureQuartic.puN_check
#print axioms QS.PressureQuartic.pvT_check
#print axioms QS.PressureQuartic.pvSum_check
#print axioms QS.PressureQuartic.c43_identified
#print axioms QS.PressureInput.c43_input
#print axioms QS.PressureInput.inputIdentification
#print axioms QS.PressureInput.physical_reduced_identified
