"""Steps 1 and 2 of lean-pressure/check.py (register and hashes, forbidden constructs) on the whole package,
with check.py's own functions. The build and the axioms are checked on the lane's modules only, see result.md.
Run from the checkout root:  python3 swarm/M274/partial_check.py"""
import os, sys
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lean-pressure")
root = os.path.normpath(root)
sys.path.insert(0, root)
import check as C
os.chdir(root)
files = C.project_files(root)
rows, problems = C.read_register(root)
fails = list(problems)
for f, r in sorted(rows.items()):
    exists = os.path.isfile(os.path.join(root, f))
    if r["state"] == "frozen":
        if not r["sha"]:
            fails.append("%s frozen without sha" % f)
        elif not exists:
            fails.append("%s frozen but missing" % f)
        elif C.sha256(os.path.join(root, f)) != r["sha"]:
            fails.append("%s frozen, sha differs" % f)
    elif r["state"] in ("draft", "review", "reviewed") and not exists:
        fails.append("%s: row but no file" % f)
for f in files:
    if C.dir_class(f) in ("Defs", "Statements", "Data") and f not in rows:
        fails.append("%s: no row" % f)
mine = [f for f, r in rows.items() if "M274" in open("STATEMENTS.md").read().split("\n")[r["line"] - 1]]
for f in sorted(mine):
    ok = C.sha256(os.path.join(root, f)) == rows[f]["sha"]
    print("row %-45s sha %s" % (f, "matches" if ok else "DIFFERS"))
    if not ok:
        fails.append("%s: sha of the draft row differs" % f)
nfrozen = sum(1 for r in rows.values() if r["state"] == "frozen")
print("step 1: %d rows, %d frozen, %d project files" % (len(rows), nfrozen, len(files)))
hits = C.forbidden(root, files)
print("step 2: %d forbidden-construct hits" % len(hits))
fails += hits
for x in fails:
    print("FAIL", x)
print("PASS (steps 1 and 2)" if not fails else "FAILED")
sys.exit(1 if fails else 0)
