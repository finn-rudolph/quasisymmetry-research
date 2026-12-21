"""M278 referee: the lambda = 4/3 index-three system from my X162 derivation (conic_x162.py 4/3 3): polish the lane's
two points in my three equations; then count real common zeros with A > 1, y > 0 by resultants of MY polynomials."""
import pickle, sympy as sp, mpmath as mp
mp.mp.dps = 40
A, v, W, y = sp.symbols('A v W y')
d = pickle.load(open("swarm/M278/review/conic_x162_4_3_3.pkl", "rb"))
loc = {'A': A, 'v': v, 'W': W}
left = {k: sp.factor(sp.numer(sp.together(sp.sympify(e, locals=loc)))) for k, e in d['left'].items()}
polys = []
for k, e in left.items():
    f = max(sp.factor_list(e)[1], key=lambda t: len(str(t[0])))[0]
    f = sp.expand(f.subs(W, sp.sqrt(y)))
    assert not f.has(sp.sqrt(y)), k
    polys.append(f); print(k, "main factor: degrees (A, v, y)", [sp.degree(f, t) for t in (A, v, y)])
fn = [sp.lambdify((A, v, y), f, 'mpmath') for f in polys]
b3 = sp.sympify(d['sol']['b3C'], locals=loc)
for p0 in [(1.00008024386, 0.372188491660, 6.82590857371), (2.09728605032, 0.792792474799, 0.0828398728826)]:
    sol = mp.findroot(lambda a, b, c: [f(a, b, c) for f in fn], [mp.mpf(t) for t in p0])
    Wv = mp.sqrt(sol[2])
    print("polished:", [mp.nstr(t, 15) for t in sol], " residuals", [mp.nstr(f(*sol), 3) for f in fn],
          " b3C =", mp.nstr(sp.lambdify((A, v, W), b3, 'mpmath')(sol[0], sol[1], Wv), 10), " 4W^3/243 =", mp.nstr(4*Wv**3/243, 10),
          " j2 =", mp.nstr(sp.lambdify((A, v, W), sp.sympify(d['sol']['j2'], locals=loc), 'mpmath')(sol[0], sol[1], Wv), 10))
# resultant count
F, G, J = polys
r1 = sp.Poly(sp.resultant(F, G, y), A, v); r2 = sp.Poly(sp.resultant(F, J, y), A, v)
print("deg Res_y(F,G), Res_y(F,J):", r1.degree(A), r1.degree(v), r2.degree(A), r2.degree(v), flush=True)
g = sp.gcd(r1.as_expr(), r2.as_expr())
print("gcd of the two y-resultants:", sp.factor(g))
fl1 = [f for f, m in sp.factor_list(r1.as_expr())[1] if sp.degree(f, v) > 0 and sp.degree(f, A) > 0]
fl2 = [f for f, m in sp.factor_list(r2.as_expr())[1] if sp.degree(f, v) > 0 and sp.degree(f, A) > 0]
print("nontrivial factors:", [(sp.degree(f, A), sp.degree(f, v)) for f in fl1], [(sp.degree(f, A), sp.degree(f, v)) for f in fl2], flush=True)
cands = set()
for f1 in fl1:
    for f2 in fl2:
        R = sp.Poly(sp.resultant(f1, f2, v), A)
        for fa, m in sp.factor_list(R.as_expr())[1]:
            P = sp.Poly(fa, A)
            if P.degree() == 0: continue
            roots = [r for r in sp.Poly(fa, A).nroots(n=30, maxsteps=200) if abs(sp.im(r)) < 1e-20 and sp.re(r) > 1]
            print("  A-factor degree", P.degree(), "real roots > 1:", [sp.N(r, 12) for r in roots], flush=True)
            for ra in roots:
                ra = sp.re(ra)
                for rv in sp.Poly(f1.subs(A, ra), v).nroots(n=25, maxsteps=1000):
                    if abs(sp.im(rv)) > 1e-15: continue
                    rv = sp.re(rv)
                    for ry in sp.Poly(F.subs({A: ra, v: rv}), y).nroots(n=25, maxsteps=1000):
                        if abs(sp.im(ry)) > 1e-15 or sp.re(ry) <= 0: continue
                        ry = sp.re(ry)
                        res = [abs(sp.N(p.subs({A: ra, v: rv, y: ry}), 20)) for p in polys]
                        scale = [max(abs(sp.N(t.subs({A: ra, v: rv, y: ry}))) for t in sp.Add.make_args(p)) for p in polys]
                        rel = max(float(r/s) for r, s in zip(res, scale))
                        if rel < 1e-12:
                            cands.add((round(float(ra), 9), round(float(rv), 9), round(float(ry), 9)))
print("real common zeros with A > 1, y > 0:", sorted(cands))
