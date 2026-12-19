"""First test for the X312 brief: written-source volume per companion against recorded Lean time.

Reads lean-pressure/statements/*.md (the "Exact source" links of each companion), the overview's
page table and swarm/M273/companions.tsv. Prints, per companion: number of cited source files in
swarm/ and rounds/ (reviews and graph entries excluded), their bytes (whole files, deduplicated
within the companion), M273's recorded home seconds, and a crude count of case words in the
statement. Then the five overview groups, and the Spearman rank correlation of bytes and seconds.

Run from the repository root: python3 swarm/X312/brief/sources.py
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
STMT = os.path.join(ROOT, "lean-pressure", "statements")
LINK = re.compile(r"\]\((\.\./\.\./(?:swarm|rounds)/[^)#\s]+)")
CASEW = re.compile(r"\b(case|cases|branch|branches|exceptional|alternative|alternatives|split|either|both)\b", re.I)

# Overview p. 6 groups, by companion number (which part of the route each companion's sources sit in).
GROUPS = {
    "Action, extension, disk equations (X162), 12 pp": [1, 2, 3, 4, 5, 6, 7, 8, 17, 18, 19],
    "Singular Hessians (X156, X157), 47 pp": [9, 10, 11, 12, 13, 14, 15, 16],
    "Shared algebra and quartic (X85, X151, X153), 59 pp": [20, 21, 22, 23],
    "Transport in degrees 1-3 (X87, X152, X161, X165), 82 pp": [24, 25, 26, 27, 28, 29, 30],
    "Local rotation and continuation (X154, X155, R22), 46 pp": [31, 32, 33, 34, 35, 36, 37, 38, 39, 40],
    "Public results": [41, 42, 43, 44],
}


def m273_seconds():
    out = {}
    path = os.path.join(ROOT, "swarm", "M273", "companions.tsv")
    with open(path) as f:
        rows = [l.rstrip("\n").split("\t") for l in f if not l.startswith("#")]
    head = rows[0]
    i_num, i_sec = head.index("num"), head.index("home_seconds")
    for r in rows[1:]:
        out[int(r[i_num])] = int(r[i_sec] or 0)
    return out


def companions():
    res = {}
    for name in sorted(os.listdir(STMT)):
        if not name.endswith(".md"):
            continue
        text = open(os.path.join(STMT, name)).read()
        m = re.match(r"#\s*(\d+)\.", text)
        if not m:
            continue
        num = int(m.group(1))
        files = set()
        for rel in LINK.findall(text):
            p = os.path.normpath(os.path.join(STMT, rel))
            base = os.path.basename(p)
            if base.startswith("REVIEW") or "/review/" in p or base == "companions.md":
                continue
            if os.path.isfile(p):
                files.add(p)
        size = sum(os.path.getsize(p) for p in files)
        res[num] = (name[:-3], len(files), size, len(CASEW.findall(text)), len(text))
    return res


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2.0
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    n = len(a)
    ma, mb = sum(ra) / n, sum(rb) / n
    cov = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    va = sum((x - ma) ** 2 for x in ra) ** 0.5
    vb = sum((y - mb) ** 2 for y in rb) ** 0.5
    return cov / (va * vb)


def main():
    sec = m273_seconds()
    comp = companions()
    if len(comp) != 44:
        print(f"expected 44 statements, found {len(comp)}")
        sys.exit(3)
    tot_b = sum(v[2] for v in comp.values())
    tot_s = sum(sec.get(n, 0) for n in comp)
    print("num  companion                    files   source_kB  src%   lean_s  lean%  casewords")
    for n in sorted(comp):
        name, nf, b, cw, _ = comp[n]
        s = sec.get(n, 0)
        print(f"{n:3d}  {name:27s} {nf:5d} {b/1000:10.1f} {100*b/tot_b:5.1f} {s:8d} {100*s/max(tot_s,1):5.1f}  {cw:5d}")
    print(f"\ntotal cited source {tot_b/1000:.0f} kB (whole files, shared files counted per companion); "
          f"M273 home seconds {tot_s}")
    print("\nOverview groups (pages from the overview, p. 6):")
    for g, nums in GROUPS.items():
        b = sum(comp[n][2] for n in nums)
        s = sum(sec.get(n, 0) for n in nums)
        print(f"  {g:62s} source {100*b/tot_b:5.1f} %   Lean {100*s/max(tot_s,1):5.1f} %")
    nums = sorted(comp)
    print(f"\nSpearman(source bytes, Lean seconds) over 44 companions: "
          f"{spearman([comp[n][2] for n in nums], [sec.get(n,0) for n in nums]):.2f}")
    timed = [n for n in nums if sec.get(n, 0) > 0]
    print(f"Spearman over the {len(timed)} companions with recorded time: "
          f"{spearman([comp[n][2] for n in timed], [sec[n] for n in timed]):.2f}")
    top = sorted(nums, key=lambda n: -comp[n][2])[:10]
    print("Ten largest by cited source: " + ", ".join(f"{n} ({comp[n][2]//1000} kB)" for n in top))
    print(f"  they hold {100*sum(comp[n][2] for n in top)/tot_b:.0f} % of cited source bytes")


if __name__ == "__main__":
    main()
