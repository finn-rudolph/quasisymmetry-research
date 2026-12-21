"""Targeted static checks for this lane, using the pressure project's checker.

swarm/sw run X333 swarm/X333/audit.py
"""
from pathlib import Path
import re
import sys
import traceback

root = Path("lean-pressure")
sys.path.insert(0, str(root.resolve()))
import check


def audit():
    rows, problems = check.read_register(root)
    assert not problems, problems
    files = set()
    for path in check.project_files(root):
        if path.startswith(("QS/Defs/", "QS/Data/", "QS/Statements/")):
            assert path in rows, path
        if path.startswith(("QS/Proofs/Fifth", "QS/Data/Fifth", "QS/Lib/Conic")):
            files.add(path)
    files.add("QS/Proofs/ConicFifthSlots.lean")
    for path, row in rows.items():
        if row["state"] == "frozen" or path in files:
            assert check.sha256(root / path) == row["sha"], path
    print(len(rows), "register rows. Frozen hashes and fifth data checked.")
    hits = check.forbidden(root, sorted(files))
    assert not hits, hits
    print("Forbidden check passed on", len(files), "modules.")
    cut = set()
    for line in Path("swarm/X313/price.txt").read_text().splitlines():
        if line.startswith("by home"):
            break
        row = re.match(r"^\s*[\d.]+\s+[\d.]+\s+[\d.]+\s+\S\s+(QS\.\S+)", line)
        if row:
            cut.add(row[1])
    assert len(cut) == 101
    todo = ["QS.Proofs.ConicFifthSlots"]
    seen = set()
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
    print(len(seen) - 1, "project imports. Retired:", sorted(cut & seen))
    assert not cut & seen


if __name__ == "__main__":
    try:
        if not __debug__:
            raise RuntimeError("Assertions required")
        audit()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
