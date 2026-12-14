import QS.Lib.PressureInputIdentification

/-! M213, axiom audit of the input row `C₄₃` and of M201's identification. With the stubs of
`QS/Lib/PressureQuarticStage{A,B,PvWN,PvWL}.lean` (the committed state) the last three lines list `sorryAx`; with
`swarm/M213/cluster/proofs.patch` applied, `c43_input` should list only `propext`, `Classical.choice`,
`Quot.sound`. The links (`c43_of_checksS`, `five_C43`), the final comparison (`c43_final`) and the checks of the
pieces list no `sorryAx` in either state, so `a4_check`, `b4_check`, `pvWN_check`, `pvWL_check` are the only
`sorry`s. Run from `lean-pressure/`:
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
