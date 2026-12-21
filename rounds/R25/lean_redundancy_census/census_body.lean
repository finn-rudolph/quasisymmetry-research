-- The body of Census.lean (make_census.py prepends `import Lean` and one import per module).
-- It reads compiled modules only; it elaborates nothing of the project and writes only OUTDIR.
open Lean Meta Elab Command

set_option maxHeartbeats 0

namespace Census

def kindOf : ConstantInfo → String
  | .axiomInfo _ => "axiom" | .defnInfo _ => "def" | .thmInfo _ => "thm" | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quot" | .inductInfo _ => "induct" | .ctorInfo _ => "ctor" | .recInfo _ => "rec"

/-- Tree size of `e`, counting stops at `lim`. -/
partial def bsz (lim : Nat) (e : Expr) (acc : Nat) : Nat :=
  if acc ≥ lim then acc else
  match e with
  | .forallE _ d b _ | .lam _ d b _ => bsz lim b (bsz lim d (acc + 1))
  | .letE _ t v b _ => bsz lim b (bsz lim v (bsz lim t (acc + 1)))
  | .app f a => bsz lim a (bsz lim f (acc + 1))
  | .mdata _ b | .proj _ _ b => bsz lim b (acc + 1)
  | _ => acc + 1

def recursive (v : Expr) : Bool :=
  (v.find? fun s => match s with
    | .const c _ => match c with
      | .str _ s => s == "brecOn" || s == "rec" || s == "fix" || s == "fixF" || s == "binductionOn"
      | _ => false
    | _ => false).isSome

/-- Unfold the project's small non-recursive definitions everywhere in `e`, `fuel` levels deep. -/
partial def unfoldQS (m : Std.HashMap Name (List Name × Expr)) (fuel : Nat) (e : Expr) : Expr :=
  if fuel = 0 then e else
  e.replace fun s =>
    match s.getAppFn with
    | .const c us =>
      match m.get? c with
      | some (ps, v) =>
        if ps.length == us.length then
          some (unfoldQS m (fuel - 1) ((v.instantiateLevelParams ps us).betaRev s.getAppRevArgs))
        else none
      | none => none
    | _ => none

def ph : Expr := .const `Census.V []

/-- Hash of a type up to the order and names of its leading binders: the sorted hashes of the binder
types and the hash of the conclusion, every bound variable replaced by one placeholder. -/
partial def key2 (e : Expr) : UInt64 :=
  let rec go (e : Expr) (depth : Nat) (acc : Array UInt64) : Array UInt64 × UInt64 :=
    match e with
    | .forallE _ d b _ => go b (depth + 1) (acc.push (d.instantiate (Array.replicate depth ph)).hash)
    | .mdata _ b => go b depth acc
    | _ => (acc, (e.instantiate (Array.replicate depth ph)).hash)
  let (bs, c) := go e 0 #[]
  let bs := bs.qsort (· < ·)
  bs.foldl (fun h x => mixHash h x) (mixHash c (hash bs.size))

def hex (x : UInt64) : String := String.ofList (Nat.toDigits 16 x.toNat)

end Census

open Census in
#eval show CommandElabM Unit from do
  let env ← getEnv
  let out ← IO.FS.Handle.mk (OUTDIR ++ "/consts.tsv") .write
  let t0 ← IO.monoMsNow
  -- 1. the project's modules and constants
  let mut modName : Std.HashMap Name Name := {}     -- constant ↦ module
  let mut qsMods : Array Name := #[]
  for i in [0:env.header.moduleNames.size] do
    let m := env.header.moduleNames[i]!
    if (`QS).isPrefixOf m then
      qsMods := qsMods.push m
      for n in (env.header.moduleData[i]!).constNames do
        modName := modName.insert n m
  -- module imports (direct)
  let imh ← IO.FS.Handle.mk (OUTDIR ++ "/imports.tsv") .write
  for i in [0:env.header.moduleNames.size] do
    let m := env.header.moduleNames[i]!
    if (`QS).isPrefixOf m then
      for imp in (env.header.moduleData[i]!).imports do
        if (`QS).isPrefixOf imp.module then imh.putStrLn s!"{m}\t{imp.module}"
  imh.flush
  -- 2. the use graph restricted to the project
  let mut uses : Std.HashMap Name (Array Name) := {}
  for (n, _) in modName.toList do
    let some ci := env.find? n | continue
    let us := ci.getUsedConstantsAsSet.toArray.filter (fun d => modName.contains d && d != n)
    uses := uses.insert n us
  IO.println s!"census: {modName.size} project constants in {qsMods.size} modules, graph {(← IO.monoMsNow) - t0} ms"
  -- 3. reachability from four root sets
  let reach (roots : Array Name) : NameSet := Id.run do
    let mut seen : NameSet := {}
    let mut stack := roots
    while !stack.isEmpty do
      let n := stack.back!
      stack := stack.pop
      if seen.contains n then continue
      seen := seen.insert n
      for d in uses.getD n #[] do
        unless seen.contains d do stack := stack.push d
    return seen
  let top : Array Name := TOPROOTS
  for r in top do
    unless modName.contains r do throwError "root {r} not found"
  let isProofName (n : Name) : Bool := match n with | .str _ "proof" => true | _ => false
  let isWit (n : Name) : Bool := (n.toString.splitOn "_witness").length > 1
  let allNames := modName.toArray.map (·.1)
  let stmtRoots := allNames.filter (fun n => isProofName n && !isWit n)
  let witRoots := allNames.filter (fun n => isProofName n && isWit n)
  let testRoots := allNames.filter (fun n => (`QS.Tests).isPrefixOf (modName.getD n .anonymous))
  let rT := reach top
  let rS := reach stmtRoots
  let rW := reach witRoots
  let rX := reach testRoots
  IO.println s!"census: reach top {rT.size}, statements {rS.size} ({stmtRoots.size} roots), witnesses {rW.size} ({witRoots.size} roots), tests {rX.size}; {(← IO.monoMsNow) - t0} ms"
  -- module-level use edges among constants reached from the top roots
  let eh ← IO.FS.Handle.mk (OUTDIR ++ "/use_edges.tsv") .write
  let mut seenE : Std.HashSet (Name × Name) := {}
  for n in rT.toList do
    let mn := modName.getD n .anonymous
    for d in uses.getD n #[] do
      let md := modName.getD d .anonymous
      if mn != md && !seenE.contains (mn, md) then
        seenE := seenE.insert (mn, md)
        eh.putStrLn s!"{mn}\t{md}"
  eh.flush
  -- 4. small definitions to unfold for the duplicate keys
  let mut small : Std.HashMap Name (List Name × Expr) := {}
  for (n, _) in modName.toList do
    if let some (.defnInfo d) := env.find? n then
      if bsz 400 d.value 0 < 400 && !recursive d.value then
        small := small.insert n (d.levelParams, d.value)
  -- 5. one row per constant
  let simps ← liftCoreM getSimpTheorems
  out.putStrLn "module\tname\tkind\tuser\tflags\tline0\tline1\treach\tk0\tk1\tk2\tvh"
  let mut cnt := 0
  for m in qsMods do
    let some idx := env.getModuleIdx? m | continue
    for n in (env.header.moduleData[idx.toNat]!).constNames do
      let some ci := env.find? n | continue
      let un := if isPrivateName n then (privateToUserName? n).getD n else n
      let rng ← findDeclarationRangesCore? n
      let user := !un.isInternal && rng.isSome
      let (l0, l1) := match rng with
        | some r => (r.range.pos.line, r.range.endPos.line)
        | none => (0, 0)
      let mut flags := ""
      if isInstanceCore env n then flags := flags ++ "i"
      if env.isProjectionFn n then flags := flags ++ "p"
      if simps.isLemma (.decl n) then flags := flags ++ "s"
      if ci.isTheorem then
        if (← liftCoreM (isRflTheorem n)) then flags := flags ++ "r"
      match ci.type.getForallBody.getAppFn with
      | .const c _ => if (`Lean).isPrefixOf c then flags := flags ++ "m"
      | _ => pure ()
      let bits := (if rT.contains n then "T" else "") ++ (if rS.contains n then "S" else "") ++
        (if rW.contains n then "W" else "") ++ (if rX.contains n then "X" else "")
      let bits := if bits.isEmpty then "-" else bits
      let mut k0 := "" ; let mut k1 := "" ; let mut k2 := "" ; let mut vh := ""
      if user then
        let ty := ci.type
        k0 := hex ty.hash
        -- deep types (a long sum) are left as they are: the recursion below is not tail recursive
        let ty1 := if ty.approxDepth.toNat < 200 then unfoldQS small 6 ty else ty
        let ty1 := if ty1.approxDepth.toNat < 250 && bsz 200000 ty1 0 < 200000 then ty1 else ty
        k1 := hex ty1.hash
        k2 := hex (key2 ty1)
        if let some v := ci.value? then
          if !ci.isTheorem then vh := hex (mixHash ty.hash v.hash)
      out.putStrLn s!"{m}\t{n}\t{kindOf ci}\t{if user then 1 else 0}\t{flags}\t{l0}\t{l1}\t{bits}\t{k0}\t{k1}\t{k2}\t{vh}"
      cnt := cnt + 1
  out.flush
  IO.println s!"census: {cnt} rows; {(← IO.monoMsNow) - t0} ms"

-- 6. sizes: allocated Expr objects of each user-level constant's type and value (a second file, so
-- that the census above is complete even if this part runs out of time)
#eval show CommandElabM Unit from do
  let env ← getEnv
  let out ← IO.FS.Handle.mk (OUTDIR ++ "/sizes.tsv") .write
  let t0 ← IO.monoMsNow
  out.putStrLn "module\tname\ttype_objs\tvalue_objs"
  for i in [0:env.header.moduleNames.size] do
    let m := env.header.moduleNames[i]!
    unless (`QS).isPrefixOf m do continue
    for n in (env.header.moduleData[i]!).constNames do
      let un := if isPrivateName n then (privateToUserName? n).getD n else n
      if un.isInternal then continue
      let some ci := env.find? n | continue
      let tz ← ci.type.numObjs
      let vz ← match ci.value? (allowOpaque := true) with
        | some v => v.numObjs
        | none => pure 0
      out.putStrLn s!"{m}\t{n}\t{tz}\t{vz}"
    out.flush
  IO.println s!"census sizes: {(← IO.monoMsNow) - t0} ms"
