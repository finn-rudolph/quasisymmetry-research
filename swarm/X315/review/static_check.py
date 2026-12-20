"""Referee: steps 1 (register, hashes) and 2 (forbidden constructs) of lean/check.py on an extracted tree, no build."""
import os, re, sys
sys.path.insert(0, sys.argv[1])  # directory holding check.py
import check as C
root = os.path.abspath(sys.argv[2])
files = C.project_files(root)
graph = C.import_graph(root, files)
rows, problems = C.read_register(root)
fails = list(problems)
for f, r in sorted(rows.items()):
    p = os.path.join(root, f)
    if r["state"] == "frozen" and (not os.path.isfile(p) or C.sha256(p) != r["sha"]):
        fails.append("frozen mismatch " + f)
for rel in files:
    if C.dir_class(rel) in C.REGISTERED and rel not in rows:
        fails.append("no row " + rel)
hits = C.forbidden(root, files)
print(len(rows), "rows,", sum(r["state"] == "frozen" for r in rows.values()), "frozen;", len(files), "files;", len(graph), "graph nodes")
print("register/hash problems:", fails)
print("forbidden hits:", len(hits)); [print("  ", h) for h in hits[:20]]
