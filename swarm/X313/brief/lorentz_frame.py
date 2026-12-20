"""First test for the X313 brief: the first disk metric of X312 frame.md in R^{2,1}.

Take a spacelike axis with spacelike principal normal N and timelike binormal L
(<N,N>=1, <L,L>=-1), Frenet equations T'=kN, N'=-kT+tau L, L'=tau N. In the
oriented normal basis (N,L) the normal metric is eta=diag(1,eps) and the normal
connection is tau*Jeps with Jeps=[[0,-eps],[1,0]] (eps=+1: Euclidean, eps=-1:
R^{2,1}). The first columns E, the disk transport L=J diag(h,b) and the tilt
equation are as in X312 frame.py; the tilt equation is left free (its form in
R^{2,1} is one of the outputs).

Outputs: the half curl and strain in either signature, the analogue of the
invariant G=p^2+Y^2, and the trace bound behind A>1.

Usage (repository root): swarm/sw run X313 swarm/X313/brief/lorentz_frame.py
"""
import sys
import traceback

import sympy as s


def main():
    k, sg, h, b, tau, P, ds, eps = s.symbols('k s h b tau P ds eps')
    K = k**2

    def D(f):
        # Dk = k P, D(sigma) = ds kept free.
        return s.expand(k*P*s.diff(f, k) + ds*s.diff(f, sg))

    eta = s.diag(1, eps)
    Jeps = s.Matrix([[0, -eps], [1, 0]])      # normal connection matrix / tau
    assert (Jeps.T*eta + eta*Jeps).applyfunc(s.simplify) == s.zeros(2)
    J = s.Matrix([[0, -1], [1, 0]])           # rotation of the disk coordinates
    L = J*s.diag(h, b)
    E = s.Matrix([[1/k, 0], [k*sg, k]])
    assert s.simplify(E.det() - 1) == 0
    C = ((E.applyfunc(D) + tau*Jeps*E + E*L)*E.inv()).applyfunc(s.simplify)
    etaC = (eta*C).applyfunc(s.simplify)
    anti = ((etaC - etaC.T)/2).applyfunc(s.simplify)
    sym = ((etaC + etaC.T)/2).applyfunc(s.simplify)
    M = E.T*eta*E
    S = ((M.applyfunc(D) + L.T*M + M*L)/2).applyfunc(s.simplify)
    assert (S - E.T*sym*E).applyfunc(s.simplify) == s.zeros(2)
    halfcurl = s.factor(anti[1, 0])           # anti = halfcurl * [[0,-1],[1,0]]
    print('eta C =', etaC)
    print('half curl (coefficient of [[0,-1],[1,0]] in antisym(eta C)) =', halfcurl)
    I = s.Symbol('I')
    dsol = s.solve(s.Eq(halfcurl, I), ds)
    assert len(dsol) == 1
    print('tilt equation: Ds =', s.factor(dsol[0]))
    symI = sym.subs(ds, dsol[0]).applyfunc(s.factor)
    print('sym(eta C) on the tilt equation =', symI)
    Gstar = s.factor(-symI.det())
    print('-det sym(eta C) =', Gstar)
    detM = s.factor(M.det())
    trM = s.factor(M.trace())
    print('det M =', detM, '   tr M =', trM)
    for e in (1, -1):
        p_ = P - b*sg
        print(f'eps={e:+d}: -det sym = {s.factor(Gstar.subs(eps, e))}')
        print(f'        tilt Ds = {s.factor(dsol[0].subs(eps, e))}')
        print(f'        tr M = {s.factor(trM.subs(eps, e))},  det M = {detM.subs(eps, e)}')
    # Euclidean check against X312 frame.py: G = p^2 + Y^2 with p=P-b s, Y=tau-I+b/K.
    p_ = P - b*sg
    Y_ = tau - I + b/K
    assert s.simplify(Gstar.subs(eps, 1) - (p_**2 + Y_**2)) == 0
    assert s.simplify(dsol[0].subs(eps, 1) - (-h - b*sg**2 - 2*Y_/K + b/K**2)) == 0
    print('Euclidean case reproduces X312 frame.py (G=p^2+Y^2 and its tilt equation).')
    # Lorentzian: express -det sym in the same p and a shifted Y.
    lor = s.factor(Gstar.subs(eps, -1))
    print('R^{2,1}: -det sym(eta C) =', lor)
    Yl = tau + I - b/K
    assert s.simplify(lor - (Yl**2 - p_**2)) == 0
    print('R^{2,1}: -det sym(eta C) = Yl^2 - p^2 with p = P - b s, Yl = tau + I - b/K (indefinite).')
    # Definite case h = b = n: tilt equation in Riccati form.
    n = s.Symbol('n')
    for e, sign_I in ((1, 1), (-1, -1)):
        ric = (2*tau + k**2*dsol[0].subs({eps: e, h: n, b: n})
               + n*(e*k**-2 + k**2*(1 + sg**2)) - 2*sign_I*I)
        assert s.simplify(ric) == 0
    print('Riccati: Euclidean 2tau+k^2 Ds+n(k^-2+k^2(1+s^2))=2I;'
          ' R^{2,1} 2tau+k^2 Ds+n(-k^-2+k^2(1+s^2))=-2I (sign of I is the orientation convention).')
    trL = trM.subs(eps, -1)
    assert s.simplify(trL - (1 - k**4*(1 + sg**2))/k**2) == 0
    print('R^{2,1}: tr M = (1-k^4(1+s^2))/k^2 takes every real value; Euclidean tr M >= 2 (det M = 1, M > 0).')
    # Consistency with M126 Theorem 2: constant planar data (tau = s = Ds = 0) with zero current I.
    for e in (1, -1):
        rest = s.factor((2*tau + n*(e*k**-2 + k**2*(1 + sg**2))).subs({tau: 0, sg: 0}))
        print(f'eps={e:+d}, tau=s=Ds=I=0: Riccati requires {rest} = 0')
    print('So a current-free circle needs n=0 in R^3 but only k=1 in R^{2,1}: M126 Thm 2 has R0=1, |B|=1, k=1.')
    print('PASS')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        traceback.print_exc()
        print('FAIL')
        sys.exit(3)
