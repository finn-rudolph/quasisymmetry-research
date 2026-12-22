"""Audit X337 in a checkout of the lane. Run from the repository root.

    swarm/sw run X337 swarm/X337/imports.py > swarm/X337/imports.txt

Use the project's check.py to read the actual imports (including private and
meta imports), ignoring comments. Count only project modules, roots included.
Compare against the previous proof route and the original X313 list by name.
"""
from pathlib import Path
import re
import subprocess
import sys

project = Path("lean-pressure")
sys.path.insert(0, str(project))
import check

base = "87849a7829937783e6739342c1fb4559e9203dbf"
trial = "713cbdfaf6242eceb662106d947e594ced81fa9b"
changed = ["QS/Proofs/DefiniteCircle.lean", "QS/Proofs/PressureP5Rigidity.lean"]
proof = "QS.Proofs."
top = [proof + name for name in (
    "PressureRigidity", "Rigidity", "Rigidity_witness",
    "AngularRigidity_witness_resonant", "AngularRigidity_witness_varying",
    "ForceFreeProfile_witness")]
old_proofs = {proof + name for name in (
    "PressureP6Rigidity", "ClockCurveExclusion", "CubicFirstExclusion", "QuarticRigidity")}


def git(*args):
    return subprocess.check_output(["git", *args], text=True)


def priced_groups():
    """The named 101 in X313's price.txt, grouped as in that file."""
    groups = {}
    for line in Path("swarm/X313/price.txt").read_text().splitlines():
        if line.startswith("by home"):
            break
        if m := re.match(r"^(2[35] \w+) +\d+ modules", line):
            group = groups[m[1]] = set()
        elif m := re.search(r" (QS\.\S+)$", line):
            group.add(m[1])
    return groups


def audit():
    assert git("diff", "--name-only", base, "--", str(project)).splitlines() == [
        str(project / path) for path in changed]
    assert not git("diff", "--name-only", trial, "--", str(project))
    files = check.project_files(project)
    tracked = git("ls-tree", "-r", "--name-only", trial + ":lean-pressure").splitlines()
    assert set(files) == {f for f in tracked if f == "QS.lean" or
                          (f.startswith("QS/") and f.endswith(".lean"))}
    rows, errors = check.read_register(project)
    assert not errors, errors
    assert {f for f in files if check.dir_class(f) in check.REGISTERED} <= rows.keys()
    frozen = [f for f, r in rows.items() if r["state"] == "frozen"]
    for path in frozen:
        assert check.sha256(project / path) == rows[path]["sha"], path
    hits = check.forbidden(project, changed)
    assert not hits, hits
    for path in changed:
        assert not re.search(r"\b(sorry|sorryAx|admit)\b", check.strip_lean((project / path).read_text()))
    print("Source", trial, "against", base)
    print(len(frozen), "frozen hashes match,", len(rows), "register rows. Both edited files pass the",
          "forbidden scan and contain no sorry, sorryAx or admit.")
    new = check.import_graph(project, files)
    old = new.copy()
    for path in changed:
        body = git("show", f"{base}:{project}/{path}")
        old[check.module_of(path)] = {m for _, m in check.imports_of(check.strip_lean(body))
                                      if m.startswith("QS.")}
    assert set().union(*old.values(), *new.values()) <= new.keys()
    print(len(new) - 1, "QS.* modules on disk (excluding QS.lean).")
    groups = priced_groups()
    priced = set().union(*groups.values())
    assert len(priced) == sum(map(len, groups.values())) == 101

    # Apply the eleven omitted edges of rounds/R25/X313_ending/static.py
    # to the parent route as a cross-check on the historical 101 names.
    cut = old.copy()
    for m, keywords in (
        ("QS.Proofs.QuarticRigidity", ("QuarticRigidityMoving",)),
        ("QS.Proofs.ClockCurveExclusionFilters", ("ClockHarmonic", "ClockDiskInputFive")),
        ("QS.Lib.ClockEndBalanceBounded", ("ClockBounded", "ClockDiskInputFive")),
    ):
        cut[m] = {n for n in old[m] if not any(k in n for k in keywords)}
    omitted = check.closure(old, top[:1]) - check.closure(cut, top[:1])
    print("Parent with static.py cuts:", len(omitted), "modules omitted,",
          len(omitted & priced), "of the 101 in X313/price.txt.")
    assert omitted == priced, sorted(omitted ^ priced)

    print("\nRoots   before   after   left   joined   X313 names remaining")
    for label, roots in [("30", [proof + "DefiniteCircle"]), ("44", top[:1]),
                         ("45", top[1:2]), ("44+45", top[:2]), ("guide", top)]:
        before = check.closure(old, roots)
        after = check.closure(new, roots)
        print(f"{label:6}  {len(before):5}   {len(after):5}   {len(before-after):4}   "
              f"{len(after-before):6}   {len(priced & after)}")
        assert priced | old_proofs <= before - after
        assert {proof + "PressureP5Rigidity", proof + "PressureP5Assembly",
                proof + "PressureP6Pi", proof + "DefiniteCircleAssembly"} <= after
        if label == "30":
            left, joined = before - after, after - before
        else:
            assert left == before - after and joined == after - before, label
    print("\nIdentical differences for all five rows.")
    for label, group in [*groups.items(), ("Other modules leaving", left - priced),
                         ("Modules joining", joined)]:
        print(f"\n{label} ({len(group)})")
        for mod in sorted(group):
            print(" ", mod)
    print("\nPASS. Static source and dependency checks only.")


if __name__ == "__main__":
    audit()
