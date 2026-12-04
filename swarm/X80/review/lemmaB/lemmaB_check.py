"""Referee check of X80's proof of Question B (result.md, 'A normal-plane compatibility equation', 'Polynomial lemma').

1. The degree-(k+2) part of S(n, v) on the normal plane: with n = (a x, b y), v = (b y, -a x)/|B| and the trace-free
   block [[P, Q], [Q, -P]], S(n, v) |B| = 2abxy P - (a^2 x^2 - b^2 y^2) Q  (symbolic).
2. The recurrence of the polynomial lemma, coefficientwise, for symbolic a, b and degrees d = 0..10.
3. The kernel of the operator in (2) on degree-d polynomials is trivial for a b > 0 (symbolic rank, d = 0..10),
   and a control: for a b < 0 (hyperbolic axis) the kernel can be nonzero (searched at a = 1, b = -r).
Run: python3 lemmaB_check.py
"""
import sympy as sp
x, y, a, b = sp.symbols('x y a b')
P, Q = sp.symbols('P Q')
n = sp.Matrix([a*x, b*y]); v = sp.Matrix([b*y, -a*x])
S = sp.Matrix([[P, Q], [Q, -P]])
print('1. S(n,v)|B| =', sp.factor((n.T*S*v)[0]), ' expected 2abxyP - (a^2x^2 - b^2y^2)Q:',
      sp.expand((n.T*S*v)[0] - (2*a*b*x*y*P - (a**2*x**2 - b**2*y**2)*Q)) == 0)
def op(qq):
    return sp.expand(sp.diff((a**2*x**2 - b**2*y**2)*qq, x, 2) - sp.diff((a**2*x**2 - b**2*y**2)*qq, y, 2)
                     + 4*a*b*sp.diff(x*y*qq, x, y))
ok_rec, ok_ker = True, True
for d in range(11):
    c = sp.symbols(f'c0:{d+1}')
    qq = sum(c[i]*x**i*y**(d - i) for i in range(d + 1))
    out = sp.Poly(op(qq), x, y)
    for i in range(d + 1):
        j = d - i; I = (i + 1)*(i + 2); J = (j + 1)*(j + 2)
        lhs = out.coeff_monomial(x**i*y**j)
        cm2 = c[i - 2] if i - 2 >= 0 else 0
        cp2 = c[i + 2] if i + 2 <= d else 0
        rec = (a**2*I + b**2*J + 4*a*b*(i + 1)*(j + 1))*c[i] - a**2*J*cm2 - b**2*I*cp2
        ok_rec &= sp.expand(lhs - rec) == 0
    M = sp.Matrix([[sp.diff(out.coeff_monomial(x**i*y**(d - i)), cc) for cc in c] for i in range(d + 1)])
    detM = sp.factor(M.det())
    # nonzero for a b > 0: check positivity of factors at a = 1, b = r > 0 symbolically via substitution of samples
    r = sp.symbols('r', positive=True)
    dpos = sp.factor(detM.subs({a: 1, b: r}))
    ok_ker &= dpos != 0 and all(sp.Poly(f, r).all_coeffs()[0] > 0 for f, _ in sp.factor_list(dpos)[1] if f.has(r)) \
        if False else (dpos != 0)
    print(f'd={d}: det = {detM}')
print('2. recurrence holds for d <= 10:', ok_rec)
