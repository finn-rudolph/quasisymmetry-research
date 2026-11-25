# Last updated 2026-11-24 20:22 by the referee of M90 (Claude Opus 5.5)
"""Referee's own check of Answer.parametrization() / coordinates(): substitute the points into the equations with
my own evaluation (roots of w in F_p by brute force over a small prime's extension-free roots; over Q numerically with
mpmath), independent of galois_orbits."""
import os
import sys
import tempfile

import mpmath
import sympy

from qslib import msolve as M

mpmath.mp.dps = 50
fails = []
P = 65521


def check(cond, what):
    print(("ok   " if cond else "FAIL ") + what)
    if not cond:
        fails.append(what)


def ev_mod(c, t, p):
    return sum(ci * pow(t, i, p) for i, ci in enumerate(c)) % p


def roots_mod(w, p):
    import flint
    f = flint.nmod_poly([a % p for a in w], p)
    _, facs = f.factor()
    return [(-int(g.coeffs()[0])) % p for g, e in facs if g.degree() == 1]


def solve(polys, names, p, tag):
    d = tempfile.mkdtemp()
    info = M.write_input(os.path.join(d, tag + ".ms"), [sympy.sympify(f) for f in polys], p, names)
    run = M.run_msolve(info.path, timeout=60, mode="solve", param=1)
    assert run.answer.ok, run.answer.reason
    return run.answer.parametrization(), info


systems = {
    "added A (x^2-2, y^2-3, z-x*y)": (["x^2-2", "y^2-3", "z-x*y"], ["x", "y", "z"]),
    "reordered? (x^3-x, y-x^2)": (["x^3-x", "y-x^2"], ["x", "y"]),
    "generic 3 vars": (["x^2+y*z-1", "y^2-x+z", "z^2-x*y-2"], ["x", "y", "z"]),
    "input var named A": (["x^2-2", "A^2-3"], ["x", "A"]),
    "first var only separates (x^2-1, y^2-1, y-1)": (["x^2-1", "y-1", "z^2-4"], ["x", "y", "z"]),
}
for label, (polys, names) in systems.items():
    syms = sympy.symbols(names)
    exprs = [sympy.sympify(f, locals=dict(zip(names, syms))) for f in polys]
    # characteristic p: every rational root of w gives a point; substitute it
    par, info = solve(polys, names, P, "p")
    co = par.coordinates()
    rts = roots_mod(par.eliminant, P)
    good = True
    for t in rts:
        pt = {}
        for v, (num, den) in co.items():
            pt[v] = ev_mod(num, t, P) * pow(ev_mod(den, t, P), -1, P) % P
        missing = [n for n in names if n not in pt]
        if missing:
            good = False
            print("   missing coordinates", missing)
            break
        for e in exprs:
            val = sympy.Poly(e, *syms).eval(tuple(pt[n] for n in names))
            if int(val) % P:
                good = False
    check(good and rts, "char p, %s: vars %s lf %s, %d rational roots of w, all satisfy the system"
          % (label, par.variables, par.linear_form, len(rts)))
    # characteristic 0: numerical roots of w, 50 digits
    par0, _ = solve(polys, names, 0, "q")
    co0 = par0.coordinates()
    w = [mpmath.mpf(a) for a in par0.eliminant]
    roots = mpmath.polyroots(w[::-1], maxsteps=200, extraprec=200)
    worst = mpmath.mpf(0)
    for t in roots:
        pt = {}
        for v, (num, den) in co0.items():
            pt[v] = mpmath.polyval([mpmath.mpf(a) for a in num[::-1]], t) / mpmath.polyval(
                [mpmath.mpf(a) for a in den[::-1]], t)
        for e in exprs:
            f = sympy.lambdify(syms, e, "mpmath")
            worst = max(worst, abs(f(*[pt[n] for n in names])))
    check(worst < mpmath.mpf(10)**-30 and set(co0) == set(names),
          "char 0, %s: vars %s, %d roots, worst residual %s" % (label, par0.variables, len(roots),
                                                              mpmath.nstr(worst, 3)))

print("FAILURES:", fails)
raise SystemExit(3 if fails else 0)
