"""prior M43, test G: second-order (alpha = 1) obstruction at O*(p) in the chart nr2 = 1, exact at rational p.
phi = L0 + sigma L1 + sigma^2 L2 + ...  (L_k = B-layer k of f_j at nr2 = 1, variables y = (s1, s2, nr3, ni2)).
J0 = dL0(y*), rank 2; C = left kernel (3), K = right kernel (2); J0 n1 = -L1(y*).
lambda_i(k) = c_i.(J1 k + H0(n1, k)),  mu_i = c_i.(L2 + J1 n1 + H0(n1, n1)/2);  M = [lambda(k1), lambda(k2), mu].
Branches u = sigma (n1 + tau) + ... exist at this order iff det M = 0.  Also checks c.H0(k, k') = 0 on K."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm42'))
from m42lib import *
import sympy as sp
t0 = time.time()
ys = sp.symbols('s1 s2 nr3 ni2')
B = (2, 4, 1, 3, 2)
sym = load_sym()
def layers_at(pt, kmax=2):
    spec = specialise(sym, pt)
    out = []
    for q in spec:
        m = max(dot(B, e) for e in q)
        Ls = []
        for k in range(kmax + 1):
            # e = (s1, s2, nr2, nr3, ni2); nr2 = 1
            Ls.append(sum(sp.Rational(c.numerator, c.denominator) * ys[0]**e[0] * ys[1]**e[1] * ys[2]**e[3] * ys[3]**e[4]
                          for e, c in q.items() if dot(B, e) == m - k))
        out.append(Ls)
    return out
def run(pt):
    g = sp.Rational(pt[1].numerator, pt[1].denominator)
    ystar = dict(zip(ys, (-32 / g, 0, 0, 32 / g)))
    Ls = layers_at(pt)
    L0 = sp.Matrix([l[0] for l in Ls]); L1 = sp.Matrix([l[1] for l in Ls]); L2 = sp.Matrix([l[2] for l in Ls])
    J0 = L0.jacobian(ys).subs(ystar); J1 = L1.jacobian(ys).subs(ystar)
    H0 = [sp.hessian(L0[j], ys).subs(ystar) for j in range(5)]
    assert all(v == 0 for v in L0.subs(ystar))
    C = J0.T.nullspace(); K = J0.nullspace()
    l1 = L1.subs(ystar); l2 = L2.subs(ystar)
    sol = J0.gauss_jordan_solve(-l1)[0]
    n1 = sol.subs({s: 0 for s in sol.free_symbols})
    H = lambda a, b: sp.Matrix([(a.T * H0[j] * b)[0] for j in range(5)])
    quad = [[(c.T * H(ka, kb))[0] for ka in K for kb in K] for c in C]
    lam = sp.Matrix([[(c.T * (J1 * k + H(n1, k)))[0] for k in K] for c in C])
    mu = sp.Matrix([(c.T * (l2 + J1 * n1 + H(n1, n1) / 2))[0] for c in C])
    M = lam.row_join(mu)
    return J0.rank(), len(C), len(K), quad, lam.rank(), M.det()
pts = {'p0': (Fraction(1), Fraction(-2), Fraction(3, 2)),
       'h=s (1,-2,1)': (Fraction(1), Fraction(-2), Fraction(1)),
       'h=s (2,5,2)': (Fraction(2), Fraction(5), Fraction(2)),
       'h=s (-3,7/2,-3)': (Fraction(-3), Fraction(7, 2), Fraction(-3)),
       'random (3,5,7)': (Fraction(3), Fraction(5), Fraction(7)),
       'random (2/3,-7/5,11/4)': (Fraction(2, 3), Fraction(-7, 5), Fraction(11, 4)),
       '4h+5g=0 (5,-4,2)': (Fraction(5), Fraction(-4), Fraction(2)),
       'g=2h (1,2,3)': (Fraction(1), Fraction(2), Fraction(3)),
       '2h+s=0 (1,3,-2)': (Fraction(1), Fraction(3), Fraction(-2))}
for name, pt in pts.items():
    r, nc, nk, quad, rl, d = run(pt)
    print('%-24s rank J0 %d, coker %d, ker %d, c.H0 on K zero: %s, rank lambda %d, det M = %s   (%.1fs)' % (
        name, r, nc, nk, all(v == 0 for row in quad for v in row), rl, sp.factor(d), time.time() - t0), flush=True)
