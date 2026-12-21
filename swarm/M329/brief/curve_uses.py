#!/usr/bin/env python3
"""First test of the M329 brief: where 25's proof reads Curve's level-six fields.

usage: curve_uses.py <lean-pressure dir> <X313 price.txt>

Static only (import headers and text): no Lean is built.
1. The import closure of QS.Proofs.ClockCurveExclusion (25) and QS.Proofs.CubicFirstExclusion (26).
2. Inside it, the modules downstream of QS.Lib.ClockCurveExclusionCurve (they may see `Curve`).
3. In those, every direct use of the fields `rows`, `active`, `finite` of a Curve (`<x>.rows` with x = u, v.u,
   z.u, ...), the row index read (`rows.2 m`), and the bound passed with it.
4. Which of these modules are in X313's cut (price.txt lists the 101 removed modules).
"""
import os, re, sys, collections

root, price = sys.argv[1], sys.argv[2]
qs = os.path.join(root, "QS")
mods = {}
for dp, _, fs in os.walk(qs):
    for f in fs:
        if f.endswith(".lean"):
            p = os.path.join(dp, f)
            m = os.path.relpath(p, root)[:-5].replace(os.sep, ".")
            mods[m] = p
imp = {}
for m, p in mods.items():
    s = []
    with open(p) as fh:
        for ln in fh:
            t = ln.strip()
            mm = re.match(r"^(?:public\s+)?(?:meta\s+)?import\s+(\S+)", t)
            if mm:
                s.append(mm.group(1))
            elif t and not t.startswith(("module", "--", "/-", "prelude")) and not mm:
                if t.startswith(("@[", "namespace", "open", "section", "noncomputable", "set_option", "/--", "theorem", "def", "public", "variable", "private", "universe", "local")):
                    break
    imp[m] = [x for x in s if x in mods]

def closure(tops):
    seen, st = set(), list(tops)
    while st:
        x = st.pop()
        if x in seen: continue
        seen.add(x); st.extend(imp.get(x, []))
    return seen

c25 = closure(["QS.Proofs.ClockCurveExclusion"])
c26 = closure(["QS.Proofs.CubicFirstExclusion"])
cl = c25 | c26
base = "QS.Lib.ClockCurveExclusionCurve"
down = {m for m in cl if base in closure([m])}
cut = set()
for ln in open(price):
    if ln.startswith("by home"):
        break
    mm = re.match(r"^\s*[\d.]+\s+[\d.]+\s+[\d.]+\s+\S\s+(QS\.\S+)", ln)
    if mm:
        cut.add(mm.group(1))
print(f"closure of 25: {len(c25)} modules; of 25 and 26: {len(cl)}")
print(f"downstream of Curve inside it: {len(down)}; of these in X313's cut list: {len(down & cut)}")
print(f"modules of the cut list found in the tree: {len(cut & set(mods))}")

pat = re.compile(r"\b((?:[A-Za-z_][\w']*\.)*u)\.(rows|active|finite)\b")
uses = collections.defaultdict(list)
for m in sorted(down):
    lines = open(mods[m]).read().split("\n")
    for i, ln in enumerate(lines):
        code = ln.split("--")[0]
        for mm in pat.finditer(code):
            ctx = " ".join(x.strip() for x in lines[max(0, i - 1):i + 1])
            uses[m].append((i + 1, mm.group(2), ctx[-150:]))
print()
print("direct uses of Curve fields (module, in cut?, line, field, context):")
tot = collections.Counter()
for m in sorted(uses):
    for (l, f, ctx) in uses[m]:
        tot[f] += 1
        flag = "CUT" if m in cut else "   "
        r = re.findall(r"rows\.2 (\d)", ctx)
        print(f"{m.replace('QS.', '')}\t{flag}\t{l}\t{f}\t{('rows.2 ' + ','.join(r)) if r else ''}\t{ctx}")
print()
print("totals:", dict(tot), "in", len(uses), "modules;", len([m for m in uses if m in cut]), "of them in the cut")
lvl5 = re.compile(r"rows\.2 5|Q d 5|C d 5|Quintic|checked_five|\bFive\b|five_input|FiveCurve")
print()
print("modules downstream of Curve that name level-five objects (Q d 5, C d 5, rows.2 5, Quintic, Five...):")
for m in sorted(down):
    t = open(mods[m]).read()
    hits = sorted(set(lvl5.findall(t)))
    if hits:
        print(f"{m.replace('QS.', '')}\t{'CUT' if m in cut else '   '}\t{' '.join(hits)}")

# Which modules of the closure have a compiled module in the local cache (for local probes)?
olean = lambda m: os.path.exists(os.path.join(root, ".lake", "build", "lib", "lean", *m.split(".")) + ".olean")
have = {m for m in cl if olean(m)}
print()
print(f"local cache: {len(have & c25)} of {len(c25)} modules of 25's closure, {len(have & cl)} of {len(cl)} of 25 and 26")
miss = sorted(m for m in down if not olean(m))
print(f"downstream of Curve without a local compiled module: {len(miss)}")
print("  e.g. " + " ".join(x.replace("QS.", "") for x in miss[:12]))
