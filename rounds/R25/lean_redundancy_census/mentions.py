#!/usr/bin/env python3
"""For each unreached declaration (unused_decls.txt): is its name written anywhere else in the sources of the
top closure? A declaration that no proof term reaches can still be needed by elaboration, e.g. an rfl lemma
in `simp only [...]` or `dsimp`, or a definition named in `unfold`. One that is written nowhere else is dead text.

usage: mentions.py <lean-pressure dir> <unused_decls.tsv> <modules.tsv> <out.tsv>

The test is textual: the last component of the name as a whole word in any file of the top closure, outside
the lines of every unreached declaration (mentions inside dead code do not count). Classes (column mentioned):
  no      written nowhere else in live code: dead text
  tactic  written on a line with simp, dsimp, unfold, simp_rw, simp_all, delta, norm_num or field_simp: possibly
          an elaboration-only use, keep it unless a build shows otherwise
  yes     written elsewhere in live code (mostly a generic name such as `zero` or `one` that means something else)
Generic last components count as mentioned, so the class "no" is a lower bound of the dead text.
"""
import collections, importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
spec = importlib.util.spec_from_file_location("check", os.path.join(REPO, "lean", "check.py"))
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

WORD = re.compile(r"[A-Za-z_][A-Za-z0-9_'!?₀-₉ₐ-ₜ]*(?:\.[A-Za-z_][A-Za-z0-9_'!?₀-₉ₐ-ₜ]*)*")


def main(argv):
    root, unused_tsv, modules_tsv, dst = argv[1:5]
    top = [l.split("\t")[0] for l in open(modules_tsv).read().split("\n")[1:] if l]
    # every word of every file: word -> set of (module, line)
    occ = collections.defaultdict(set)
    for m in top:
        p = os.path.join(root, m.replace(".", "/") + ".lean")
        src = check.strip_lean(check.read(p))
        for ln, line in enumerate(src.split("\n"), 1):
            for w in WORD.findall(line):
                parts = w.split(".")
                for i in range(len(parts)):
                    occ[parts[i]].add((m, ln))
                    if i + 1 < len(parts):
                        occ[parts[i] + "." + parts[i + 1]].add((m, ln))
    rows = [l.split("\t") for l in open(unused_tsv).read().split("\n")[1:] if l]
    # mentions inside unreached declarations are dead too: only mentions outside them count
    dead = collections.defaultdict(list)
    for r in rows:
        dead[r[0]].append((int(r[4]), int(r[5])))
    def live(mod, ln):
        return not any(a <= ln <= b for a, b in dead.get(mod, ()))
    tactic = {}
    for m in top:
        p = os.path.join(root, m.replace(".", "/") + ".lean")
        tactic[m] = check.strip_lean(check.read(p)).split("\n")
    out = []
    for r in rows:
        m, name, l0, l1 = r[0], r[1], int(r[4]), int(r[5])
        un = name
        mm = re.match(r"^_private\.(?:[^.]+\.)*?\d+\.(.*)$", name)
        if mm:
            un = mm.group(1)
        last = un.split(".")[-1]
        hits = [(mod, ln) for mod, ln in occ.get(last, ()) if not (mod == m and l0 <= ln <= l1) and live(mod, ln)]
        tac = any(re.search(r"\b(simp|dsimp|unfold|simp_rw|delta|simp_all|norm_num|field_simp)\b",
                            tactic[mod][ln - 1]) for mod, ln in hits)
        out.append(r + ["tactic" if tac else ("yes" if hits else "no"), str(len(hits))])
    with open(dst, "w") as f:
        f.write("module\tname\tkind\tflags\tline0\tline1\tlines\tobjs\treached_from\tmentioned\tmention_lines\n")
        for r in out:
            f.write("\t".join(r) + "\n")
    c = collections.Counter((r[9], "rfl" if "r" in r[3] else r[2]) for r in out)
    lines = collections.Counter()
    for r in out:
        lines[r[9]] += int(r[6])
    for k in sorted(c):
        print(k, c[k])
    print("lines", dict(lines))


if __name__ == "__main__":
    main(sys.argv)
