import FifthBase
open Lean Elab Command

-- Constants used by the fields of Base (the constructor type), outside the generated tables.
run_cmd do
  let env ← getEnv
  for s in [``QS.Fifth.Arithmetic.Speed1.Base.mk, ``QS.Fifth.Arithmetic.Speed2.Base.mk] do
    let some ci := env.find? s | logInfo m!"{s} missing"
    let cs := ci.type.getUsedConstants.filter fun c =>
      !(c.toString.startsWith "QS.Fifth.Arithmetic.Speed1.input_" || c.toString.startsWith "QS.Fifth.Arithmetic.Speed2.input_")
    let mods := cs.filterMap fun c => (env.getModuleIdxFor? c).map fun i => s!"{c} @ {env.header.moduleNames[i.toNat]!}"
    logInfo m!"{s}:\n{"\n".intercalate mods.toList}"
