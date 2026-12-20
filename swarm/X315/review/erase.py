"""Referee: declarations of every changed QS file, base vs final, after erasing numeric type ascriptions.
Independent of swarm/X315/terms.py: keyed by declaration name across files, normalizes both sides."""
import collections, re, subprocess, sys
base, final = sys.argv[1], sys.argv[2]
git = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True).stdout
files = git("diff", "--name-only", base, final, "--", "lean-pressure/QS/").split()
head = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|public|noncomputable|protected)\s+)*(theorem|lemma|def|abbrev|structure|instance|inductive)\s+(\S+)")
lit = r"-?\d+(?:/\d+)?"
def norm(t):
    t = re.sub(r"\((" + lit + r") : (?:ℕ|ℤ|ℚ|ℝ|F|R)\)", r"\1", t)
    while True:
        u = re.sub(r"\((" + lit + r")\)", r"\1", t)
        if u == t: return t
        t = u
def decls(rev):
    out, where, other = {}, {}, collections.Counter()
    for f in files:
        src = git("show", f"{rev}:{f}")
        cur = None
        for line in src.splitlines():
            m = head.match(line)
            if m:
                cur = m.group(2); out[cur] = [line]; where[cur] = f
            elif cur and (line.startswith((" ", "\t")) ):
                out[cur].append(line)
            else:
                cur = None
                if line.strip() and not line.startswith(("--", "set_option")):
                    other[(f.rsplit("/",1)[1], line)] += 1
    return {k: norm("\n".join(v)) for k, v in out.items()}, where, other
a, wa, oa = decls(base); b, wb, ob = decls(final)
print("changed files", len(files), "declarations", len(a), "->", len(b))
print("only in base:", sorted(set(a) - set(b)))
print("only in final:", sorted(set(b) - set(a)))
diff = [k for k in set(a) & set(b) if a[k] != b[k]]
print("same name, different normalized text:", len(diff))
for k in sorted(diff)[:40]:
    print("  ", k, wa[k].rsplit("/",1)[1], "->", wb[k].rsplit("/",1)[1])
moved = [k for k in set(a) & set(b) if wa[k] != wb[k]]
print("moved between files:", len(moved))
for k in sorted(moved): print("  ", k, wa[k].rsplit("/",1)[1], "->", wb[k].rsplit("/",1)[1])
