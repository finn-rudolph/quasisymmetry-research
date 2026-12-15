import Lean
import QS.Lib.ParticularAlgDisk

open Lean Elab Command

-- Diagnostic only. Use the dependency cases in Lean/Util/CollectAxioms.lean,
-- with a fresh visited set, no imported summaries and no module boundary.
partial def directAudit (env : Environment) (root : Name) : IO Unit := do
  let kernel := env.checked.get
  let mut todo := #[root]
  let mut seen : NameSet := {}
  let mut axioms : NameSet := {}
  while !todo.isEmpty do
    let n := todo.back!
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    let some c := kernel.find? n | throw (IO.userError s!"unresolved {n}")
    match c with
    | .axiomInfo v =>
      axioms := axioms.insert n
      todo := todo ++ v.type.getUsedConstants
    | .quotInfo _ => pure ()
    | .inductInfo v => todo := todo ++ v.type.getUsedConstants ++ v.ctors.toArray
    | .defnInfo v => todo := todo ++ v.type.getUsedConstants ++ v.value.getUsedConstants
    | .thmInfo v => todo := todo ++ v.type.getUsedConstants ++ v.value.getUsedConstants
    | .opaqueInfo v => todo := todo ++ v.type.getUsedConstants ++ v.value.getUsedConstants
    | .ctorInfo v => todo := todo ++ v.type.getUsedConstants
    | .recInfo v => todo := todo ++ v.type.getUsedConstants
  IO.println s!"fresh={axioms.toList} visited={seen.toList.length}"

#eval show CommandElabM Unit from do
  let env ← getEnv
  let names := [`QS.ParticularAlg.Disk.Ring, `QS.ParticularAlg.Disk.Ring.mk]
  for n in names do
    let usual ← liftCoreM (collectAxioms n)
    IO.println s!"{n} usual={usual}"
    directAudit env n
