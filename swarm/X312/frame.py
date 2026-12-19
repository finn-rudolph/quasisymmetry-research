"""Algebraic checks in the fixed area frame. See frame.md."""
import sys
import traceback

import sympy as s


def check():
    k, y, h, b, I, P, Y = s.symbols('k s h b I P Y')
    K = k**2
    tau = Y + I - b/K
    X = -b*y
    p = P + X

    def red(v):
        return s.factor(s.expand(v))

    def D(f):
        return red(k*P*s.diff(f, k) + (-h-b*y*y-2*Y/K+b/K**2)*s.diff(f, y))

    E = s.Matrix([[1/k, 0], [k*y, k]])
    assert E.det() == 1
    J = s.Matrix([[0, -1], [1, 0]])
    L = J*s.diag(h, b)
    C = ((E.applyfunc(D) + tau*J*E + E*L)*E.inv()).applyfunc(red)
    assert (C - s.Matrix([[-p, -I-Y], [I-Y, p]])).applyfunc(red) == s.zeros(2)
    M = E.T * E
    S = (M.applyfunc(D)+L.T*M+M*L)/2
    assert red(S.det()+p**2+Y**2) == 0
    assert (S - E.T*(C+C.T)*E/2).applyfunc(red) == s.zeros(2)

    F, z = (s.diag(b, h)*M).trace(), K*X
    a = F-2*b/K
    assert red(D(F) - 2*a*p - 4*X*Y) == 0
    assert red(a**2 + 4*X**2 - F**2 + 4*b*h) == 0
    assert red(z**2 - (b*F*K-b*h*K**2-b**2)) == 0
    assert red(D(z) - (2*z*p+2*b*Y+2*b*h*K-b*F)) == 0
    t = s.Symbol('t')
    sub = {P:2*t*X-X, Y:-t*a}
    assert red(D(F).subs(sub)) == 0
    assert red((p**2+Y**2).subs(sub)-t**2*(F**2-4*b*h)) == 0
    assert red(D(K).subs(sub) - 2*(2*t-1)*z) == 0
    assert red(D(z).subs(sub) - (2*t-1)*(b*F-2*b*h*K)) == 0
    print('Area frame, strain determinant, conserved energy reduction verified', flush=True)

    # Linear change in the disk curl from displacement E*(0,f)*u**m.
    # Work in the disk, with all constants in the normal plane. Let U=u**m
    # remain a formal multiplicative factor, so no specialized degree is used.
    u, v, f, df, m = s.symbols('u v f df m')
    point = s.Matrix([u, v])
    e2 = E[:,1]
    dW = (e2*df + (e2.applyfunc(D)+tau*J*e2)*f - m*b*v/u*e2*f)
    W1 = C * E * point
    dP = E.T*dW + s.Matrix([m*f*(W1.dot(e2))/u, 0])
    dc = red(u*(s.diff(dP[1],u)+m*dP[1]/u-s.diff(dP[0],v)))
    assert red(dc - m*K*(df-2*X*f-(m-1)*b*v*f/u)) == 0
    print('Change in curl / u**(m-1) =', dc)
    # Use physical free displacement k f in the orthonormal frame.
    a0, a1, da1 = s.symbols('c0 c1 dc1')
    f0 = a1*(m+1)/(m*(m-1)*b*K)
    df0 = red(s.diff(f0, a1)*da1+D(f0))
    assert red((m-1)*b*(a0+m*K*(df0-2*X*f0)/(m+1))
               - ((m-1)*b*a0+da1-2*p*a1)) == 0
    print('Remaining curl = (m-1)b c0 + (D-2p)c1')
    assert red(M.det()-1) == 0
    print('PASS. Common formula for arbitrary diagonal Hessian.')


if __name__ == '__main__':
    try:
        check()
    except Exception:
        traceback.print_exc()
        print('FAIL. Fixed frame identity not verified.')
        sys.exit(3)
