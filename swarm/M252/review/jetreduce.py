"""Symbolic reduction of the jet identities of lane M252 (companion 32).

Jets of T (orders 1..NT) and f (orders 2..NT) at 0 are symbols, with T(0) = e0 and
grad f(0) = (0, k, 0). The constraints |T| = 1, <T, grad f> = 0, DT(T) = grad f, div T = 0 are
solved order by order for pivot jets (their coefficients at the top order depend on the order-0
data only); rows without pivots give compatibility polynomials in lower jets. The residuals
  R0 = T lam,  R1 = V lam - 4 T E   (jet_energy)
are reduced by these substitutions; a residual that reduces to 0 holds on the constraint jets.
Usage: python jetreduce.py [NT] [k]  (k rational, default 2).
"""
import itertools
import sys

import sympy as sp

NT = int(sys.argv[1]) if len(sys.argv) > 1 else 3
k = sp.Rational(sys.argv[2]) if len(sys.argv) > 2 else sp.Integer(2)
X = sp.symbols('x0:3')


def multi(n):
    return [a for a in itertools.product(range(n + 1), repeat=3) if sum(a) == n]


def mono(a):
    return sp.Mul(*[X[i] ** a[i] / sp.factorial(a[i]) for i in range(3)])


def coeff(poly, a):
    p = sp.Poly(sp.expand(poly), *X)
    return p.coeff_monomial(sp.Mul(*[X[i] ** a[i] for i in range(3)])) * sp.Mul(
        *[sp.factorial(a[i]) for i in range(3)])


cT = {(i, (0, 0, 0)): sp.Integer(1 if i == 0 else 0) for i in range(3)}
cf = {(0, 0, 0): sp.Integer(0), (1, 0, 0): sp.Integer(0), (0, 1, 0): k, (0, 0, 1): sp.Integer(0)}
compat = []
for n in range(1, NT + 1):
    unk = {}
    for i in range(3):
        for a in multi(n):
            unk[('T', i, a)] = sp.Symbol(f'T{i}_{a[0]}{a[1]}{a[2]}')
    if n >= 2:
        for a in multi(n):
            unk[('f', a)] = sp.Symbol(f'f_{a[0]}{a[1]}{a[2]}')
    T = [sp.Add(*[(cT[(i, a)] if (i, a) in cT else unk[('T', i, a)]) * mono(a)
                  for m in range(n + 1) for a in multi(m)]) for i in range(3)]
    f = sp.Add(*[(cf[a] if a in cf else unk[('f', a)]) * mono(a)
                 for m in range(n + 1) for a in multi(m)])
    gf = [sp.diff(f, X[i]) for i in range(3)]
    C1 = sum(T[i] ** 2 for i in range(3)) - 1
    C2 = sum(T[i] * gf[i] for i in range(3))
    C3 = [sum(T[j] * sp.diff(T[i], X[j]) for j in range(3)) - gf[i] for i in range(3)]
    C4 = sum(sp.diff(T[i], X[i]) for i in range(3))
    eqs = [coeff(C1, a) for a in multi(n)]
    for a in multi(n - 1):
        eqs += [coeff(C2, a), coeff(C4, a)] + [coeff(C3[i], a) for i in range(3)]
    syms = list(unk.values())
    A, b = sp.linear_eq_to_matrix(eqs, syms)
    m = A.shape[0]
    RE, piv = A.row_join(sp.eye(m)).rref()
    R = RE[:, :A.shape[1]]
    E = RE[:, A.shape[1]:]
    Eb = (E * b).applyfunc(sp.expand)
    sub = {}
    for r, c in enumerate(piv):
        if c >= A.shape[1]:
            break
        sub[syms[c]] = sp.expand(Eb[r] - sum(R[r, j] * syms[j] for j in range(A.shape[1])
                                             if j != c))
    npiv = len([c for c in piv if c < A.shape[1]])
    for r in range(npiv, m):
        if Eb[r] != 0:
            compat.append(Eb[r])
    for key, sym in unk.items():
        val = sub.get(sym, sym)
        if key[0] == 'T':
            cT[(key[1], key[2])] = val
        else:
            cf[key[1]] = val
    print(f'step {n}: {len(syms)} unknowns, {npiv} pivots, {len(compat)} compatibility '
          f'polynomials so far', flush=True)

T = [sp.Add(*[cT[(i, a)] * mono(a) for m in range(NT + 1) for a in multi(m)]) for i in range(3)]
f = sp.Add(*[cf[a] * mono(a) for m in range(NT + 1) for a in multi(m)])
kap = [sp.diff(f, X[i]) for i in range(3)]
at0 = {X[0]: 0, X[1]: 0, X[2]: 0}


def D(g, v):
    return sum(sp.diff(g, X[i]) * v[i] for i in range(3))


def cross(u, v):
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def dot(u, v):
    return sum(u[i] * v[i] for i in range(3))


curl = [sp.diff(T[2], X[1]) - sp.diff(T[1], X[2]), sp.diff(T[0], X[2]) - sp.diff(T[2], X[0]),
        sp.diff(T[1], X[0]) - sp.diff(T[0], X[1])]
lam = dot(curl, T)
DkT = [D(kap[i], T) for i in range(3)]
w = dot(kap, kap)
TxK = cross(T, kap)
xr = dot(kap, DkT) / w
tau = dot(DkT, TxK) / w
y = tau - lam / 2
E = xr ** 2 + y ** 2 + w / 4
R0 = sp.expand(D(lam, T).subs(at0))
print('R0 = T lam at 0 :', R0)
R1 = sp.simplify(sp.together((D(lam, TxK) - 4 * D(E, T)).subs(at0)))
print('R1 = V lam - 4 T E at 0 :', R1)
print('R1 minus each compatibility polynomial:',
      [sp.expand(sp.numer(sp.together(R1)) * sp.denom(sp.together(c)) -
                 sp.numer(sp.together(c)) * sp.denom(sp.together(R1))) == 0 for c in compat])
if NT >= 4:
    # jet_moment: R2 = V E + lam T E - T S (S6's D E = S'); with T E = 0 it is V E - T S
    S = 2 * (y * D(xr, T) - xr * D(y, T)) - (4 * E - w / 2) * y
    R2 = sp.together((D(E, TxK) + lam * D(E, T) - D(S, T)).subs(at0))
    R2n = sp.expand(sp.numer(R2))
    print('R2 numerator terms:', len(R2n.as_ordered_terms()), ' denominator:', sp.denom(R2))
    G = [sp.expand(sp.numer(sp.together(c))) for c in compat]
    q, r = sp.reduced(R2n, G, *sorted(R2n.free_symbols | set().union(
        *[g.free_symbols for g in G]), key=str))
    print('R2 numerator modulo the compatibility polynomials:', sp.expand(r))
