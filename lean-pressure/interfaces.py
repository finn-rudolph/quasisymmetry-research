#!/usr/bin/env python3
"""List the inputs to paper statements and detect dependence on certificate data or proof files.

This source audit complements, and cannot replace, a Lean build or statement review.
Run with the optional path to a pressure project in another worktree.
"""
import argparse
from collections import deque
from hashlib import sha256
from pathlib import Path
import re
import sys

import check

HOME = Path(__file__).resolve().parent
REGISTER = HOME.parent / "rounds/R24/formalization/companions.md"


def audit(project, register):
    """Yield a stable fingerprint or the shortest offending import paths for each present interface."""
    statements = re.findall(r"^\*\*(\d+) · `(\w+)`\*\*", register.read_text(), re.M)
    if not statements or len(set(name for _, name in statements)) != len(statements):
        raise ValueError("Companion names are missing or duplicated")
    for number, name in statements:
        start = "QS.Statements." + name
        if not (project / check.file_of(start)).is_file():
            continue
        seen, issues = {}, []
        todo = deque([[start]])
        while todo:
            path = todo.popleft()
            mod = path[-1]
            if mod in seen:
                continue
            if mod.startswith(("QS.Data.", "QS.Proofs.", "QS.Tests.")):
                issues.append("unexpected dependency: " + " -> ".join(path))
                continue
            file = project / check.file_of(mod)
            if not file.is_file():
                issues.append("missing module: " + " -> ".join(path))
                continue
            seen[mod] = check.sha256(file)
            for _, dep in check.imports_of(check.strip_lean(file.read_text())):
                if dep == "QS" or dep.startswith("QS."):
                    todo.append(path + [dep])
        digest = sha256("".join(f"{mod} {seen[mod]}\n" for mod in sorted(seen)).encode()).hexdigest()
        yield number, name, seen, digest, issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?", type=Path, default=HOME)
    parser.add_argument("--files", action="store_true", help="list all project inputs for review")
    args = parser.parse_args()
    if not (args.project / "lakefile.toml").is_file():
        parser.error("expected a Lean project directory")
    failures = count = 0
    for number, name, sources, digest, issues in audit(args.project, REGISTER):
        count += 1
        print(number, name, "FAIL" if issues else digest)
        if args.files:
            for source in sorted(sources):
                print("  ", source)
        if issues:
            failures += 1
            for issue in issues:
                print("  ", issue, file=sys.stderr)
    print(f"Examined {count} paper statements on disk. Found {failures} with import problems.")
    return int(failures > 0)


if __name__ == "__main__":
    sys.exit(main())
