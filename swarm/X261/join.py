"""Static checks for statement 13 at the join handoff. Report short name matches for inspection."""
from collections import Counter, defaultdict
from io import BytesIO
from pathlib import Path
import re
import runpy
import subprocess

root = Path("lean-pressure")
base = "9de681f130a0fe1bb002c39812d717afcb2dcaa1"  # trial immediately before the grouping merges
join = "375a79e300c0ad833744e41048a784043860a3d0"  # failed cached audit
verify = runpy.run_path("swarm/X261/verify.py")
check = verify["CHECK"]


def git(*args):
    return subprocess.check_output(["git", *args], text=True)


def previous(paths):
    batch = "".join(f"{base}:{path}\n" for path in paths)
    blobs = BytesIO(subprocess.check_output(["git", "cat-file", "--batch"], input=batch.encode()))
    for path in paths:
        size = int(blobs.readline().split()[-1])
        yield path, blobs.read(size).decode()
        assert blobs.read(1) == b"\n"


def declarations(sources):
    """Match the named commands used by the changed files."""
    names, fields = set(), set()
    for path, src in sources:
        ns = []
        structure = None
        for line in check["strip_lean"](src).splitlines():
            s = line.strip()
            if not s:
                continue
            if structure and line.startswith(" "):
                if m := re.match(r"(\w+)\s*[:({]", s):
                    fields.add(f"{structure}.{m[1]}")
                continue
            structure = None
            if s.startswith("namespace "):
                ns.append(s.split()[1])
            elif s.startswith("end ") and ns and ns[-1] == s.split()[1]:
                ns.pop()
            elif m := re.search(r"\b(def|theorem|lemma|abbrev|structure|inductive|class|axiom|alias|opaque|instance)\s+([\w.'!?]+)", s):
                name = ".".join(ns + [m[2]])
                names.add(name)
                if m[1] == "structure":
                    structure = name
        assert not ns, path
    return names, fields


def module(path):
    return check["module_of"](path.removeprefix("lean-pressure/"))


def scan():
    diff = git("diff", "--no-renames", "--name-status", base, join, "--", "lean-pressure/QS/*.lean")
    changes = [r.split("\t") for r in diff.splitlines()]
    old, old_fields = declarations(previous([p for k, p in changes if k != "A"]))
    new, new_fields = declarations((p, Path(p).read_text()) for k, p in changes if k != "D")
    missing = (old - new) | (old_fields - new_fields)
    stale = {n.rsplit(".", 1)[-1] for n in missing}
    print(f"{len(changes)} changed files, {len(old - new)} retired names, {len(old_fields - new_fields)} retired fields")
    dropped = {module(p) for k, p in changes if k == "D"}
    found = defaultdict(set)
    imports = {}
    files = git("ls-files", "--", "lean-pressure/*.lean").splitlines()
    for p in files:
        src = Path(p).read_text()
        assert not dropped.intersection(re.findall(r"\bQS\.[\w.']+", src)), p
        imports[module(p)] = set(re.findall(r"^public import (QS\.[\w.']+)", src, re.M))
        if stale.intersection(re.findall(r"[\w']+[!?]?", src)):
            stripped = check["strip_lean"](src)
            for k in stale.intersection(re.findall(r"[\w']+[!?]?", stripped)):
                found[k].add(Path(p).stem)
            assert not missing.intersection(re.findall(r"\bQS\.[\w.'!?]+", stripped)), p
    print(f"{len(files)} tracked Lean sources, no match for {len(dropped)} retired modules")
    groups = defaultdict(list)
    for k, paths in sorted(found.items()):
        groups[tuple(sorted(paths))].append(k)
    for paths, ks in groups.items():
        print(f"Review short names {', '.join(ks)} in {', '.join(paths)}")
    return imports, missing


def proof_edits(imports, missing):
    paths = git("diff", "--name-only", join, "--", "lean-pressure/QS").splitlines()
    assert len(paths) == 10
    lists = Counter()
    removed = []

    def simplify(m):
        def discard(helper):
            name = "QS.RankTransverse.V." + helper[1]
            assert name in missing, name
            removed.append(name)
            return ""
        result = re.sub(r",\s*(Jet\.(?:C_\d+|M_\d+|Qd_\d+|Ng[0-3](?:_\d+)?))\b", discard, m[0])
        if m[0] != result:
            lists[m[1]] += 1
            suffix = "N" if m[1] == "N" else "Corrections"
            assert "QS.Data.TransverseInv" + suffix in reachable
        return result

    for p in paths:
        assert p.startswith("lean-pressure/QS/Proofs/") and p.endswith(".lean")
        work, reachable = [module(p)], set()
        while work:
            mod = work.pop()
            if mod not in reachable:
                reachable.add(mod)
                work.extend(imports[mod])
        before = git("show", f"{join}:{p}")
        fixed = re.sub(r"simp only \[Jet\.(Qd|C|M|N)\b[^]]*\]", simplify, before)
        assert fixed == Path(p).read_text(), p
    print(f"{len(paths)} files, {sum(lists.values())} simp lists {dict(lists)}")
    print(f"{len(removed)} references to {len(set(removed))} former helpers")
    print("Only obsolete entries removed. All complete rows reachable by public imports.")
    return [p.removeprefix("lean-pressure/") for p in paths]


def register(paths):
    hits = check["forbidden"](str(root), paths)
    assert not hits, hits[:5]
    rows, errors = check["read_register"](str(root))
    assert not errors and not set(paths).intersection(rows), errors
    lines = [line for line in (root / "STATEMENTS.md").read_text().splitlines() if "| draft X261 |" in line]
    data = [root / line.split("`")[1] for line in lines]
    assert len(data) == 93
    assert verify["draft"](data) == verify["REGISTER"].read_text()
    assert lines == [s for s in verify["REGISTER"].read_text().splitlines() if "| draft X261 |" in s]
    index = root / "CALCULATIONS.md"
    old = git("show", f"{join}:{index}")
    new = index.read_text()
    assert old.split("## 13.", 1)[0] == new.split("## 13.", 1)[0]
    assert old.split("## 14.", 1)[1] == new.split("## 14.", 1)[1]
    links = re.findall(r"\]\(([^)#]+)", new.split("## 13.", 1)[1].split("## 14.", 1)[0])
    assert set(paths) <= set(links) and all((root / p).is_file() for p in links)
    print("Source checks passed. No registered paths edited. All 93 X261 hashes and section 13 links match.")


def definitions(source):
    return dict(re.findall(r"^def Jet\.(\w+) \(z : Jet F\) : F :=\n(.*?)(?=\n\n)", source + "\n\n", re.M | re.S))


def expand(expr, defs):
    """Expand only the old named blocks and associative sums, keeping products intact."""
    expr = expr.strip()
    m = re.fullmatch(r"Jet\.(\w+) z|z\.(Ng\d)", expr)
    if m:
        return expand(defs[m[1] or m[2]], defs)
    depth = start = 0
    close = None
    parts = []
    for i, char in enumerate(expr):
        if char == "(":
            depth += 1
        if char == ")":
            depth -= 1
            if depth == 0 and close is None:
                close = i
        if depth == 0 and char == "+":
            parts.extend(expand(expr[start:i], defs))
            start = i + 1
    assert depth == 0
    if start:
        return parts + expand(expr[start:], defs)
    if expr.startswith("(") and close == len(expr) - 1:
        return expand(expr[1:-1], defs)
    assert "Jet." not in expr
    return [" ".join(expr.split())]


def compare(name):
    old = definitions(git("show", f"{base}:lean-pressure/QS/Proofs/TransverseInv{name[0]}.lean"))
    suffix = "N" if name == "N" else "Corrections"
    new = definitions((root / f"QS/Data/TransverseInv{suffix}.lean").read_text())
    left, right = expand(old[name], old), expand(new[name], new)
    assert Counter(left) == Counter(right), name
    assert name == "N" or left == right, name
    print(f"Jet.{name} has the same {len(left)} summands, same order {left == right}")


if __name__ == "__main__":
    assert __debug__
    imports, missing = scan()
    register(proof_edits(imports, missing))
    for name in ("Qd", "C", "M", "N"):
        compare(name)
