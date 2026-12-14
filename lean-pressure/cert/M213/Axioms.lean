import QS.Lib.PressureInputIdentification

/-! M213, axiom audit of the input row `C₄₃` and of M201's identification. With the stubs of
`QS/Lib/PressureQuarticStage{A,B,Pu,Pv}.lean` (the committed state) each line lists `sorryAx`; with
`swarm/M213/cluster/proofs.patch` applied, `c43_input` should list only `propext`, `Classical.choice`,
`Quot.sound`. The links (`c43_of_checksU`, `five_C43`) and the final comparison (`c43_final`) list no `sorryAx` in
either state, so the four stage lemmas are the only `sorry`s. Run from `lean-pressure/`:
`lake env lean cert/M213/Axioms.lean`. -/

#print axioms QS.PressureQuartic.c43_of_checksU
#print axioms QS.PressureQuartic.five_C43
#print axioms QS.PressureQuartic.c43_final
#print axioms QS.PressureQuartic.c43_identified
#print axioms QS.PressureInput.c43_input
#print axioms QS.PressureInput.inputIdentification
