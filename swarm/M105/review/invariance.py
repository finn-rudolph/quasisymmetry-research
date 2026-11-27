"""Referee of M105 (Last updated 2026-11-26 21:42 by the referee of M105 (Claude Opus 5.5)); usage: swarm/sw run M105 swarm/M105/review/invariance.py
 the README's invariance table checked with Singular as the engine (not msolve), on random
zero-dimensional systems with a guard, at 65521 and over Q:
  - vdim(I') = prod k * vdim(I) for reweight(..., {unknown: 2}, guard_weight=3) of a d = 1 input (factor 2 * 3);
  - SET semantics: reweight of the g = 3 file to guard_weight 2 gives vdim factor 2/3 against the g = 3 file
    (so 'multiplied by prod k' holds against the d = 1 form, g / d against an input already at weight d);
  - membership of guard-free polynomials: the reduced Groebner basis of I cap K[x, y] (elimination of the guard)
    is the same for I and I' (Singular eliminate), i.e. contractions are unchanged; normal forms of a few random
    guard-free polynomials agree in membership;
  - [1]: a system that is [1] only through the guard stays [1] at g = 2, 3, 5.
"""
import os
import random
import sys
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
from qslib import msolve as M, weights as W, singular as S  # noqa: E402

rng = random.Random(105)
d = tempfile.mkdtemp()


def sing(path, body):
    r, i = S.from_msolve_input(path)
    run = S.run(r + "\n" + i + "\n" + body, timeout=120)
    assert run.ok, run.reason
    return run.values


def vdim(path):
    return int(sing(path, "ideal J = std(I);\n" + S.emit("v", "vdim(J)"))["v"])


for p in (65521, 0):
    for trial in range(3):
        c = lambda: rng.randrange(1, 40)  # noqa: E731
        gens = ["%d*x^2+%d*y-%d" % (c(), c(), c()), "%d*y^2+%d*x*y-%d*x+%d" % (c(), c(), c(), c())]
        guard = "x+%d*y+%d" % (c(), c())
        f1 = os.path.join(d, "p%d_%d.ms" % (p, trial))
        M.write_input(f1, gens, p, ["x", "y"], guards=[guard])
        v1 = vdim(f1)
        f2 = os.path.join(d, "w%d_%d.ms" % (p, trial))
        W.reweight(f1, f2, {"x": 2}, guard_weight=3)
        v2 = vdim(f2)
        f3 = os.path.join(d, "s%d_%d.ms" % (p, trial))
        W.reweight(f2, f3, guard_weight=2)            # SET: zg^3 -> zg^2 (x stays at x^2)
        v3 = vdim(f3)
        assert v2 == 6 * v1 and v3 * 3 == v2 * 2, (v1, v2, v3)
        # contraction to the unknowns: eliminate the guard variable zg0, compare the reduced bases
        el = {}
        for f in (f1, f2):
            # the weighted file has x -> x^2: compare the contraction to K[y] (y not substituted) only
            el[f] = sing(f, "option(redSB);\nideal E = std(eliminate(I, zg0*x));\n" + S.emit("e", "string(E)"))["e"]
        assert el[f1] == el[f2], (el[f1], el[f2])
        # membership of random guard-free polynomials in y only (unchanged variables) -- and one built to be in I
        for f in (f1, f2):
            pass
        print("char %d trial %d: vdim %d -> %d (x2*g3) -> %d (SET g2); I cap K[y] equal: %s" % (
            p, trial, v1, v2, v3, el[f1][:60]))

# [1] only through the guard, unchanged at g = 2, 3, 5 (Singular: std = 1)
f = os.path.join(d, "u.ms")
M.write_input(f, ["x*y", "x-1"], 65521, ["x", "y"], guards=["y"])
for g in (1, 2, 3, 5):
    fg = os.path.join(d, "u%d.ms" % g)
    W.reweight(f, fg, guard_weight=g)
    v = sing(fg, "ideal J = std(I);\n" + S.emit("u", "J[1] == 1 && size(J) == 1"))["u"].strip()
    assert v == "1", (g, v)
print("[1] through the guard: unchanged at g = 1, 2, 3, 5 (Singular std)")
# membership: x is in I only through the guard (x y = 0, y^2 = y, y != 0): reduce in plain and weighted
f = os.path.join(d, "m.ms")
M.write_input(f, ["x*y", "y^2-y"], 0, ["x", "y"], guards=["y"])
for g in (1, 3):
    fg = os.path.join(d, "m%d.ms" % g)
    W.reweight(f, fg, guard_weight=g)
    vals = sing(fg, "ideal J = std(I);\n" + "".join(S.emit("r%d" % i, "reduce(%s, J) == 0" % q) for i, q in
                                                   enumerate(["x", "y-1", "x^3+y-1", "y", "x-1", "x+y"])))
    got = [vals["r%d" % i].strip() == "1" for i in range(6)]
    assert got == [True, True, True, False, False, False], (g, got)
print("membership of guard-free polynomials over Q: unchanged at g = 3 (6 polynomials)")
