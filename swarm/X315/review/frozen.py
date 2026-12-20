"""Referee check of X315: frozen rows and files between two revisions (git objects only)."""
import hashlib, re, subprocess, sys

def show(rev, path):
    r = subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True)
    return r.stdout if r.returncode == 0 else None

def rows(rev):
    text = show(rev, "lean-pressure/STATEMENTS.md").decode()
    out = {}
    for line in text.splitlines():
        if not line.startswith("| `"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        path = cells[0].strip("`")
        out[path] = (cells[-2], cells[-1], line)
    return out

base, new = sys.argv[1], sys.argv[2]
rb, rn = rows(base), rows(new)
frozen_b = {p for p, (s, h, l) in rb.items() if s.startswith("frozen")}
frozen_n = {p for p, (s, h, l) in rn.items() if s.startswith("frozen")}
print(f"frozen rows: {base[:7]} {len(frozen_b)}, {new[:7]} {len(frozen_n)}")
print("frozen set equal:", frozen_b == frozen_n)
bad = 0
for p in sorted(frozen_b | frozen_n):
    lb, ln = rb.get(p, (None, None, None))[2], rn.get(p, (None, None, None))[2]
    if lb != ln:
        print("ROW CHANGED", p); bad += 1
    for rev, r in ((base, rb), (new, rn)):
        data = show(rev, "lean-pressure/" + p)
        if data is None:
            print("MISSING", rev[:7], p); bad += 1; continue
        h = hashlib.sha256(data).hexdigest()
        if p in r and h != r[p][1]:
            print("HASH MISMATCH", rev[:7], p, h, r[p][1]); bad += 1
    if show(base, "lean-pressure/" + p) != show(new, "lean-pressure/" + p):
        print("CONTENT CHANGED", p); bad += 1
# every row (draft too) hash matches its file at new
mism = 0
for p, (s, h, l) in rn.items():
    data = show(new, "lean-pressure/" + p)
    if data is None:
        print("row without file", p); mism += 1; continue
    if re.fullmatch(r"[0-9a-f]{64}", h) and hashlib.sha256(data).hexdigest() != h:
        print("draft hash mismatch", p); mism += 1
print("rows", len(rn), "row/file mismatches", mism)
# Data/Defs/Statements files without rows
ls = subprocess.run(["git", "ls-tree", "-r", "--name-only", new, "lean-pressure/QS/"], capture_output=True, text=True).stdout.split()
for f in ls:
    q = f[len("lean-pressure/"):]
    if re.match(r"QS/(Defs|Statements|Data)/", q) and q not in rn:
        print("NO ROW", q); mism += 1
print("frozen problems", bad, "other problems", mism)
