"""Evaluate the bi-Laplacian on a constant-h solution with H=0 and G=O(delta^4).

Indices in the Euclidean Frenet frame are 0=T, 1=N, 2=binormal.
A, C, K are ambient derivatives of chi of orders 2,3,4.
Build the entries from harmonicity and the transport derivatives of G/2.
All comparison is exact. K can have incompatibilities off H=0.

Run: SW_THREADS=1 swarm/sw run X140 swarm/X140/rod_trace.py
"""
import sys
from itertools import product
from functools import lru_cache
import sympy as s

k, x, y, h, E = s.symbols('k x y h E')
w = k**2
energy = x*x + y*y + w/4
H = 2*energy**2 - h*(h*(x*x+y*y) + w*y/2)
om = s.Matrix([[0,-k,0], [k,0,-y], [0,y,0]])
A = s.Matrix([[0,k,0], [k,-x,-y], [0,-y,x]])
idx = range(3)


def deriv(f):
    return s.expand(k*x*f.diff(k) + ((2*y-h)*y-w/4)*f.diff(x) + (h-2*y)*x*f.diff(y))


def cov(Q, *args):
    """Derivative in direction e0 of a covariant tensor in the moving frame."""
    return s.expand(deriv(Q(*args)) - action(om, Q, *args))


def action(M, Q, *args):
    return sum(M[j,i]*Q(*args[:p], j, *args[p+1:]) for p,i in enumerate(args) for j in idx)


def substitute_H(f):
    """Restrict to H=0 using 2wy-hw=8 E^2/h-4 E h and energy=E."""
    f = s.expand(f)
    # Expressions are Laurent polynomials in k and polynomials in x,y.
    if not f:
        return s.Integer(0)
    terms = s.Poly(f, x).terms()
    reduced = sum(coeff*x**(a%2)*(E-w/4-y**2)**(a//2) for (a,),coeff in terms)
    return s.factor(s.cancel(reduced.subs(y, h/2+(4*E**2/h-2*E*h)/w)))


def check(label, expr, reduce=False):
    val = substitute_H(expr) if reduce else s.expand(expr)
    if val != 0:
        raise ArithmeticError(f'{label}: {val}')


C0 = A.applyfunc(deriv)+om*A-A*om
D = A*A+C0  # D^2 (F/2)
C1 = (-(D.applyfunc(deriv)+(om+A)*D+D*(om+A).T)/k).applyfunc(s.expand)


@lru_cache(None)
def C(*args):
    i,j,l = sorted(args)
    if i == 0:
        return C0[j,l].expand()
    if i == 1:
        return C1[j,l]
    return -C0[0,2]-C1[1,2]


@lru_cache(None)
def K0(i,j,l):
    return cov(C, i,j,l)


@lru_cache(None)
def D3(i,j,l):
    # D^3(F/2)
    return s.expand(K0(i,j,l)+action(A, C, i,j,l))


@lru_cache(None)
def K1(i,j,l):
    # D^3(G/2) = 0
    terms = sum(D[i0,p]*C(p,j0,l0) for p in idx for i0,j0,l0 in
                [(i,j,l), (j,l,i), (l,i,j)])
    return s.expand(-(cov(D3, i,j,l)+action(A, D3, i,j,l)+terms)/k)


@lru_cache(None)
def K(*args):
    i,j,l,m = sorted(args)
    if i == 0:
        return K0(j,l,m)
    if i == 1:
        return K1(j,l,m)
    return -K0(0,2,2)-K1(1,2,2)


def main():
    print('SymPy', s.__version__)
    check('conserved E', deriv(energy))
    check('conserved H', deriv(H))
    check('H substitution', H, True)
    print('PASS conserved E,H and specialization to H=0')
    for j,l in product(idx,repeat=2):
        check('C0', C(0,j,l)-C0[j,l])
        check('C1', C(1,j,l)-C1[j,l])
    for j in idx:
        check('C trace', sum(C(i,i,j) for i in idx))
    print('PASS third jet symmetry and traces')
    for j,l,m in product(idx,repeat=3):
        check('K0', K(0,j,l,m)-K0(j,l,m), True)
        check('K1', K(1,j,l,m)-K1(j,l,m), True)
    for j,l in product(idx,repeat=2):
        check('K trace', sum(K(i,i,j,l) for i in idx), True)
    print('PASS fourth jet symmetry and traces on H=0')
    norm_C = s.expand(sum(C(*I)**2 for I in product(idx, repeat=3)))
    tr_ACC = sum(A[i,j]*C(i,p,q)*C(j,p,q) for i,j,p,q in product(idx,repeat=4))
    tr_AAK = sum(A[i,j]*A[p,q]*K(i,j,p,q) for i,j,p,q in product(idx,repeat=4))
    # Delta(G)/4 = B(V)+tr(A^3), then product rule once more.
    val = 2*deriv(norm_C) + 10*tr_ACC + 4*tr_AAK
    print('|C|^2 =', substitute_H(norm_C))
    print('A:C:C =', substitute_H(tr_ACC))
    print('A:A:K =', substitute_H(tr_AAK))
    check('bi-Laplacian', val+4*E*x*(3*h**2-14*E), True)
    print('PASS Delta^2 G / 4 =', substitute_H(val))
    print('All checks passed.')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        print('INCOMPLETE:', exc, file=sys.stderr)
        sys.exit(3)
