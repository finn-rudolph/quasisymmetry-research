"""Dependency closure of graph facts (depends_on and assumes edges), for the M144 review.

Usage: python dep_closure.py ROOT_ID [ROOT_ID ...] --forbid ID [ID ...]
Prints the closure size and whether any forbidden id is reached (with a path)."""
import re, sys, pathlib, tomllib
G = pathlib.Path(__file__).resolve().parents[3] / "knowledge" / "graph"
def load(i):
    t = (G / f"{i}.md").read_text()
    m = re.match(r"\+\+\+\n(.*?)\n\+\+\+", t, re.S)
    return tomllib.loads(m.group(1))
def edges(i):
    d = load(i); out = []
    for ev in d.get("evidence", []):
        out += [x.split("|")[0] for x in ev.get("depends_on", [])]
    out += [x.split("|")[0] for x in d.get("assumes", [])]
    for k in ("depends_on",):
        out += [x.split("|")[0] for x in d.get(k, [])]
    return out
args = sys.argv[1:]
k = args.index("--forbid")
roots, forbid = args[:k], set(args[k + 1:])
seen, parent, stack = set(roots), {r: None for r in roots}, list(roots)
while stack:
    i = stack.pop()
    for j in edges(i):
        if j not in seen:
            seen.add(j); parent[j] = i; stack.append(j)
print("closure size", len(seen))
for f in forbid:
    if f in seen:
        p, path = f, []
        while p: path.append(p); p = parent[p]
        print("REACHED", f, "via", " <- ".join(path))
    else:
        print("not reached", f)
