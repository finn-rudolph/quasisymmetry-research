"""M299. The branch y = 0 of Proposition G at relative order 5 (exact, sympy; continues genpole_y0b.py).

Pole data: K = l^-2 (-4 + kap1 l + kap2 l^2 + kap3 l^3 + ...), x = x0 + (x0^2+n^2) l + (x0^3+n^2 x0) l^2 + x3 l^3 + x4 l^4 ...
E2 = [l^-2]Q2 (linear in pp), E3 = [l^-1]Q2 (linear in kap3, x4), C5 = [l^-3]C32, M5 = [l^-4]Q3 (linear in kap3, x4).
Step 1: pp from E2 (needs n^2 + x0^2 != 0), kap3 from E3 (coefficient 128 n^2 / den).
Step 2: C5 after step 1 is linear in x4; print its x4-coefficient (expected: a non-zero multiple of n^2) and solve.
Step 3: M5 after steps 1, 2: the first condition of the tower that is not a consequence of Q2; print its size,
        variables and factors.
usage: genpole_y0c.py
"""
import sys, time
sys.argv = [sys.argv[0], "7"]
sys.path.insert(0, "swarm/M299")
import genpole_y0 as G0
import sympy as sp

t0 = time.time()
out = G0.main()
sy = {s: sp.Symbol(s) for s in G0.CN}
sy["ni"] = 1 / sy["n"]


def tosym(f):
    e = 0
    for mon, cf in f.to_dict().items():
        t = sp.Rational(int(cf.p), int(cf.q))
        for nm_, ex in zip(G0.CN, mon):
            if int(ex):
                t *= sy[nm_] ** int(ex)
        e += t
    return sp.together(e)


n, x0, k1, k2, k3, x3, x4, pp = (sy[s] for s in ("n", "x0", "kap1", "kap2", "kap3", "x3", "x4", "pp"))
num = lambda e: sp.expand(sp.numer(sp.together(e)))
E2 = num(tosym(out["Q2"].coeff(-2)))
E3 = num(tosym(out["Q2"].coeff(-1)))
C5 = num(tosym(out["C32"].coeff(-3)))
M5 = num(tosym(out["Q3"].coeff(-4)))
print(f"sizes: E2 {len(sp.Add.make_args(E2))}, E3 {len(sp.Add.make_args(E3))}, C5 {len(sp.Add.make_args(C5))},"
      f" M5 {len(sp.Add.make_args(M5))} terms  ({time.time()-t0:.1f} s)", flush=True)
assert sp.degree(E2, pp) == 1 and sp.degree(E3, k3) == 1
cpp = sp.factor(sp.diff(E2, pp))
print("coefficient of pp in num(E2):", cpp)
pp_s = sp.solve(E2, pp)[0]
k3_s = sp.solve(E3.subs(pp, pp_s), k3)[0]
print("coefficient of kap3 in num(E3):", sp.factor(sp.diff(E3, k3)))
C5r = num(C5.subs(pp, pp_s).subs(k3, k3_s))
M5r = num(M5.subs(pp, pp_s).subs(k3, k3_s))
print(f"after pp, kap3: C5 {len(sp.Add.make_args(C5r))} terms, degree in x4 {sp.degree(C5r, x4)};"
      f" M5 {len(sp.Add.make_args(M5r))} terms, degree in x4 {sp.degree(M5r, x4)}  ({time.time()-t0:.1f} s)", flush=True)
a5 = sp.factor(sp.diff(C5r, x4))
print("x4-coefficient of C5 (numerator, factored):", a5)
x4_s = sp.solve(C5r, x4)[0]
R5 = num(M5r.subs(x4, x4_s))
print(f"R5 := M5 after pp, kap3, x4: {len(sp.Add.make_args(R5))} terms; variables {sorted(map(str, R5.free_symbols))}"
      f"  ({time.time()-t0:.1f} s)", flush=True)
if R5 == 0:
    print("R5 = 0: relative order 5 brings no condition beyond Q2")
else:
    fl = sp.factor_list(R5)
    print("factors of R5 (degree in each variable):")
    for f, e in fl[1]:
        dg = {str(v): sp.degree(f, v) for v in sorted(f.free_symbols, key=str)}
        txt = str(f) if len(sp.Add.make_args(f)) <= 12 else f"({len(sp.Add.make_args(f))} terms)"
        print(f"   ^{e}: {txt}   degrees {dg}")
    # vacuum slice: pp = I2 = 0 is not imposed here (pp was eliminated); report the constants that remain
print(f"({time.time()-t0:.1f} s)")
