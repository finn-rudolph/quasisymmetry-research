"""M220: dependency audit. The transitive imports of a module of lean-pressure/ (from the `import` lines), filtered to
the modules of degree 4 and M205's row-3 chain, and the check that M213's four heavy modules are not among them.

    swarm/sw run M220 swarm/M220/explore/imports.py QS.Lib.PressureInputIdentification
"""
import re
import sys
from pathlib import Path

LP = Path(__file__).resolve().parents[3] / "lean-pressure"
IMP = re.compile(r"^(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?(\S+)", re.M)


def imports(mod):
    p = LP / (mod.replace(".", "/") + ".lean")
    if not p.is_file():
        return None
    return IMP.findall(p.read_text())


def closure(root):
    seen, todo = {}, [root]
    while todo:
        m = todo.pop()
        if m in seen:
            continue
        seen[m] = imports(m)
        todo += [i for i in (seen[m] or []) if i.startswith("QS.")]
    return seen


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "QS.Lib.PressureInputIdentification"
    c = closure(root)
    qs = sorted(m for m in c if c[m] is not None)
    print(f"{root}: {len(qs)} QS modules in the import closure")
    for pat in ("PressureQuartic", "PressureInputRow3"):
        sel = [m for m in qs if pat in m]
        print(f"\n{pat}* ({len(sel)}):")
        for m in sel:
            print("  ", m)
    heavy = ["QS.Lib.PressureQuarticStageA", "QS.Lib.PressureQuarticStageB", "QS.Lib.PressureQuarticStagePvWN",
             "QS.Lib.PressureQuarticStagePvWL", "QS.Lib.PressureQuarticChecks"]
    print("\nM213's heavy modules in the closure:", [m for m in heavy if m in c] or "none")
