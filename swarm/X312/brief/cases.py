"""First test for the X312 brief, part 2: where the case distinctions of the formal proof sit.

For each non-data Lean module of lean-pressure (Proofs, Lib) with a home companion in
swarm/M273/modules.tsv, count proof-level case splits: `by_cases`, `rcases`/`obtain` patterns
containing an alternative `|` inside the pattern, `cases`/`induction` with `with` arms, `match`
arms (lines starting with `|`), `interval_cases`, `fin_cases`, `split_ifs`, `omega`-free.
Also count theorem/lemma declarations. Shared modules count once for each home companion.
The count is a crude text proxy for "large case distinction": the formalization's splits mirror
the mathematics only roughly. Reports per companion and per overview group.

Run from the repository root: python3 swarm/X312/brief/cases.py
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
LP = os.path.join(ROOT, "lean-pressure")
SPLIT = [
    ("by_cases", re.compile(r"\bby_cases\b")),
    ("rcases_alt", re.compile(r"\b(?:rcases|obtain)\b[^\n]*⟨?[^\n]*\|")),
    ("cases_arms", re.compile(r"^\s*\|\s*(?:inl|inr|zero|succ|intro|[A-Za-z_.]+)\b", re.M)),
    ("fin_interval", re.compile(r"\b(?:fin_cases|interval_cases|split_ifs|decide)\b")),
]
DECL = re.compile(r"^\s*(?:private\s+|protected\s+)?(?:theorem|lemma)\s", re.M)
GROUPS = {
    "action/extension/disk (1-8,17-19)": [1, 2, 3, 4, 5, 6, 7, 8, 17, 18, 19],
    "singular Hessians (9-16)": [9, 10, 11, 12, 13, 14, 15, 16],
    "particular algebra and quartic (20-23)": [20, 21, 22, 23],
    "transport degrees 1-3 (24-30)": [24, 25, 26, 27, 28, 29, 30],
    "rotation and continuation (31-40)": [31, 32, 33, 34, 35, 36, 37, 38, 39, 40],
    "public (41-44)": [41, 42, 43, 44],
}


def main():
    names = {}
    for f in os.listdir(os.path.join(LP, "statements")):
        if f.endswith(".md"):
            t = open(os.path.join(LP, "statements", f)).read(200)
            m = re.match(r"#\s*(\d+)\.", t)
            if m:
                names[f[:-3]] = int(m.group(1))
    path = os.path.join(ROOT, "swarm", "M273", "modules.tsv")
    rows = [l.rstrip("\n").split("\t") for l in open(path) if not l.startswith("#")]
    head = rows[0]
    i_mod, i_dir, i_home = head.index("module"), head.index("dir"), head.index("home")
    per = {n: {"mods": 0, "decl": 0, "split": 0} for n in range(1, 45)}
    missing = 0
    for r in rows[1:]:
        if r[i_dir] not in ("Proofs", "Lib") or not r[i_home]:
            continue
        rel = r[i_mod].replace(".", "/") + ".lean"
        p = os.path.join(LP, rel)
        if not os.path.isfile(p):
            missing += 1
            continue
        text = open(p, errors="replace").read()
        if len(text) > 400_000:  # generated tables, not proof text
            continue
        splits = sum(len(rx.findall(text)) for _, rx in SPLIT)
        decl = len(DECL.findall(text))
        homes = []
        for h in r[i_home].split("+"):
            m = re.match(r"\s*(\d+)\b", h)
            if m:
                homes.append(int(m.group(1)))
        for n in homes:
            if n in per:
                per[n]["mods"] += 1
                per[n]["decl"] += decl
                per[n]["split"] += splits
    if missing:
        print(f"note: {missing} module files not found")
    tot = sum(v["split"] for v in per.values())
    if tot == 0:
        print("no splits counted; home column format not understood")
        sys.exit(3)
    print("num  modules  theorems  splits  split%")
    for n in range(1, 45):
        v = per[n]
        print(f"{n:3d} {v['mods']:8d} {v['decl']:9d} {v['split']:7d} {100*v['split']/tot:6.1f}")
    print()
    for g, nums in GROUPS.items():
        s = sum(per[n]["split"] for n in nums)
        d = sum(per[n]["decl"] for n in nums)
        print(f"  {g:42s} splits {100*s/tot:5.1f} %   theorems {d}")


if __name__ == "__main__":
    main()
