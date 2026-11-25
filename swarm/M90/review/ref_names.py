# Last updated 2026-11-24 20:22 by the referee of M90 (Claude Opus 5.5)
"""Referee of M90: Singular identifiers that are also ring variables.  `ideal G = ...` shadows a ring variable G while
the generators of this and later ideals are read, silently.  Before the referee's fix check_basis gave holds True for
(x) = (x, G) and (x) = (x, F), and from_msolve_input read a file with a variable I as the ideal (-1, x - 2)
(REVIEW.md, Errors 1).  After the fix: correct answers, or a ValueError.  Also: builtin names fail closed."""
import os
import tempfile

from qslib import singular as S

cases = [("G", ["x"], ["x", "G"]), ("F", ["x"], ["x", "F"]), ("S", ["x"], ["x", "S"]), ("r", ["x"], ["x", "r"]),
         ("y (control)", ["x"], ["x", "y"])]
for label, G, F in cases:
    c = S.check_basis(G, F, char=0, variables=F)
    print("check_basis (x) vs (x, %s): ok %s is_gb %s F_in_G %s G_in_F %s holds %s %s"
          % (label, c.ok, c.is_gb, c.F_in_G, c.G_in_F, c.ok and c.holds, c.run.reason[:60]))
d = tempfile.mkdtemp()
for vs in (["r", "x"], ["I", "x"], ["x", "y"]):
    p = os.path.join(d, "a.ms")
    with open(p, "w") as fh:
        fh.write("%s\n0\n1*%s-1,\n1*%s-2\n" % (",".join(vs), vs[0], vs[1]))
    try:
        rt, it = S.from_msolve_input(p)
    except ValueError as e:
        print("from_msolve_input, variables %s: ValueError (%s)" % (vs, str(e).replace(d, "<tmp>")[:90]))
        continue
    run = S.run(rt + "\n" + it + "\n" + S.emit("I", "I"))
    print("from_msolve_input, variables %s: ok %s, ideal read as %r" % (vs, run.ok, run.raw_values.get("I")))
for v in ["size", "lead", "std", "reduce", "short", "basering", "LG", "LS", "LGs", "SF"]:
    try:
        c = S.check_basis(["x"], ["x", v], char=0, variables=["x", v])
        print("variable %-8s: ok %s F_in_G %s holds %s" % (v, c.ok, c.F_in_G, c.ok and c.holds))
    except ValueError as e:
        print("variable %-8s: ValueError %s" % (v, e))
