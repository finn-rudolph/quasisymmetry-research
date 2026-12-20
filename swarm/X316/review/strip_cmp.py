import re, sys, os
def strip(t):
    # remove nested block comments /- ... -/ (incl. docstrings) and line comments
    out, i, depth = [], 0, 0
    while i < len(t):
        if t.startswith("/-", i):
            depth += 1; i += 2; continue
        if depth and t.startswith("-/", i):
            depth -= 1; i += 2; continue
        if depth: i += 1; continue
        if t.startswith("--", i):
            j = t.find("\n", i); i = len(t) if j < 0 else j; continue
        out.append(t[i]); i += 1
    s = "".join(out)
    return [l.rstrip() for l in s.split("\n") if l.strip()]
real, blind = sys.argv[1], sys.argv[2]
bad = 0
for dp, _, fs in os.walk(blind):
    for f in fs:
        if not f.endswith(".lean"): continue
        b = os.path.join(dp, f); rel = os.path.relpath(b, blind)
        r = os.path.join(real, rel)
        if strip(open(r).read()) != strip(open(b).read()):
            bad += 1; print("DIFF", rel)
        else:
            print("same", rel)
print("differences:", bad)
