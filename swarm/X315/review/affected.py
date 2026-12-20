"""Referee: in a lean-pressure tree, which modules import (transitively) the given edited modules."""
import re, sys
from pathlib import Path

def graph(root):
    g = {}
    for p in Path(root, "QS").rglob("*.lean"):
        m = ".".join(p.relative_to(root).with_suffix("").parts)
        imps = set()
        for line in p.read_text().splitlines():
            mm = re.match(r"^\s*(?:public\s+)?(?:meta\s+)?import\s+(.*)$", line)
            if mm:
                for n in mm.group(1).split():
                    if n.startswith("QS."):
                        imps.add(n)
        g[m] = imps
    return g

root, edited_file = sys.argv[1], sys.argv[2]
other = sys.argv[3] if len(sys.argv) > 3 else None
g = graph(root)
edited = {l.strip()[len("lean-pressure/"):-len(".lean")].replace("/", ".") for l in open(edited_file) if l.strip().endswith(".lean")}
edited &= g.keys()
aff = set(edited)
changed = True
while changed:
    changed = False
    for m, imps in g.items():
        if m not in aff and imps & aff:
            aff.add(m); changed = True
print("modules", len(g), "edited", len(edited), "affected", len(aff))
if other:
    go = graph(other)
    new = sorted(aff - go.keys())
    print("affected modules absent from", other, ":", len(new))
    for m in new:
        print("  ", m, "direct edited imports:", sorted(g[m] & edited) or "-")

# Optional: coverage of the affected set by the closures of build targets (argv[4:] after '--targets').
if "--targets" in sys.argv:
    targets = sys.argv[sys.argv.index("--targets") + 1:]
    seen, todo = set(), list(targets)
    while todo:
        m = todo.pop()
        if m in seen: continue
        seen.add(m); todo.extend(g.get(m, ()))
    missing = sorted(aff - seen)
    print("targets", len(targets), "closure", len(seen), "affected not covered:", len(missing), missing[:20])
    print("affected tests:", sorted(m for m in aff if m.startswith("QS.Tests.")))
    roots = sorted(m for m in aff if not any(m in g[x] for x in aff))
    print("maximal affected modules (no affected importer):", roots)

if "--statements" in sys.argv:
    stm = {p.stem for p in Path(root, "QS/Statements").glob("*.lean")}
    hit = sorted(m.split(".")[-1] for m in aff if m.startswith("QS.Proofs.") and m.split(".")[-1] in stm)
    print("statements whose proof module is affected:", len(hit), hit)
