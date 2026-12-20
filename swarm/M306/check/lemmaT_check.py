"""Numerical check (mpmath, 30 digits) of the exact statements of the named lemmas
lemmaT_shear and lemmaT_closure in lean-pressure/QS/Proofs/IsodynamicJoinShearClaimD.lean,
and of the D1/D3 signs. Lane M306. Prints OK/FAIL lines; exit status 0 iff all OK."""
import sys
from mpmath import mp, mpf, sqrt, cos, pi, quad, findroot, diff, matrix, lu_solve

mp.dps = 30

def L(e, v): return 1 / sqrt(e**2 + v + v**2 / 4)
def shapeK(e, v): return L(e, v) * (1 - v / 2)
def shapeP(m, e, v): return 2 * L(e, v) / m
def shapeA2(m, e, v): return m * L(e, v)**2 * v * (1 - e**2)
def Chat(e, v): return quad(lambda t: (v + 2*e*cos(t)) / sqrt(1 + v + e*cos(t)), [0, pi])
def Theta(e, v):
    return sqrt(v * (1 - e**2)) * quad(lambda t: 1 / ((1 + e*cos(t)) * sqrt(1 + e*cos(t) + v)), [0, pi])
def cubic(F0, A, K, P, r): return r*F0 - A**2 - r*(K - P*r/2)**2
def meridianX(a, b, t): return (a + b)/2 + (b - a)/2 * cos(t)
def shearIntegral(F0, Phi1, K, P, A, A1, x0, a, b):
    N = lambda x: (A1*F0 - Phi1*A/2)*(x*F0 - A**2) + A*(A**2*P - 2*F0*K)
    return quad(lambda t: N(meridianX(a, b, t)) / ((meridianX(a, b, t)*F0 - A**2)**2
                * sqrt(meridianX(a, b, t) - x0)), [0, pi])

ok = True
def report(name, val, tol=mpf('1e-15')):
    global ok
    good = abs(val) < tol
    ok = ok and good
    print(("OK  " if good else "FAIL"), name, mp.nstr(val, 8))

for e0 in [mpf('0.2'), mpf('0.5'), mpf('0.8')]:
    v0 = findroot(lambda v: Chat(e0, v), e0)          # closure locus
    m0 = mpf('1.3')
    K, P, A2 = shapeK(e0, v0), shapeP(m0, e0, v0), shapeA2(m0, e0, v0)
    A = sqrt(A2)
    x0, a, b = -m0*v0, m0*(1 - e0), m0*(1 + e0)
    print(f"e={mp.nstr(e0,3)} v={mp.nstr(v0,12)} K={mp.nstr(K,8)} P={mp.nstr(P,8)} A={mp.nstr(A,8)}")
    report("  roots of the cubic", max(abs(cubic(1, A, K, P, r)) for r in (x0, a, b)))
    report("  vertex a < 2K/P < b, gap A^2 < a", 0 if (a < 2*K/P < b and A2 < a) else 1)
    # first jets on the unit rows (B'): P1 from q2, K1 from q0, A1 from q1
    P1 = mpf(3)/2 * P**2
    A1 = (4*K*P - (2*K**2 - 2)/A**2 - mpf(3)/2*P**2*A**2) / (2*K/A - A*P)
    K1 = (2*K**2 - 2 + 2*A*A1*K) / (2*A**2)
    q2 = mpf(3)/2*P**2 - P1
    q1 = -4*K*P + 2*K1 + P1*A**2 - A*A1*P
    q0 = 2*K**2 - 2*A**2*K1 - 2 + 2*A*A1*K
    report("  rows (B')", max(abs(q2), abs(q1), abs(q0)))
    # derivative of the shape path: J (m1, e1, v1) = (K1, P1, 2 A A1)
    V = [lambda m, e, v: shapeK(e, v), shapeP, shapeA2]
    J = matrix(3, 3)
    for i in range(3):
        for j in range(3):
            def comp(h, i=i, j=j):
                p = [m0, e0, v0]; p[j] = p[j] + h
                return V[i](*p)
            J[i, j] = diff(comp, 0)
    m1, e1, v1 = lu_solve(J, matrix([K1, P1, 2*A*A1]))
    Te = diff(lambda x: Theta(x, v0), e0); Tv = diff(lambda x: Theta(e0, x), v0)
    Ce = diff(lambda x: Chat(x, v0), e0); Cv = diff(lambda x: Chat(e0, x), v0)
    S = shearIntegral(1, 0, K, P, A, A1, x0, a, b)
    report("  lemmaT_shear: shear - P/2 (Te e1 + Tv v1)", S - P/2*(Te*e1 + Tv*v1), mpf('1e-12'))
    report("  lemmaT_closure: Ce e1 + Cv v1", Ce*e1 + Cv*v1, mpf('1e-12'))
    report("  D1: Cv > 0", 0 if Cv > 0 else 1)
    report("  D3.1: e Ce + v Cv < 0", 0 if e0*Ce + v0*Cv < 0 else 1)
    report("  D3: Te Cv - Tv Ce > 0", 0 if Te*Cv - Tv*Ce > 0 else 1)
    report("  D5: e1 != 0", 0 if abs(e1) > mpf('1e-6') else 1)
    print("   shear =", mp.nstr(S, 12), " e1 =", mp.nstr(e1, 10))

# lemmaT_shear has no closure hypothesis: check it off the locus too
for e0, v0 in [(mpf('0.5'), mpf('0.25')), (mpf('0.5'), mpf('0.05')), (mpf('0.8'), mpf('0.5')),
               (mpf('0.3'), mpf('0.6'))]:
    m0 = mpf('0.9')
    K, P, A2 = shapeK(e0, v0), shapeP(m0, e0, v0), shapeA2(m0, e0, v0)
    A = sqrt(A2)
    x0, a, b = -m0*v0, m0*(1 - e0), m0*(1 + e0)
    print(f"off locus e={mp.nstr(e0,3)} v={mp.nstr(v0,3)} Chat={mp.nstr(Chat(e0, v0), 8)}")
    if not (a < 2*K/P < b and A2 < a):
        print("SKIP  hypotheses of UnitJoin fail here (not a test of the lemma)")
        continue
    P1 = mpf(3)/2 * P**2
    A1 = (4*K*P - (2*K**2 - 2)/A**2 - mpf(3)/2*P**2*A**2) / (2*K/A - A*P)
    K1 = (2*K**2 - 2 + 2*A*A1*K) / (2*A**2)
    V = [lambda m, e, v: shapeK(e, v), shapeP, shapeA2]
    J = matrix(3, 3)
    for i in range(3):
        for j in range(3):
            def comp(h, i=i, j=j):
                p = [m0, e0, v0]; p[j] = p[j] + h
                return V[i](*p)
            J[i, j] = diff(comp, 0)
    m1, e1, v1 = lu_solve(J, matrix([K1, P1, 2*A*A1]))
    Te = diff(lambda x: Theta(x, v0), e0); Tv = diff(lambda x: Theta(e0, x), v0)
    S = shearIntegral(1, 0, K, P, A, A1, x0, a, b)
    report("  lemmaT_shear off locus", S - P/2*(Te*e1 + Tv*v1), mpf('1e-12'))

print("ALL OK" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
