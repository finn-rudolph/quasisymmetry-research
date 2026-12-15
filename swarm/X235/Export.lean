import Lean.Environment

/- Standalone diagnostic for lean --run, outside both packages.
   No calls to collectAxioms, to its extension or to the project checker. -/

open Lean

namespace Audit

-- IDs are assigned using Lean Name equality. The first field in the JSON array
-- is for display only. The rest are the actual string and numeric components.
private def label (n : Name) : String := Id.run do
  let mut parts := #[]
  let mut p := n
  while !p.isAnonymous do
    match p with
    | .str q s => parts := parts.push (toJson s); p := q
    | .num q i => parts := parts.push (toJson i); p := q
    | .anonymous => break
  return (Json.arr (parts.push (toJson (toString n))).reverse).compress

private def checkpoint (msg : String) : IO Unit := do
  IO.println s!"{← IO.monoMsNow} ms {msg}"
  (← IO.getStdout).flush

-- Scan all private module tables, even those outside the project. Remember
-- every position of a repeated name, including the first. No use of printed
-- names or of const2ModIdx to establish uniqueness.
abbrev Location := Nat × Nat
abbrev Duplicates := Std.HashMap Name (Array Location)

private def inventory (h : EnvironmentHeader) (out : IO.FS.Handle) : IO Duplicates := do
  let mut first : Std.HashMap Name Location := {}
  let mut dups : Duplicates := {}
  unless h.modules.size == h.moduleData.size && !h.isModule do
    throw (IO.userError "expected a complete private environment")
  for i in [:h.modules.size] do
    let m := h.modules[i]!
    let d := h.moduleData[i]!
    unless m.hasData && m.importAll && d.constants.size == d.constNames.size do
      throw (IO.userError s!"incomplete import {m.module}")
    out.putStrLn s!"M\t{i}\t{label m.module}\t{d.constNames.size}"
    let project := (`QS).isPrefixOf m.module
    for j in [:d.constNames.size] do
      let n := d.constNames[j]!
      if project then
        if let .str stmt "proof" := n then
          let ci := d.constants[j]!
          let matchesStmt := ci.isTheorem && ci.type == mkConst stmt
          out.putStrLn s!"P\t{i}\t{label n}\t{matchesStmt}"
      if let some loc := first[n]? then
        dups := dups.insert n ((dups.getD n #[loc]).push (i, j))
      else
        first := first.insert n (i, j)
  out.putStrLn s!"I\t{first.size}\t{dups.size}"
  return dups

-- Separate Lean 4.36 CollectAxioms' direct edges from the additional
-- declaration data and from mutual def/theorem/opaque source annotations.
private def edges (ci : ConstantInfo) : String × Array (Array Name) := Id.run do
  let ty := ci.type.getUsedConstants
  match ci with
  | .axiomInfo _  => return ("ax", #[ty, #[], #[], #[]])
  | .defnInfo d   => return ("def", #[ty, d.value.getUsedConstants, #[], group d.all])
  | .thmInfo t    => return ("thm", #[ty, t.value.getUsedConstants, #[], group t.all])
  | .opaqueInfo o => return ("opaque", #[ty, o.value.getUsedConstants, #[], group o.all])
  | .quotInfo _   => return ("quot", #[#[], #[], ty.push `Eq, #[]])
  | .inductInfo v => return ("ind", #[ty, v.ctors.toArray, group v.all, #[]])
  | .ctorInfo v   => return ("ctor", #[ty, #[], #[v.induct], #[]])
  | .recInfo v    =>
    let mut more := v.all.toArray
    for r in v.rules do more := (more.push r.ctor) ++ r.rhs.getUsedConstants
    return ("rec", #[ty, #[], more, #[]])
where
  group (ns : List Name) : Array Name := if ns == [ci.name] then #[] else ns.toArray

structure Queue where
  ids : Std.HashMap Name Nat := {}
  names : Array Name := #[]

-- Keep the queue uniquely owned as it grows. Each name gets one slot.
private def enqueue (q : Queue) (ns : Array Name) : Queue × String := Id.run do
  let mut ids := q.ids
  let mut names := q.names
  let mut refs := #[]
  for n in ns do
    if let some i := ids[n]? then
      refs := refs.push (toString i)
    else
      refs := refs.push (toString names.size)
      ids := ids.insert n names.size
      names := names.push n
  return (⟨ids, names⟩, ",".intercalate refs.toList)

private def emit (q : Queue) (i modIdx : Nat) (ci : ConstantInfo)
    (tag : String) (out : IO.FS.Handle) : IO Queue := do
  let (kind, batches) := edges ci
  let mut q := q
  let mut row := s!"{tag}\t{i}\t{modIdx}\t{label ci.name}\t{kind}\t{ci.isUnsafe}\t{ci.isPartial}"
  for batch in batches do
    let (q', refs) := enqueue q batch
    q := q'
    row := row ++ "\t" ++ refs
  out.putStrLn row
  return q

private def walk (env : Environment) (roots : Array Name) (out : IO.FS.Handle) : IO Unit := do
  let k := env.checked.get
  let dups ← inventory env.header out
  checkpoint s!"inventory, {dups.size} duplicate names"
  let (initial, rootIds) := enqueue {} roots
  out.putStrLn s!"R\t{rootIds}"
  let mut q := initial
  let mut i := 0
  while i < q.names.size do
    let n := q.names[i]!
    let some ci := k.find? n | throw (IO.userError s!"unresolved dependency {label n} at {i}")
    let some owner := env.getModuleIdxFor? n | throw (IO.userError s!"unowned {n}")
    unless ci.name == n do throw (IO.userError s!"wrong name at {i}")
    -- Repeated declarations must be compatible theorems here. Check
    -- finalizeImport's first owner / last theorem behavior against the kernel.
    if let some locs := dups[n]? then
      unless locs[0]!.1 == owner.toNat do throw (IO.userError s!"unexpected owner of {n}")
      for j in [:locs.size] do
        let (m, pos) := locs[j]!
        let alt := env.header.moduleData[m]!.constants[pos]!
        unless alt.name == n && alt.isTheorem && ci.isTheorem && alt.type == ci.type &&
            alt.all == ci.all && alt.levelParams == ci.levelParams do
          throw (IO.userError s!"unhandled ambiguity at {n}")
        if j + 1 == locs.size then
          unless ci == alt do throw (IO.userError s!"unexpected selected body at {n}")
          q ← emit q i m ci "D" out
        else
          q ← emit q i m alt (if alt == ci then "S" else "V") out
    else
      q ← emit q i owner.toNat ci "D" out
    i := i + 1
    if i % 20000 == 0 then checkpoint s!"processed {i} / queued {q.names.size}"
  out.putStrLn s!"END\t{i}"
  out.flush
  checkpoint s!"finished {i} names"

private def readNames (path : String) : IO (Array Name) := do
  let names ← IO.FS.lines path
  unless names.size > 0 && names.all (fun n => !n.isEmpty && toString n.toName == n) do
    throw (IO.userError s!"empty or non-roundtripping input in {path}")
  return names.map String.toName

def run (modules roots output : String) : IO Unit := do
  let mods ← readNames modules
  let targets ← readNames roots
  -- As in the non-module header parsed by Lean.Elab.HeaderSyntax.imports.
  let imports : Array Import := #[{module := `Init}, {module := `Init, isMeta := true}] ++
    mods.map (fun n => {module := n})
  checkpoint s!"import {mods.size} explicit modules, {targets.size} roots"
  let env ← importModules (level := .private) (loadExts := false) imports {}
  checkpoint s!"imported {env.header.modules.size} modules"
  for n in mods do
    unless (env.getModuleIdx? n).isSome do throw (IO.userError s!"missing module {n}")
  IO.FS.withFile (output ++ ".files") .write fun h => do
    for m in env.header.modules, data in env.header.moduleData do
      let path ← findOLean m.module
      h.putStrLn s!"{m.module}\t{path}"
      if data.isModule then
        h.putStrLn s!"{m.module}\t{OLeanLevel.server.adjustFileName path}"
        h.putStrLn s!"{m.module}\t{OLeanLevel.private.adjustFileName path}"
  IO.FS.withFile output .write (walk env targets)

end Audit

def main (args : List String) : IO Unit := do
  let [mods, roots, output] := args | throw (IO.userError "expected modules roots output")
  Audit.run mods roots output
