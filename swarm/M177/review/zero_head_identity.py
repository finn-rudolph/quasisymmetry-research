"""M177 referee: Res_{m,n}(f, g) = f_m Res_{m,n-1}(f, g) when g_n = 0 (edit E1), against Mathlib's sylvester.
Run: SW_CORES=8-11 swarm/sw run M177 swarm/M177/review/zero_head_identity.py"""
import sympy as sp, random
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
rng=random.Random(3); ok=True
for t in range(300):
    m=rng.randint(0,5); n=rng.randint(1,5)
    fc=[sp.Integer(rng.randint(-5,5)) for _ in range(m+1)]
    gc=[sp.Integer(rng.randint(-5,5)) for _ in range(n)]+[sp.Integer(0)]
    lhs=sylv_det(fc,gc); rhs=fc[-1]*sylv_det(fc,gc[:-1])
    if lhs!=rhs: ok=False; print('FAIL',m,n,fc,gc,lhs,rhs)
print('Res_{m,n}(f,g) = f_m Res_{m,n-1}(f,g) when g_n = 0, 300 random cases:', ok)
