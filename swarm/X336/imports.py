"""X336. From the repository root, run swarm/sw run X336 swarm/X336/imports.py.

Reconstruct the original X313 deletion set at the lane base. The cut is
a difference for the theorem alone. Recomputing it after extracting code
shared with witnesses would incorrectly include two new library modules.
"""
import contextlib
import io
from pathlib import Path
import runpy
import subprocess
import sys

project = Path("lean-pressure")
sys.path.insert(0, str(project))
import check

base = "258c29327aab11d1539d7085d245d966472bcb54"
with contextlib.redirect_stdout(io.StringIO()):
    plan = runpy.run_path("rounds/R25/X313_ending/static.py")


def git(*args):
    return subprocess.check_output(["git", *args], text=True)


def cut(graph):
    reduced = {m: {i for i in deps if not plan["skip"](m, i)} for m, deps in graph.items()}
    roots = [plan["T44"]]
    return check.closure(graph, roots) - check.closure(reduced, roots)


def original(graph):
    old = graph.copy()
    changes = git("diff", "--name-status", "--no-renames", base, "--", "lean-pressure/QS")
    for line in changes.splitlines():
        status, path = line.split("\t")
        mod = check.module_of(str(Path(path).relative_to(project)))
        if status == "A":
            del old[mod]
        else:
            src = git("show", f"{base}:{path}")
            old[mod] = {m for _, m in check.imports_of(check.strip_lean(src)) if m.startswith("QS.")}
    return old


def roots(numbers):
    return [f"QS.Proofs.{name}_witness" for name in numbers]


graph = plan["mods"]
prior = original(graph)
removed = cut(prior)
assert len(removed) == 101
shared = {"QS.Lib.PressureInputFourth", "QS.Lib.QuarticExampleChart"}
assert plan["deleted"] == removed | shared
old_roots = {f"QS.{folder}.{name}{suffix}"
             for folder in ("Statements", "Proofs") for suffix in ("", "_witness")
             for name in ("QuarticRigidity", "ClockCurveExclusion", "CubicFirstExclusion", "PressureP6Rigidity")}
assert len(old_roots) == 16 and old_roots <= prior.keys()
witnesses = roots(["PressureP5Rigidity", "IndependentClockDimension", "IndependentClockExclusion"])
others = roots(["ParticularAlgebraicity", "ParticularPlaces", "ParticularConics"])
print("Base", base)
print("Original cut", len(removed), "plus", len(old_roots), "old roots checked separately")
print("Additional modules in the theorem-only delta to KEEP:", *sorted(shared))
print("All counts include the root itself and count only project modules.")
print()
# Cross-check the full closures against check.py, including non-public imports.
nodes = check.closure(graph, witnesses + others)
assert nodes <= graph.keys()
verified = check.import_graph(project, [check.file_of(m) for m in sorted(nodes)])
assert verified == {m: graph[m] for m in nodes}
print(f"Verified imports of all {len(nodes)} modules in the six closures against check.py.")
new = [w.replace("Proofs", "Statements") for w in witnesses] + witnesses
sets = []
for root in new:
    modules = check.closure(verified, [root])
    blocked = modules & (removed | old_roots)
    print(root, len(modules), "blocked", sorted(blocked))
    assert not blocked
    if ".Statements." in root:
        assert all(m.startswith(("QS.Statements.", "QS.Defs.")) for m in modules)
    sets.append(modules)

print("\nComplete closures. S = statement, P = proof. Columns are 29′ 27 28.")
print("S   P   module")
for m in sorted(set.union(*sets)):
    flags = "".join("+" if m in s else "." for s in sets)
    print(flags[:3], flags[3:], m)

print("\nOther witnesses and their first edges into the original cut")
for root in others:
    reachable = check.closure(verified, [root])
    before = check.closure(prior, [root])
    assert reachable & removed == before & removed
    outside = check.closure({m: deps - removed for m, deps in verified.items()}, [root])
    edges = [(m, dep) for m in sorted(outside) for dep in sorted(verified[m] & removed)]
    assert check.closure(verified, [dep for _, dep in edges]) & removed == reachable & removed
    print(root, len(reachable & removed), "of 101")
    for m, dep in edges:
        print(" ", m, "->", dep)
    for m in sorted(reachable & removed):
        print("   ", m)

print("\nTiming diagnostic for the clock reductions")
cache = "621db2e"  # M273's audited input, job 33707756.
for stem in ["ClockQuadraticExampleChecks", "ClockLinearExampleChecks"]:
    root = "QS.Proofs." + stem
    before = check.closure(prior, [root])
    after = check.closure(graph, [root])
    files = [str(project / check.file_of(m)) for m in sorted(before)]
    assert not git("diff", "--name-only", cache, base, "--", *files)
    common = [str(project / check.file_of(m)) for m in sorted(before & after)]
    changes = git("diff", "--name-only", base, "--", *common).splitlines()
    assert changes == ["lean-pressure/QS/Lib/ClockQuadraticExample.lean"]
    assert "QS.Proofs.ClockQuadraticExampleInputs" not in before | after
    print(root, len(before), "unchanged since M273 at lane base,", len(after), "after X336")
    print("  Removed:", *sorted(before - after))
    print("  Added:", *sorted(after - before))
    print("  Changed in both closures:", *changes)
print("PASS")
