"""M276. Exact checks on the equations left by nullelim.py (copied verbatim from nullelim_P5.txt; j^2 = -1).

Run from the repository root:  swarm/sw run M276 swarm/M276/nullcheck.py
With N = n^2, q = pp and v = al/(j n):
(c) the three P5 equations are the residues  -j n^3 (36-37v)/30,  -n^3 (36-7v)/10,  n^4 (36+38v)/5
    modulo Q3[2];
(d) 3 j C43[4] + C42[4] = 3 j n^2 al  and  Q4[4] + 2 n C42[4] = -9 j n^3 al, identically;
(a) the limit A = 1 of X165's first-pair family (n^2 = 56/(243 A), pp = 28(85 A^2 - 112)/(6561 A^2),
    v = (117181 A^2 - 136864)/(243 (219 A^2 + 28))) solves the two P4 equations E1, E2 below;
(b) for each value of v singled out by one P5 row, E1 and E2 have a common solution with N != 0 over C:
    the resultant in q has a factor other than N, and the leading coefficients in q are nonzero constants;
(e) the values of A^2 on X165's family at which v(A) takes these three values.
(An earlier version of this script used a gcd over algebraic numbers in (b); it did not finish in 900 s.)
Nothing is written to disk.
"""
import sympy as sp

N, q, v, j, n, al, pp, A2 = sp.symbols("N q v j n al pp A2")
F = sp.Rational


def redj(e):
    """reduce a polynomial in j modulo j^2 + 1"""
    e = sp.expand(e)
    out = 0
    for (d,), c in sp.Poly(e, j).terms():
        out += c*[1, j, -1, -j][d % 4]
    return sp.expand(out)


C32_0 = (F(37, 16)*j*n**2*al + F(1, 4)*j*al*pp**2/n**2 + F(1, 4)*j*al*pp + F(5, 8)*j*al - F(7, 8)*n - pp/n)
Q3_2 = -F(1087, 16)*n**4 - F(61, 4)*n**2*pp + 14*n**2 - F(7, 4)*pp**2
C43_4 = (F(1087, 60)*j*n**5 + F(61, 15)*j*n**3*pp - F(74, 15)*j*n**3 + F(7, 15)*j*n*pp**2 + F(37, 30)*n**2*al)
C42_4 = (-F(7, 10)*j*n**2*al + F(1087, 20)*n**5 + F(61, 5)*n**3*pp - F(74, 5)*n**3 + F(7, 5)*n*pp**2)
Q4_4 = (-F(38, 5)*j*n**3*al - F(1087, 10)*n**6 - F(122, 5)*n**4*pp + F(148, 5)*n**4 - F(14, 5)*n**2*pp**2)

ok = True


def check(label, expr):
    global ok
    good = sp.expand(expr) == 0
    ok = ok and good
    print(label + ":", "PASS" if good else "FAIL", flush=True)


sub = {al: j*n*v}
check("(c) C43[4] = -j n^3 (36-37v)/30 - (4/15) j n Q3[2]",
      redj(C43_4.subs(sub)) - redj(-j*n**3*(36 - 37*v)/30 - F(4, 15)*j*n*Q3_2))
check("(c) C42[4] = -n^3 (36-7v)/10 - (4/5) n Q3[2]",
      redj(C42_4.subs(sub)) - redj(-n**3*(36 - 7*v)/10 - F(4, 5)*n*Q3_2))
check("(c) Q4[4] = n^4 (36+38v)/5 + (8/5) n^2 Q3[2]",
      redj(Q4_4.subs(sub)) - redj(n**4*(36 + 38*v)/5 + F(8, 5)*n**2*Q3_2))
check("(d) 3 j C43[4] + C42[4] = 3 j n^2 al", redj(3*j*C43_4 + C42_4 - 3*j*n**2*al))
check("(d) Q4[4] + 2 n C42[4] = -9 j n^3 al", redj(Q4_4 + 2*n*C42_4 + 9*j*n**3*al))

E1 = v*(F(37, 16)*N**2 + q**2/4 + q*N/4 + F(5, 8)*N) + F(7, 8)*N + q
E2 = F(1087, 16)*N**2 + F(61, 4)*N*q + F(7, 4)*q**2 - 14*N
check("n * C32[0] = -E1(N = n^2, q = pp) at al = j n v",
      redj(sp.expand(C32_0.subs(sub)*n*n**2)) + sp.expand(E1.subs({N: n**2, q: pp})*n**2))
check("Q3[2] = -E2(N = n^2, q = pp)", Q3_2 + E2.subs({N: n**2, q: pp}))

N0, q0, v0 = F(56, 243), F(28*(85 - 112), 6561), F(117181 - 136864, 243*(219 + 28))
print("(a) X165 at A = 1: N =", N0, " pp =", q0, " v =", v0, flush=True)
check("(a) E1 = 0 there", E1.subs({N: N0, q: q0, v: v0}))
check("(a) E2 = 0 there", E2.subs({N: N0, q: q0}))

vA = (117181*A2 - 136864)/(243*(219*A2 + 28))
for row, vv in (("C43", F(36, 37)), ("C42", F(36, 7)), ("Q4", -F(18, 19))):
    res = sp.factor(sp.resultant(E1.subs(v, vv), E2, q))
    facs = [f for f, m in sp.factor_list(res)[1] if f != N]
    good = len(facs) > 0 and all(sp.Poly(f, N).degree() >= 1 for f in facs)
    ok = ok and good
    print("(b) %s alone, v = %s: resultant in N = %s | factor other than N: %s"
          % (row, vv, res, "PASS" if good else "FAIL"), flush=True)
    print("(e) %s: v(A) = %s on X165's family at A^2 = %s" % (row, vv, sp.solve(sp.Eq(vA, vv), A2)), flush=True)
print("PASS" if ok else "FAIL")
