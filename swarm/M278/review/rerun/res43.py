"""M278. lambda = 4/3 with shear: eliminate y = W^2 and v from the three generators printed by conic_solve43.py
(GEN lines of conic_solve43.txt, exact). Res_y(F,G), Res_y(F,J) in (A, v); then their common zeros."""
import sympy as s
A, v, y = s.symbols('A v y')
gens = []
for line in open('swarm/M278/review/rerun/conic_solve43.txt'):
    if line.startswith('GEN '):
        gens.append(s.sympify(line.split(') ', 1)[1], locals=dict(A=A, v=v, y=y)))
F, G, J = gens
print('degrees in y:', [s.degree(g, y) for g in gens])
R1 = s.Poly(s.resultant(F, G, y), A, v, domain=s.QQ)
R2 = s.Poly(s.resultant(F, J, y), A, v, domain=s.QQ)
f1 = s.factor_list(R1.as_expr())[1]
f2 = s.factor_list(R2.as_expr())[1]
print('Res_y(F,G) factors:', [(str(g)[:60], e, s.degree(g, A), s.degree(g, v)) for g, e in f1])
print('Res_y(F,J) factors:', [(str(g)[:60], e, s.degree(g, A), s.degree(g, v)) for g, e in f2])
big1 = max(f1, key=lambda t: s.degree(t[0], v))[0]
big2 = max(f2, key=lambda t: s.degree(t[0], v))[0]
R = s.Poly(s.resultant(big1, big2, v), A, domain=s.QQ)
fac = s.factor_list(R.as_expr())[1]
print('Res_v of the two main factors: degree', R.degree())
for g, e in fac:
    p = s.Poly(g, A)
    roots = [r for r in p.nroots(n=30, maxsteps=200) if abs(s.im(r)) < 1e-20 and s.re(r) > 1] if p.degree() < 200 else '?'
    print('   factor degree', p.degree(), 'multiplicity', e, 'real roots A > 1:', [s.N(s.re(r), 12) for r in roots] if roots != '?' else roots, '::', str(g)[:120])
    # check each candidate: common real v with y > 0
    for r in (roots if roots != '?' else []):
        Av = s.re(r)
        p1 = s.Poly(big1.subs(A, Av), v); p2 = s.Poly(big2.subs(A, Av), v)
        for vr in p1.nroots(n=30, maxsteps=400):
            if abs(s.im(vr)) > 1e-18:
                continue
            if abs(p2.eval(s.re(vr))) > 1e-8*max(1, max(abs(c) for c in p2.all_coeffs())):
                continue
            py = s.Poly(F.subs({A: Av, v: s.re(vr)}), y)
            for yr in py.nroots(n=30):
                if abs(s.im(yr)) < 1e-18:
                    yy = s.re(yr)
                    print('      candidate A, v, y:', s.N(Av, 12), s.N(s.re(vr), 12), s.N(yy, 12),
                          ' G, J residuals:', s.N(G.subs({A: Av, v: s.re(vr), y: yy}), 5), s.N(J.subs({A: Av, v: s.re(vr), y: yy}), 5))
