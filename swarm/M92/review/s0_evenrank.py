"""M92 review: rank of the 28 x 28 even Jacobian of M56's Q-model mod p at random points (claim 4, second engine to
prior/s0_evenjac.py's float SVD). Variables: the 33 even coordinates, e8_* = 0; the five free coordinates of each
choice held; Jacobian with respect to the other 28, at random F_p values of all coordinates and (h, g), for s = 0 and
a random s != 0. Exact mod p at random points (CLAIM: generic rank on s = 0 and off it).
usage: s0_evenrank.py [p] [npoints]"""
import os, sys, pickle, random
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
Q = pickle.load(open(os.path.join(ROOT, 'swarm', 'M56', 'runs', 'qmodel.pkl'), 'rb'))
names = Q['names']; nv = len(names)
p = int(sys.argv[1]) if len(sys.argv) > 1 else 2147483647
npts = int(sys.argv[2]) if len(sys.argv) > 2 else 3
rnd = random.Random(9292)
def cmod(c):
    from fractions import Fraction
    c = Fraction(c); return c.numerator % p * pow(c.denominator % p, p - 2, p) % p
polys = [[(m, cmod(c)) for m, c in Q['inv'][lab].items()] for lab in Q['inv_labels']]
def rank(A):
    A = [r[:] for r in A]; n = len(A); m = len(A[0]); r = 0
    for c in range(m):
        piv = next((i for i in range(r, n) if A[i][c]), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]; inv = pow(A[r][c], p - 2, p)
        for i in range(n):
            if i != r and A[i][c]:
                f = A[i][c] * inv % p
                A[i] = [(a - f * b) % p for a, b in zip(A[i], A[r])]
        r += 1
    return r
def jac(x, U):
    J = []
    for P in polys:
        row = []
        for j in U:
            acc = 0
            for m, c in P:
                if m[j]:
                    t = c * m[j] % p
                    for i, e in enumerate(m):
                        if e:
                            t = t * pow(x[i], e - (1 if i == j else 0), p) % p
                    acc += t
            row.append(acc % p)
        J.append(row)
    return J
e8 = ('e8_0', 'e8_2', 'e8_5', 'e8_6')
for label, FREE in (('M56 free set {e7_4, e8_*}', ('e7_4',) + e8), ('s = 0 free set {e7_0, e8_*}', ('e7_0',) + e8)):
    U = [i for i in range(33) if names[i] not in FREE]
    for k in range(npts):
        x = [rnd.randrange(1, p) for _ in range(nv)]
        for n in e8:
            x[names.index(n)] = 0
        out = []
        for s in (0, rnd.randrange(1, p)):
            x[names.index('ps')] = s
            out.append('s %s: rank %d' % ('0' if s == 0 else '!= 0', rank(jac(x, U))))
        print('%s, point %d mod %d: %s' % (label, k, p, ';  '.join(out)), flush=True)
