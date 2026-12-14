"""M191: expanded size of the first factor at the row (18) along a ladder of representations (sympy, exact).

L0 = R2: atoms beta a B J f Shat m.  L1: a = A chi.  L2: + J = beta (1 + eta).  L3: + f = c (1 + eta).
L4 = R3: + beta = k - eta zz.  Also the size of the Laplace expansion before cancellation (sum of the term
counts of the 24 permutation products, each expanded), a proxy for the work of a normalizing tactic.
"""
import itertools
import sympy as sp
from sympy.combinatorics import Permutation

beta, a, B, J, f, S, m = sp.symbols('beta a B J f Shat m')
k, eta, zz, A, chi, c = sp.symbols('k eta zz A chi c')

def rows(beta, a, B, J, f, S, m):
    M = sp.Matrix([[0, beta, a, 0], [0, 0, 0, 1], [B, 0, 0, 0], [0, a*B, J, 0]])
    p = f*B*S
    r = sp.Matrix([[0, -4*(p*beta + m*a*B), -4*(p*a + m*J), 0]])
    out = []
    for j in range(7):
        if j >= 3:
            out.append(r)
        r = r*M
    return sp.Matrix.vstack(*out)

ladder = [
    ("L0 (R2)", dict(), (beta, a, B, J, f, S, m)),
    ("L1 a=A chi", dict(a=A*chi), (beta, A, chi, B, J, f, S, m)),
    ("L2 +J=beta(1+eta)", dict(a=A*chi, J=beta*(1+eta)), (beta, A, chi, B, eta, f, S, m)),
    ("L3 +f=c(1+eta)", dict(a=A*chi, J=beta*(1+eta), f=c*(1+eta)), (beta, A, chi, B, eta, c, S, m)),
    ("L4 (R3) +beta=k-eta zz", dict(a=A*chi, J=(k-eta*zz)*(1+eta), f=c*(1+eta), beta=k-eta*zz),
     (k, eta, zz, A, chi, B, c, S, m)),
]
for name, sub, gens in ladder:
    args = dict(beta=beta, a=a, B=B, J=J, f=f, S=S, m=m)
    args.update(sub)
    R = rows(**args)
    R = R.applyfunc(sp.expand)
    laplace = 0
    total = 0
    for perm in itertools.permutations(range(4)):
        prod = 1
        for i in range(4):
            prod *= R[i, perm[i]]
        if prod != 0:
            e = sp.expand(prod)
            laplace += len(sp.Add.make_args(e))
            total += Permutation(list(perm)).signature() * e
    P = sp.Poly(sp.expand(total), *gens)
    entry_terms = sum(len(sp.Add.make_args(e)) for e in R if e != 0)
    print("%-24s row-entry terms %5d  Laplace terms before cancellation %7d  result %5d terms, degree %d, max bits %d"
          % (name, entry_terms, laplace, len(P.terms()), P.total_degree(),
             max(abs(int(cf)).bit_length() for cf in P.coeffs())))
