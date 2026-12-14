import QS.Lib.PressureInputIdentification
import QS.Lib.PressureQuarticKeyChecks

/-! M220, axiom audit of the keyed route for the input row `C₄₃`: the links (`c43_of_keys`), the keyed checks, the
assembly `c43_identified_keys`, and the statements that use it (`c43_input`, M201's `inputIdentification` and
physical statement). Every line should list only `propext`, `Classical.choice`, `Quot.sound` or fewer. Outside `QS/`,
so `check.sh` does not build it; it needs only the ordinary build. Run from `lean-pressure/`:
`lake env lean cert/M220/Axioms.lean`. -/

#print axioms QS.PressureQuartic.c43_of_keys
#print axioms QS.PressureQuartic.xlT_check
#print axioms QS.PressureQuartic.paL3_check
#print axioms QS.PressureQuartic.mn2_check
#print axioms QS.PressureQuartic.bKey_checks
#print axioms QS.PressureQuartic.wN_check
#print axioms QS.PressureQuartic.c43_identified_keys
#print axioms QS.PressureInput.c43_input
#print axioms QS.PressureInput.inputIdentification
#print axioms QS.PressureInput.physical_reduced_identified
