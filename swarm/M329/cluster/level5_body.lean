-- Body of Level5.lean (make_level5.py prepends the imports and the lists).
-- Reads compiled modules only. For each root: the constants it reaches through used constants, and every
-- reached constant that lies in one of X313's 101 cut modules or is a named level-five/P6 constant or whose
-- name contains a fragment, with one shortest path. Controls are old-route declarations expected to hit.
open Lean Meta Elab Command

set_option maxHeartbeats 0

namespace Level5

def hasFrag (n : Name) : Bool :=
  let s := n.toString
  FRAGS.any fun f => (s.splitOn f).length > 1

end Level5

open Level5 in
#eval show CommandElabM Unit from do
  let env ← getEnv
  let mut modName : Std.HashMap Name Name := {}
  for i in [0:env.header.moduleNames.size] do
    let m := env.header.moduleNames[i]!
    if (`QS).isPrefixOf m then
      for n in (env.header.moduleData[i]!).constNames do
        modName := modName.insert n m
  let cutSet : NameSet := CUTMODS.foldl (fun s m => s.insert m) {}
  let namedSet : NameSet := NAMED.foldl (fun s m => s.insert m) {}
  let isTarget (n : Name) : Bool :=
    cutSet.contains (modName.getD n .anonymous) || namedSet.contains n || hasFrag n
  let usesOf (n : Name) : Array Name := Id.run do
    match env.find? n with
    | none => #[]
    | some ci => ci.getUsedConstantsAsSet.toArray.filter (fun d => modName.contains d && d != n)
  let out ← IO.FS.Handle.mk (OUTDIR ++ "/level5.txt") .write
  let say (s : String) : CommandElabM Unit := do out.putStrLn s; IO.println s
  say s!"level5: {modName.size} project constants loaded; {CUTMODS.size} cut modules, {(CUTMODS.filter fun m => env.header.moduleNames.contains m).size} of them in the environment"
  let run (label : String) (r : Name) : CommandElabM Unit := do
    unless modName.contains r do
      say s!"{label} {r}: NOT FOUND"
      return
    let mut parent : Std.HashMap Name Name := {}
    let mut seen : NameSet := ({} : NameSet).insert r
    let mut queue : Array Name := #[r]
    let mut i := 0
    let mut hits : Array Name := #[]
    while i < queue.size do
      let n := queue[i]!
      i := i + 1
      if n != r && isTarget n then
        hits := hits.push n
        continue  -- do not search below a hit
      for d in usesOf n do
        unless seen.contains d do
          seen := seen.insert d
          parent := parent.insert d n
          queue := queue.push d
    say s!"{label} {r} [{modName.getD r .anonymous}]: reached {seen.size}, hits {hits.size}"
    for h in hits[:min hits.size 12] do
      let mut path : List Name := [h]
      let mut x := h
      while parent.contains x do
        x := parent.getD x .anonymous
        path := x :: path
      say s!"    hit {h} [{modName.getD h .anonymous}] via {path.length - 1} steps: {" ← ".intercalate ((path.reverse.map toString))}"
  for r in ROOTS do run "ROOT" r
  for r in CONTROLS do run "CONTROL" r
  out.flush
  say "level5: done"
