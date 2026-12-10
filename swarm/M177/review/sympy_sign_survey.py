"""M177 referee: sympy 1.14 resultant against the determinant of Mathlib's sylvester f g m n, 400 random pairs.
Run: SW_CORES=8-11 swarm/sw run M177 swarm/M177/review/sympy_sign_survey.py"""
import sympy as sp, random
U=sp.Symbol('U')
def sylv_det(fc, gc):
    m, n = len(fc) - 1, len(gc) - 1
    N = m + n
    A = sp.zeros(N, N)
    for i in range(N):
        for j in range(N):
            if j < m:
                A[i, j] = gc[i - j] if j <= i <= j + n else 0
            else:
                j1 = j - m
                A[i, j] = fc[i - j1] if j1 <= i <= j1 + m else 0
    return sp.expand(A.det(method="bareiss")) if N else sp.Integer(1)
rng=random.Random(7)
from collections import Counter
bad=Counter(); tot=Counter()
for trial in range(400):
    m=rng.randint(1,5); n=rng.randint(1,5)
    fc=[sp.Integer(rng.randint(-5,5)) for _ in range(m)]+[sp.Integer(rng.choice([1,2,-3,5]))]
    gc=[sp.Integer(rng.randint(-5,5)) for _ in range(n)]+[sp.Integer(rng.choice([1,2,-3,5]))]
    T=sylv_det(fc,gc)
    F=sum(c*U**i for i,c in enumerate(fc)); G=sum(c*U**i for i,c in enumerate(gc))
    S=sp.resultant(F,G,U)
    tot[(m,n)]+=1
    if S!=T:
        bad[(m,n)]+=1
        if bad[(m,n)]<=1: print('differ',m,n,'F=',F,'G=',G,'mathlib',T,'sympy',S)
print('bad',dict(bad)); print('tot',{k:tot[k] for k in sorted(tot)})
print(sp.__version__)
