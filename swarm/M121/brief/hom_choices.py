"""M121 brief writer: generator degrees of the raw stage system under a few homogenisations (fast, no sympy).
For each row: terms as (dilation weight with 1/g = -1, power m of 1/g, unknown exponents).
  clear : multiply by g^N (N = max m): degree max(w) + N
  zform : z = kappa^2/g of weight 1: degree max(w + 2m)
  subst : a_kj = g^{mk} b_kj, then clear
"""
import re, sys, itertools
rows = [r for line in open(sys.argv[1]).read().splitlines() for r in line.split(',') if r != '0']
def terms(poly):
    for word in re.findall(r'[+-]?[^+-]+', poly):
        e = {}
        for tok in word.lstrip('+-').split('*'):
            if not tok[0].isdigit():
                n, _, p = tok.partition('^'); e[n] = e.get(n, 0) + int(p or 1)
        yield e
K = lambda n: int(n[1:].split('k')[0])
R = []
for r in rows:
    T = []
    for e in terms(r):
        m = e.get('iiG', 0) - e.get('g', 0)          # net power of 1/g
        w = sum((K(n) - 1) * x for n, x in e.items() if n.startswith('a')) + e.get('h', 0) + e.get('s', 0) + e.get('g', 0) - e.get('iiG', 0)
        ks = {}
        for n, x in e.items():
            if n.startswith('a'): ks[K(n)] = ks.get(K(n), 0) + x
        T.append((w, e.get('iiG', 0), e.get('g', 0), ks))
    R.append(T)
clear = [max(t[0] for t in T) + max(t[1] for t in T) for T in R]
zform = [max(t[0] + 2 * t[1] for t in T) for T in R]
print('clear', clear, 'sum', sum(clear)); print('zform', zform, 'sum', sum(zform))
ks = sorted({k for T in R for t in T for k in t[3]})
best = []
for ms in itertools.product(range(0, 4), repeat=len(ks)):
    mk = dict(zip(ks, ms))
    if any(k - 1 - mk[k] < 1 for k in ks): continue
    degs = []
    for T in R:
        # after substitution the net power of 1/g of a term drops by sum mk*exponent; dilation weight unchanged
        net = [t[1] - t[2] - sum(mk[k] * x for k, x in t[3].items()) for t in T]
        N = max(0, max(net))
        degs.append(max(t[0] for t in T) + N)
    best.append((sum(degs), max(degs), mk, degs))
best.sort(key=lambda x: (x[0], x[1]))
for b in best[:4]: print('subst', b[2], 'sum', b[0], 'max', b[1], b[3])
