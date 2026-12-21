"""Check both new assemblies against X313's cut. Run with swarm/sw run X331."""
import hashlib
import re
import sys
from pathlib import Path

root = Path("lean-pressure")
sys.path.insert(0, str(root))
import check

cut = set()
for line in Path("swarm/X313/price.txt").read_text().splitlines():
    if line.startswith("by home"):
        break
    row = re.match(r"^\s*[\d.]+\s+[\d.]+\s+[\d.]+\s+\S\s+(QS\.\S+)", line)
    if row:
        cut.add(row[1])
assert len(cut) == 101
forbidden = cut | {
    "QS.Lib.ClockEndBalanceBounded",
    "QS.Proofs.ClockCurveExclusionLocalSix",
    "QS.Proofs.ClockCurveExclusionFilters",
}
for family in ("PressureP5Assembly", "DefiniteCircleAssembly"):
    seen = set()
    todo = ["QS.Proofs." + family]
    while todo:
        name = todo.pop()
        if name in seen:
            continue
        seen.add(name)
        path = root / (name.replace(".", "/") + ".lean")
        with path.open() as stream:
            for line in stream:
                if "import " in line:
                    todo.extend(m for _, m in check.imports_of(line) if m.startswith("QS."))
    print(f"{family} imports {len(seen)-1} project modules. Hits {sorted(seen & forbidden)}")
    assert not (seen & forbidden)

files = ["QS/Lib/PressureSubarc.lean"] + [
    f"QS/Proofs/{name}.lean"
    for name in ("PressureP5Early", "PressureP5Assembly", "DefiniteCircleAssembly",
                 "DefiniteCircle", "PressureP6Pi")
]
hits = check.forbidden(root, files)
assert not hits, hits
print(f"Passed check.forbidden for {len(files)} modules.")

rows, problems = check.read_register(root)
assert not problems, problems
frozen = {file: row["sha"] for file, row in rows.items() if row["state"] == "frozen"}
for file, sha in frozen.items():
    with (root / file).open("rb") as stream:
        assert hashlib.file_digest(stream, "sha256").hexdigest() == sha, file
print(f"Verified the SHA-256 of all {len(frozen)} frozen register rows.")
