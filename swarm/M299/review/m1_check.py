"""M299 referee. Zeros of K of order m = 1 with x ~ xi/l (proof.md §6.2): sum of the tied lowest groups of Q2, C32, Q3
at m = 1 (review/mixed_m.py's grouping on X87's rows); compare with (kap0^2 xi^2 + n^2)(kap0^2 (xi+1)^2 + n^2)
and with c2950829's (A^2+1)((A+2B)^2+1), A = kap0 xi/n, B = kap0/(2n)."""
import sys, io, contextlib
sys.argv = ["mixed_m.py"]
sys.path.insert(0, "swarm/M299/review")
with contextlib.redirect_stdout(io.StringIO()):
    import mixed_m as M
import sympy as sp
m, xi, kap0, n = M.m, M.xi, M.kap0, M.n
F = (kap0**2 * xi**2 + n**2) * (kap0**2 * (xi + 1)**2 + n**2)
low = {}
for nm in ("Q2", "C32", "Q3"):
    G = M.groups(nm)
    ex = {k: k[0] + k[1] for k in G}
    e = min(ex.values())
    tot = sp.factor(sp.together(sum(G[k].subs(m, 1) for k in G if ex[k] == e)))
    low[nm] = tot
    num = sp.numer(sp.together(tot))
    q, r = sp.div(sp.Poly(num, xi, kap0, n), sp.Poly(F, xi, kap0, n))
    print(f"{nm}: lowest exponent at m=1: l^{e}; groups tied: {[k for k in G if ex[k] == e]}")
    print(f"   divisible by (kap0^2 xi^2 + n^2)(kap0^2 (xi+1)^2 + n^2): {r.is_zero}; cofactor: {sp.factor(q.as_expr())}")
# common roots of the cofactors (in xi, generic kap0, n)?
co = {}
for nm, tot in low.items():
    num = sp.numer(sp.together(tot))
    q, r = sp.div(sp.Poly(num, xi, kap0, n), sp.Poly(F, xi, kap0, n))
    co[nm] = sp.factor(q.as_expr())
print("Res_xi(Q2 cof, C32 cof):", sp.factor(sp.resultant(*[sp.Poly(sp.numer(co[k]), xi).as_expr() for k in ("Q2", "C32")], xi)))
# on 80 kap0^2 + 841 n^2 = 0: the common root of the Q2 and C32 cofactors, and the Q3 cofactor there
s = {kap0**2: sp.Rational(-841, 80) * n**2}
cq = [sp.expand(sp.numer(co[k]).subs(kap0, sp.sqrt(sp.Rational(-841, 80)) * n)) for k in ("Q2", "C32", "Q3")]
g = sp.gcd(sp.Poly(cq[0], xi), sp.Poly(cq[1], xi))
print("gcd of Q2, C32 cofactors there:", g.as_expr())
for r in sp.solve(g.as_expr(), xi):
    print("  root xi =", r, "; Q3 cofactor there:", sp.simplify(cq[2].subs(xi, r)))
