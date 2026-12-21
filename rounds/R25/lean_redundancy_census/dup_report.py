#!/usr/bin/env python3
"""Sort the duplicate groups (duplicates.txt) and the copied files (text_overlap.txt) into the classes of README.md.

usage: dup_report.py <repo root> <duplicates.tsv> <text_overlap.tsv> <module_costs.tsv> <out dir>

Writes <out dir>/dup_classes.txt (counts, the largest re-proofs, the helper lemmas proved in the most places)
and <out dir>/copy_families.txt (the copied file pairs with the lane that added each file, from git).
Classes of a statement group (k0: equal types; k1: equal after unfolding small project definitions):
  alias    the members are in one module and all but one have at most 200 term objects (a renamed restatement)
  reproof  members in two or more modules, or two substantial proofs in one module
k2 groups (equal binder multisets) are candidates only: the placeholder merges distinct variables.
"""
import collections, csv, os, re, subprocess, sys


def lane_of(repo, mod):
    f = "lean-pressure/" + mod.replace(".", "/") + ".lean"
    out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%ad %s", "--date=short", "--", f], cwd=repo,
                         capture_output=True, text=True).stdout.strip().split("\n")
    if not out or not out[-1]:
        return "?", "?"
    date, _, subj = out[-1].partition(" ")
    m = re.match(r"^\[?([MXUA]\d+[a-z]?|ORCH)\]?", subj)
    return (m.group(1) if m else "?"), date


def main(argv):
    repo, dup, overlap, costs, odir = argv[1:6]
    cost = {r["module"]: float(r["cost_s"] or 0) for r in csv.DictReader(open(costs), delimiter="\t")}
    rows = list(csv.DictReader(open(dup), delimiter="\t"))
    g = collections.defaultdict(list)
    for r in rows:
        if r["top_closure"] == "T":
            g[(r["level"], r["group"])].append(r)
    out = []
    P = out.append
    cls = collections.Counter()
    lines = collections.Counter()
    reproofs = []
    for (lv, k), v in g.items():
        if len(v) < 2:
            continue
        mods = {r["module"] for r in v}
        big = [r for r in v if int(r["value_objs"]) > 200]
        if lv == "def":
            c = "def"
        elif lv == "k2":
            c = "k2 candidate"
        elif len(mods) == 1 and len(big) <= 1:
            c = "alias"
        else:
            c = "reproof"
        cls[(lv, c)] += 1
        extra = sorted(v, key=lambda r: -int(r["value_objs"]))[1:]   # all but the largest member
        lines[(lv, c)] += sum(int(r["lines"]) for r in extra)
        if c in ("reproof", "def", "k2 candidate"):
            reproofs.append((sum(int(r["value_objs"]) for r in extra), lv, c, v))
    P("Statement and definition groups with at least two members in the top closure")
    P("level  class          groups  lines of the members beyond one per group")
    for key in sorted(cls):
        P("%-6s %-14s %6d  %6d" % (key[0], key[1], cls[key], lines[key]))
    P("")
    P("The 30 largest re-proofs and duplicate definitions (term objects beyond the largest member):")
    for objs, lv, c, v in sorted(reproofs, key=lambda x: -x[0])[:30]:
        P("  %s %s, %d objects:" % (lv, c, objs))
        for r in v:
            P("      %-46s %-70s %5s lines %8s objs  module %.0f s" % (r["module"], r["name"], r["lines"],
                                                                     r["value_objs"], cost.get(r["module"], 0)))
    # helper lemmas proved in the most places: last name component of k0/k1 re-proof members
    names = collections.Counter()
    for objs, lv, c, v in reproofs:
        if c == "reproof":
            for r in v:
                last = re.sub(r"^_private\..*?\.\d+\.", "", r["name"]).split(".")[-1]
                names[last.rstrip("'")] += 1
    P("")
    P("Names of the confirmed re-proofs (k0, k1) that recur most often:")
    P("  " + ", ".join("%s %d" % kv for kv in names.most_common(40)))
    # copy families from the text overlap
    fam = []
    lanes = {}
    for r in csv.DictReader(open(overlap), delimiter="\t"):
        for m in (r["module_a"], r["module_b"]):
            if m not in lanes:
                lanes[m] = lane_of(repo, m)
        fam.append(r)
    with open(os.path.join(odir, "copy_families.txt"), "w") as f:
        f.write("shared\tshare_of_smaller\tmodule_a\tlane_a\tdate_a\tcost_a\ttop_a\tmodule_b\tlane_b\tdate_b\tcost_b\t"
                "top_b\n")
        for r in fam:
            la, lb = lanes[r["module_a"]], lanes[r["module_b"]]
            f.write("\t".join([r["shared"], r["share_of_smaller"], r["module_a"], la[0], la[1], r["cost_a"],
                               r["top_a"], r["module_b"], lb[0], lb[1], r["cost_b"], r["top_b"]]) + "\n")
    this_round = [r for r in fam if max(lanes[r["module_a"]][1], lanes[r["module_b"]][1]) >= "2026-12-19"]
    P("")
    P("Copied file pairs (text_overlap.txt): %d, of which %d involve a file added from 19 Dec on (this round)" %
      (len(fam), len(this_round)))
    open(os.path.join(odir, "dup_classes.txt"), "w").write("\n".join(out) + "\n")
    print("\n".join(out[:12]))


if __name__ == "__main__":
    main(sys.argv)
