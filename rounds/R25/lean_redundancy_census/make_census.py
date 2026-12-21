#!/usr/bin/env python3
"""Write Census.lean: `import Lean`, one import per module of lean-pressure/QS (or of a list), the output
directory and the top roots, then census_body.lean.

usage: make_census.py <lean-pressure dir> <outdir> <Census.lean> [--modules m1,m2,...] [--roots r1,r2,...]
"""
import os, sys

TOP = ["QS.PressureRigidity.proof", "QS.Rigidity.proof", "QS.Rigidity_witness.proof",
       "QS.AngularRigidity_witness_resonant.proof", "QS.AngularRigidity_witness_varying.proof",
       "QS.ForceFreeProfile_witness.proof"]


def main(argv):
    root, outdir, dst = argv[1:4]
    mods, roots = None, TOP
    rest = argv[4:]
    while rest:
        if rest[0] == "--modules":
            mods = rest[1].split(","); rest = rest[2:]
        elif rest[0] == "--roots":
            roots = rest[1].split(","); rest = rest[2:]
        else:
            sys.exit("unknown argument " + rest[0])
    if mods is None:
        mods = []
        for d, _, fs in os.walk(os.path.join(root, "QS")):
            for f in fs:
                if f.endswith(".lean"):
                    rel = os.path.relpath(os.path.join(d, f), root)
                    mods.append(rel[:-5].replace("/", "."))
        mods.sort()
    body = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "census_body.lean")).read()
    with open(dst, "w") as f:
        f.write("import Lean\n" + "".join("import %s\n" % m for m in mods))
        f.write('\ndef OUTDIR : String := "%s"\n' % outdir)
        f.write("def TOPROOTS : Array Lean.Name := #[%s]\n\n" % ", ".join("`" + r for r in roots))
        f.write(body)
    print("%s: %d imports, %d roots" % (dst, len(mods), len(roots)))


if __name__ == "__main__":
    main(sys.argv)
