import FifthBase
open Lean Elab Command

-- The statement proved is the frozen constant from QS.Statements.ConicFifthSlots.
example : QS.Fifth.BaseCheck → QS.ConicFifthSlots := QS.Fifth.of_base
#check @QS.Fifth.of_base
run_cmd do
  let env ← getEnv
  for n in [``QS.ConicFifthSlots, ``QS.Pressure.FifthValues.H, ``QS.Pressure.FifthSlots, ``QS.Fifth.of_base,
            ``QS.Pressure.P5, ``QS.Pressure.Q, ``QS.Pressure.shape] do
    match env.getModuleIdxFor? n with
    | some i => logInfo m!"{n} is declared in module {env.header.moduleNames[i.toNat]!}"
    | none => logInfo m!"{n} is declared in this file"
#print axioms QS.Fifth.of_base
