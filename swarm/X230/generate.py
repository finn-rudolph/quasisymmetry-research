"""Build a standalone probe from the pressure checker's own generated input.

Never edits the checker, build products, source tree, or .lake/check.
The probe is a check script like Axioms.lean, deliberately in exactly the
same non-module environment as that script so private declarations are visible.
"""
import argparse
import difflib
import json
import runpy
from pathlib import Path

project = Path("lean-pressure")
check = runpy.run_path(str(project / "check.py"))
work = (project / ".lake/check").resolve()
scratch = project / "scratch/X230"


def subst(s, before, after):
    if s.count(before) != 1:
        raise ValueError(f"expected exactly one {before!r} in generated checker")
    return s.replace(before, after)


def input_modules():
    files = check['project_files'](str(project))
    challenge = None
    comp = project / "comparator.json"
    if comp.exists():
        challenge = json.loads(comp.read_text()).get("challenge_module")
    return [check["module_of"](f) for f in files
            if check["dir_class"](f) not in (None, "Tests")
            and check["module_of"](f) != challenge]


def script(template, mods, out):
    header = "import Lean\n" + "".join(f"import {m}\n" for m in mods)
    return header + subst(subst(template, "MODULES", '"' + "\\n".join(mods) + '"'),
                          "OUTFILE", '"' + str(out) + '"')


def cache_change(stock):
    s = subst(stock, "(root : Name) : Array Name := Id.run do",
              """(root : Name) (initial : NameMap NameSet) :
    Array Name × NameMap NameSet := Id.run do
  let mut cache := initial""")
    s = subst(s, """    let some ci := env.find? n | continue
    let used := ci.getUsedConstantsAsSet""",
              """    let mut used : NameSet := {}
    if let some found := cache.find? n then
      used := found
    else
      let some ci := env.find? n | continue
      used := ci.getUsedConstantsAsSet
      cache := cache.insert n used""")
    s = subst(s, "  return out", "  return (out, cache)")
    s = subst(s, "  let env ← getEnv", """  let env ← getEnv
  let mut cache : NameMap NameSet := {}""")
    return subst(s, "          let s := qsCheckSorries env n",
                 """          let (s, next) := qsCheckSorries env n cache
          cache := next""")


# In-process counters include mmap faults, RSS, high-water RSS and process
# I/O accounting. Retain raw /proc records in scratch. Timing is monotonic.
MARK = r"""
def x230mark (h : IO.FS.Handle) (label : String) : IO Unit := do
  let t ← IO.monoNanosNow
  let stat ← IO.FS.readFile "/proc/self/stat"
  let io ← IO.FS.readFile "/proc/self/io"
  let status ← IO.FS.readFile "/proc/self/status"
  h.putStrLn s!"MARK\t{label}\t{t}\t{stat.trimAscii}"
  for l in (io ++ status).splitOn "\n" do
    if ["read_bytes:", "VmSize:", "VmHWM:", "VmRSS:", "RssAnon:", "RssFile:"].any
        (fun k => l.startsWith k) then
      h.putStrLn l
  h.flush
"""

POST = r"""
  x230mark log "end"
  -- Extra controlled trials on selected roots only. Run after the audit.
  -- The original definition is unchanged apart from its identifier.
  for (root, expected) in targets do
    x230mark log s!"ref {root}"
    let t₀ ← IO.monoNanosNow
    let baseline := x230original env root
    let t₁ ← IO.monoNanosNow
    unless baseline == expected do throwError "reference result differs for {root}"
    x230mark log s!"hit {root}"
    let t₂ ← IO.monoNanosNow
    let (again, _) := qsCheckSorries env root cache
    let t₃ ← IO.monoNanosNow
    unless again == baseline do throwError "cache result differs for {root}"
    log.putStrLn s!"PAIR\t{root}\t{t₁-t₀}\t{t₃-t₂}"
    x230mark log s!"done {root}"
  let graph ← IO.FS.Handle.mk "DIR.edges" .write
  for (n, used) in cache do
    let some i := env.getModuleIdxFor? n | throwError "no module for {n}"
    let deps := used.toList
    let ds := deps.filter fun k => cache.contains k
    let m := env.header.moduleNames[i.toNat]!
    graph.putStrLn s!"{m}\t{n}\t{deps.length}\t{used.contains ``sorryAx}\t{"\t".intercalate (ds.map toString)}"
  graph.flush
  x230mark log "graph"
"""


def instrument(cached, stock, path):
    original_def = stock[stock.index("partial def"):stock.index("#eval")]
    s = subst(cached, "#eval", original_def.replace("qsCheckSorries", "x230original") + MARK + "\n#eval")
    s = subst(s, "  let env ← getEnv", r'''  let log ← IO.FS.Handle.mk "DIR.detail" .write
  x230mark log "start"
  let mut targets : Array (Name × Array Name) := #[]
  let env ← getEnv''')
    s = subst(s, "    match env.getModuleIdx? m with", r'''    let modStart ← IO.monoNanosNow
    let mut axTime := 0
    let mut slowest := 0
    let mut slowName := Name.anonymous
    let mut nAx := 0
    let mut proofs := 0
    match env.getModuleIdx? m with''')
    s = subst(s, "        let axs ← liftCoreM (collectAxioms n)", r'''        let axStart ← IO.monoNanosNow
        let axs ← liftCoreM (collectAxioms n)
        let dt := (← IO.monoNanosNow) - axStart
        log.putStrLn s!"AXNS\t{dt}"
        if dt > slowest then
          slowest := dt
          slowName := n
        axTime := axTime + dt
        nAx := nAx + 1''')
    s = subst(s, "          let (s, next) := qsCheckSorries env n cache", r'''          x230mark log s!"before {n}"
          let t ← IO.monoNanosNow
          let (s, next) := qsCheckSorries env n cache
          let dt := (← IO.monoNanosNow) - t
          proofs := proofs + dt
          log.putStrLn s!"ROOT\t{n}\t{dt}"
          x230mark log s!"after {n}"
          if ["QS.PressureRigidity.proof", "QS.QuarticRigidity.proof", "QS.TransverseKernelRigidity.proof",
              "QS.DefiniteCircle.proof"].contains n.toString then
            targets := targets.push (n, s)''')
    s = subst(s, "  IO.FS.writeFile OUTFILE", r'''    let stop ← IO.monoNanosNow
    log.putStrLn s!"MODULE\t{m}\t{nAx}\t{axTime}\t{slowest}\t{slowName}\t{proofs}\t{modStart}\t{stop}"
  x230mark log "write"
  IO.FS.writeFile OUTFILE''')
    return (s + POST).replace("DIR", str(path))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=("pilot", "profile", "cache"))
    mode = p.parse_args().mode
    scratch.mkdir(parents=True, exist_ok=True)
    stock = check["AXIOMS_LEAN"]
    cached = cache_change(stock)
    (scratch / "cache.diff").write_text("".join(difflib.unified_diff(
        stock.splitlines(True), cached.splitlines(True), "AXIOMS_LEAN", "cached", n=1)))
    path = Path("scratch/X230") / mode
    if mode == "pilot":
        mods = ["QS", "QS.Statements.DefiniteCircle", "QS.Proofs.DefiniteCircle"]
    else:
        mods = input_modules()
        if script(stock, mods, work / "axioms.out") != (work / "Axioms.lean").read_text():
            raise ValueError("expected ordinary check with identical module inputs")
    template = cached if mode == "cache" else instrument(cached, stock, path)
    result = script(template, mods, path.with_suffix(".out"))
    if result.count("let axs ← liftCoreM (collectAxioms n)") != 1:
        raise ValueError("missing collectAxioms loop")
    (project / path.with_suffix(".lean")).write_text(result)
    print(mode, len(mods), "modules")


if __name__ == "__main__":
    main()
