"""M299. The general curvature pole (two free functions), order by order (sympy, exact).

Uses genpole.py's Laurent coefficients.  Parametrisation: y = residue of Y replaces x2; the leading balance
Lambda = 0 is kap0 = -4 (1 + y^2).  At relative order r the three coefficients
    Q2[l^(r-4)], C32[l^(r-8)], Q3[l^(r-9)]
are examined as a linear system in the Laurent coefficients that are new at that order.
"""
import sys
PREC = int(sys.argv[1]) if len(sys.argv) > 1 else 4
sys.argv = [sys.argv[0], str(PREC)]
sys.path.insert(0, "swarm/M299")
import genpole as GP
import sympy as sp

out, Yser, pser = GP.main()
sy = {s: sp.Symbol(s) for s in GP.CN}
n, x0, y = sy["n"], sy["x0"], sp.Symbol("y")
kap0 = -4 * (1 + y**2)
x2 = x0**3 + n**2 * x0 + n * y / kap0
sub = {sy["kap0"]: kap0, sy["ki0"]: 1 / kap0, sy["ni"]: 1 / n, sy["x2"]: x2}


def tosym(f):
    e = 0
    for mon, cf in f.to_dict().items():
        t = sp.Rational(int(cf.p), int(cf.q))
        for nm_, ex in zip(GP.CN, mon):
            if int(ex):
                t *= sy[nm_] ** int(ex)
        e += t
    return sp.together(e.subs(sub))


def num(e):
    return sp.factor(sp.numer(sp.together(e)))


base = {"Q2": -4, "C32": -8, "Q3": -9}
E = {}
for nm, ser in out.items():
    for j, c in enumerate(ser.cf):
        E[(nm, j)] = tosym(c) if c != 0 else sp.Integer(0)
print("residue of Y in the new parameters:", sp.simplify(tosym(Yser.cf[0])), "(should be y)")
for r in (0, 1):
    print(f"relative order {r}:", {nm: sp.simplify(E[(nm, r)]) for nm in base})
newvars = {2: [sy["kap2"], sy["x3"]], 3: [sy["kap3"], sy["x4"], sy["x5"]]}
sol_all = {}
for r in (2, 3):
    if r >= PREC:
        break
    eqs = [sp.numer(sp.together(E[(nm, r)].subs(sol_all))) for nm in ("Q2", "C32", "Q3")]
    nv = newvars[r]
    present = [v for v in nv if any(e.has(v) for e in eqs)]
    print(f"\nrelative order {r}: new unknowns present: {present}")
    M = sp.Matrix([[sp.diff(e, v) for v in present] for e in eqs])
    lin = all(sp.expand(sp.diff(e, v, w)) == 0 for e in eqs for v in present for w in present)
    print("   linear in them:", lin)
    rhs = sp.Matrix([sp.expand(e.subs({v: 0 for v in present})) for e in eqs])
    aug = M.row_join(rhs)
    rk = M.rank()
    print("   rank of the coefficient matrix (generic):", rk, "| size", M.shape)
    if M.shape[1] == 2:
        det = sp.factor(aug.det())
        print("   3x3 determinant of the augmented system (the constraint), factored:\n     ", det)
        # 2x2 minors of M
        for i, j in ((0, 1), (0, 2), (1, 2)):
            print(f"   minor rows {i},{j}:", sp.factor(M.extract([i, j], [0, 1]).det()))
        # solve from the first two rows where possible
        s2 = sp.solve([eqs[0], eqs[1]], present, dict=True)
        if s2:
            sol_all.update({k: sp.simplify(v) for k, v in s2[0].items()})
            print("   solved from Q2, C32:", {str(k): sp.factor(v) for k, v in sol_all.items() if k in present})
    elif M.shape[1] == 3:
        d3 = sp.factor(M.det())
        print("   determinant of the 3x3 coefficient matrix, factored:\n     ", d3)
        if d3 == 0:
            for i, j in ((0, 1), (0, 2), (1, 2)):
                for cols in ((0, 1), (0, 2), (1, 2)):
                    mm = sp.factor(M.extract([i, j], list(cols)).det())
                    print(f"   minor rows {i},{j} cols {cols}: {mm}")
            # the left kernel gives the constraint
            ker = M.T.nullspace()
            for kv in ker:
                kv = sp.simplify(kv * sp.lcm([sp.denom(sp.together(t)) for t in kv]))
                c = sp.factor(sp.simplify((kv.T * rhs)[0]))
                print("   left-kernel vector:", [sp.factor(t) for t in kv])
                print("   constraint (kernel . rhs), factored:\n     ", c)
