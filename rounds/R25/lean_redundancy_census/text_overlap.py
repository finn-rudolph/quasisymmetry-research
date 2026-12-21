#!/usr/bin/env python3
"""Pairs of lean-pressure source files that share many lines (copied or ported material).

usage: text_overlap.py <lean-pressure dir> <module_costs.tsv> <out.tsv>

A line counts if, after removing comments and strings and collapsing whitespace, it has at least 25
characters, is not an import, and occurs in at most 12 files (more is boilerplate). For each pair of files
the report gives the shared lines and their share of the smaller file. Pairs with at least 20 shared lines
and 30 % of the smaller file are listed.
"""
import collections, importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
spec = importlib.util.spec_from_file_location("check", os.path.join(REPO, "lean", "check.py"))
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


def norm_lines(path):
    src = check.strip_lean(check.read(path), blank_strings=False)
    out = set()
    for ln in src.split("\n"):
        s = " ".join(ln.split())
        if len(s) >= 25 and not re.match(r"^(public |private )?(meta )?import ", s):
            out.add(s)
    return out


def main(argv):
    root, costs, dst = argv[1:4]
    info = {}
    for ln in open(costs).read().split("\n")[1:]:
        p = ln.split("\t")
        if len(p) > 3:
            info[p[0]] = (p[1], p[2])
    files = [f for f in check.project_files(root) if f.startswith("QS/")]
    lines = {check.module_of(f): norm_lines(os.path.join(root, f)) for f in files}
    where = collections.defaultdict(list)
    for m, ls in lines.items():
        for l in ls:
            where[l].append(m)
    pair = collections.Counter()
    for l, ms in where.items():
        if 2 <= len(ms) <= 12:
            for i in range(len(ms)):
                for j in range(i + 1, len(ms)):
                    a, b = sorted((ms[i], ms[j]))
                    pair[(a, b)] += 1
    rows = []
    for (a, b), n in pair.items():
        small = min(len(lines[a]), len(lines[b]))
        if n >= 20 and n >= 0.3 * small:
            rows.append((n, a, b, len(lines[a]), len(lines[b])))
    rows.sort(reverse=True)
    with open(dst, "w") as f:
        f.write("shared\tshare_of_smaller\tmodule_a\tlines_a\ttop_a\tcost_a\tmodule_b\tlines_b\ttop_b\tcost_b\n")
        for n, a, b, la, lb in rows:
            ia, ib = info.get(a, ("?", "")), info.get(b, ("?", ""))
            f.write("%d\t%.2f\t%s\t%d\t%s\t%s\t%s\t%d\t%s\t%s\n" % (n, n / min(la, lb), a, la, ia[0], ia[1],
                                                                  b, lb, ib[0], ib[1]))
    print("%d files, %d pairs listed" % (len(files), len(rows)))


if __name__ == "__main__":
    main(sys.argv)
