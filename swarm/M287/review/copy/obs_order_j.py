"""M287: the order-j layer of 34's slow test with a tangential field that does not commute with X.

Model of the jets at a point of the join: functions of (xi, l) as truncated power series with
rational coefficients; X = d/dxi, T = a(xi,l) d/dl, so [X,T] = (X log a) T (the Lean `Point.comm`
with kappa = X log a).  H = xi^j * h(xi,l) (flux order j), every other coefficient a generic series
in (xi,l), ci = 1/c, A = A0 + A1 xi + ...  with A0 != 0.

Claim checked (the statement the Lean layer of order j proves, steps L1-L3 and O1-O3 of proof.md):
   X^i obs |_{xi=0} = 0 for i < 2j, and
   X^{2j} obs |_{xi=0} = binom(2j,j) * I^7 J^6 Delta^7 * (3 (DG)^2 - 2 G D^2 G - (2 D pi + pi^2) G^2),
   D = T/I on xi = 0, G = D F, F = (X^j H)|_0 / J|_0, pi = pu/I, all on xi = 0.
Exit status 0 iff every check passes."""
import random, sys
from fractions import Fraction as Fr
from math import comb, factorial

NL = 11      # series length in l
KEEP = 4     # coefficients compared after at most 6 l-derivatives

class S2:
    """sum c[i][k] xi^i l^k, i <= NX (exact in xi up to NX: no xi-derivative is taken), k < len."""
    __slots__ = ('c', 'nx')
    def __init__(self, c): self.c = c; self.nx = len(c) - 1
    @staticmethod
    def zero(nx, nl=NL): return S2([[Fr(0)]*nl for _ in range(nx+1)])
    @staticmethod
    def const(a, nx, nl=NL):
        z = S2.zero(nx, nl); z.c[0][0] = Fr(a); return z
    def nl(self): return len(self.c[0])
    def __add__(self, o):
        n = min(self.nl(), o.nl())
        return S2([[self.c[i][k] + o.c[i][k] for k in range(n)] for i in range(self.nx+1)])
    def __neg__(self): return S2([[-x for x in row] for row in self.c])
    def __sub__(self, o): return self + (-o)
    def __mul__(self, o):
        n = min(self.nl(), o.nl()); nx = self.nx
        out = [[Fr(0)]*n for _ in range(nx+1)]
        for i in range(nx+1):
            for i2 in range(nx+1-i):
                ra, rb, ro = self.c[i], o.c[i2], out[i+i2]
                for k, a in enumerate(ra[:n]):
                    if a:
                        for k2 in range(n-k):
                            b = rb[k2]
                            if b: ro[k+k2] += a*b
        return S2(out)
    def dl(self):
        return S2([[(k+1)*row[k+1] for k in range(len(row)-1)] for row in self.c])
    def inv(self):
        # 1/self as a series in xi with coefficients series in l (self.c[0] a unit in l)
        n = self.nl(); nx = self.nx
        a0 = self.c[0]
        b0 = [Fr(1)/a0[0]] + [Fr(0)]*(n-1)
        for k in range(1, n):
            b0[k] = -sum(a0[i]*b0[k-i] for i in range(1, k+1))/a0[0]
        def mul1(x, y): return [sum(x[i]*y[k-i] for i in range(k+1)) for k in range(n)]
        out = [b0]
        for i in range(1, nx+1):
            acc = [Fr(0)]*n
            for m in range(1, i+1):
                t = mul1(self.c[m][:n], out[i-m])
                acc = [u+v for u, v in zip(acc, t)]
            out.append([-x for x in mul1(b0, acc)])
        return S2(out)

def rs2(rng, nx, unit=True):
    c = [[Fr(rng.randint(-4, 4), rng.randint(1, 3)) for _ in range(NL)] for _ in range(nx+1)]
    if unit: c[0][0] = Fr(rng.randint(2, 6), rng.randint(1, 3))
    return S2(c)

def prod(*xs):
    out = xs[0]
    for x in xs[1:]: out = out*x
    return out

def obs_of(g, H, A, T):
    M = prod
    gam = M(A, H, g['c'])
    J = M(g['ci'], g['beta'], g['f'])
    V1 = M(g['B'], g['ju']) + M(g['pd'], g['f']) - g['m']
    C = M(g['B'], g['jd']) - T(M(g['c'], g['B'])) + M(g['pu'], g['c'], g['B'])
    I = M(g['delta'], g['B'])
    Dl = M(g['beta'], J) - M(gam, gam, g['B'])
    dd = M(gam, A, H); du = -M(g['beta'], A, H)
    blk = dict(d=Dl, a=M(C, dd) + M(V1, du) + M(g['pu'], Dl),
               b=M(A, M(V1, g['c'], g['B'], dd) + M(C, g['f'], du) + M(V1 - g['m'], Dl)),
               i=M(I, Dl), t=M(g['pu'], Dl), m=-M(A, g['m'], Dl))
    def nxt(q):
        s, w, u, r = q
        return (M(blk['d'], T(s)) + M(s, blk['a']) + M(w, blk['b']),
                M(blk['d'], T(w)) + M(w, blk['t']),
                M(blk['d'], T(u)) + M(s, blk['i']) + M(r, blk['m']),
                M(blk['d'], T(r)) + M(w, blk['i']))
    zero = H - H
    q0 = (J, H, zero, zero); q1 = nxt(q0); q2 = nxt(q1); q3 = nxt(q2)
    left = lambda q, l_: M(q[2], M(J, l_[1]) - M(H, l_[0])) - M(l_[2], M(J, q[1]) - M(H, q[0]))
    right = lambda q, l_: M(J, M(q[2], l_[3]) - M(l_[2], q[3]))
    obs = M(left(q1, q2), right(q1, q3)) - M(right(q1, q2), left(q1, q3))
    return obs, J, I, Dl

NAMES = ['c', 'delta', 'B', 'm', 'beta', 'f', 'pd', 'pu', 'jd', 'ju']
ok = True
for j in [1, 2]:
    for seed in [1, 2]:
        rng = random.Random(1000*j + seed)
        nx = 2*j
        g = {n: rs2(rng, nx) for n in NAMES}
        g['ci'] = g['c'].inv()
        a = rs2(rng, nx)                       # T = a d/dl, a depends on xi: [X,T] != 0
        A = rs2(rng, nx); A.c = [[row[0]] + [Fr(0)]*(NL-1) for row in A.c]   # T A = 0
        h = rs2(rng, nx, unit=False)
        H = S2.zero(nx)
        for i in range(nx+1-j): H.c[i+j] = list(h.c[i])      # H = xi^j h
        T = lambda x: a*x.dl()
        obs, J, I, Dl = obs_of(g, H, A, T)
        low = all(x == 0 for i in range(2*j) for x in obs.c[i][:KEEP])
        lead = [factorial(2*j)*x for x in obs.c[2*j][:KEEP]]          # X^{2j} obs at xi = 0
        # the prediction on xi = 0: one-variable series
        def at0(x): return S2([list(x.c[0])])
        a0, J0, I0, D0, pu0 = at0(a), at0(J), at0(I), at0(Dl), at0(g['pu'])
        Ii = I0.inv()
        D = lambda x: a0*x.dl()*Ii
        XjH = S2([[factorial(j)*x for x in h.c[0]]])
        F = XjH*J0.inv(); G = D(F); pi = pu0*Ii
        br = prod(S2.const(3, 0), D(G), D(G)) - prod(S2.const(2, 0), G, D(D(G))) \
            - (prod(S2.const(2, 0), D(pi)) + pi*pi)*G*G
        def pw(x, n):
            out = S2.const(1, 0)
            for _ in range(n): out = out*x
            return out
        pred = prod(S2.const(comb(2*j, j), 0), pw(I0, 7), pw(J0, 6), pw(D0, 7), br).c[0][:KEEP]
        # negative controls: the bracket without its pi term (34's zero-pairing bracket), and D = T (not T/I)
        br0 = prod(S2.const(3, 0), D(G), D(G)) - prod(S2.const(2, 0), G, D(D(G)))
        pred0 = prod(S2.const(comb(2*j, j), 0), pw(I0, 7), pw(J0, 6), pw(D0, 7), br0).c[0][:KEEP]
        n_cmp = min(len(lead), len(pred))
        good = low and lead == pred and any(x != 0 for x in lead) and n_cmp == KEEP and lead != pred0
        print(f'j={j} seed={seed}: X^i obs = 0 on the join for i<2j: {low}; '
              f'X^(2j) obs = binom(2j,j) I^7 J^6 Delta^7 * bracket: {lead == pred}; nonzero: {any(x != 0 for x in lead)}; '
              f'compared {n_cmp} coefficients, first = {lead[0]}; control without the pi term differs: {lead != pred0}')
        sys.stdout.flush()
        ok = ok and good
print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
sys.exit(0 if ok else 1)
