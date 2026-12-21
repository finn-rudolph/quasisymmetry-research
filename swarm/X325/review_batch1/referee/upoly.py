from fractions import Fraction as Fr
def pnorm(p):
    p = list(p)
    while p and p[-1] == 0: p.pop()
    return p
def padd(a, b):
    n = max(len(a), len(b)); return pnorm([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])
def pscale(a, c): return pnorm([x * c for x in a])
def pmul(a, b):
    if not a or not b: return []
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return pnorm(r)
def pdivmod(a, b):
    a = pnorm(a); b = pnorm(b); q = [Fr(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and a:
        c = a[-1] / b[-1]; k = len(a) - len(b); q[k] = c
        a = pnorm([a[i] - (c * b[i - k] if i >= k else 0) for i in range(len(a))])
    return pnorm(q), a
def pgcd(a, b):
    a = pnorm(a); b = pnorm(b)
    while b:
        a, b = b, pdivmod(a, b)[1]
    return pscale(a, 1 / a[-1]) if a else a
def peval(p, x):
    r = 0
    for c in reversed(p): r = r * x + c
    return r
def real_roots(p, lo=-1e6, hi=1e6):
    """crude: numpy roots"""
    import numpy as np
    return np.roots([float(c) for c in reversed(p)])
