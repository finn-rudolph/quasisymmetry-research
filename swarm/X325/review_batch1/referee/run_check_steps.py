"""Steps 1 (register and hashes) and 2 (forbidden constructs) of lean/check.py, on the files on disk."""
import importlib.util, os, re, sys
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("check", os.path.join(root, "check.py"))
ck = importlib.util.module_from_spec(spec); spec.loader.exec_module(ck)
os.chdir(root)
files = ck.project_files(root)
graph = ck.import_graph(root, files)
rows, problems = ck.read_register(root)
fails = list(problems)
for f, r in sorted(rows.items()):
    exists = os.path.isfile(os.path.join(root, f))
    if r["state"] == "frozen":
        if not re.match(r"^[0-9a-f]{64}$", r["sha"]): fails.append("%s frozen without sha" % f)
        elif not exists: fails.append("%s frozen but missing" % f)
        elif ck.sha256(os.path.join(root, f)) != r["sha"]: fails.append("%s frozen, sha differs" % f)
for rel in files:
    if ck.dir_class(rel) in ck.REGISTERED and rel not in rows:
        fails.append("%s: no row in STATEMENTS.md" % rel)
print("step 1: %d rows, %d frozen, %d project files, %d failures" % (len(rows), sum(r["state"] == "frozen" for r in rows.values()), len(files), len(fails)))
for f in fails: print("   ", f)
hits = ck.forbidden(root, files)
print("step 2: %d forbidden hits in %d files" % (len(hits), len(files)))
for h in hits[:20]: print("   ", h)
batch = ["QS/Defs/PressureConic.lean", "QS/Statements/ThirdSpeedExclusion.lean", "QS/Lib/ConicType.lean", "QS/Proofs/ThirdSpeedExclusion.lean"]
print("batch files:")
for b in batch:
    r = rows.get(b)
    print("   %-44s class %-10s row: %s  sha256 %s" % (b, ck.dir_class(b), ("state %s, review %s" % (r["state"], r["review"])) if r else "none (not required)", ck.sha256(os.path.join(root, b))[:16]))
    print("      forbidden hits:", [h for h in hits if h.startswith(b)])
# the frozen files 26C imports
clo = ck.closure(graph, {ck.module_of(batch[1])})
print("project modules in the import closure of the statement:", sorted(clo))
for m in sorted(clo):
    f = ck.file_of(m); r = rows.get(f)
    print("   %-36s %s" % (f, (r["state"] + (" sha ok" if r["state"] == "frozen" and ck.sha256(os.path.join(root, f)) == r["sha"] else "")) if r else "no row"))
