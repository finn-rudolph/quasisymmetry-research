"""M287: identify the leading flux coefficient of 34's slow test `obs` at an isodynamic join.

Exact rational arithmetic on truncated power series in the arclength l (jets at one point),
and a formal parameter eps for xi^j (T eps = 0).  Data.obs is transcribed from
ZeroJoinHighSystem.lean / ZeroJoinHighSlow.lean (block, Row.next, Row.minor).

Checks
 (C1) exact, every H:  obs = -J^2 * I * Delta * det[q0;q1;q2;q3], the 4x4 determinant of the
      Delta-cleared rows q0=(J,H,0,0), q_{k+1}=next(q_k).
 (C2) H = eps*h, c*ci = 1:  [eps^2] obs = I0^7 * J0^6 * Delta0^7 * (3 G'^2 - 2 G G'' - (2 pi' + pi^2) G^2),
      ' = T/I0, G = F', F = h/J0, pi = pu/I0, everything at eps = 0.   (M181 (A1), sign and factor.)
 (C3) the modified Row.advance of the order-j layer:
      s' = i(Ds + pi s), w' = i(Dw + pi w + G s), u' = i(Du + s), r' = i(Dr + w + G u)
      gives pivot(q,l,k) = i^3 q.u^4 (3 (DG)^2 - 2 G D^2 G - (2 D pi + pi^2) G^2), q = adv(initial j 0).
 (C4) with pi = D(B2)/B2, u = B2*G, D' = B2*D:
      3 (DG)^2 - 2 G D^2G - (2 D pi + pi^2) G^2 = (3 (D'u)^2 - 2 u D'D'u) / B2^4.
 (C5) exact, every H, c*ci = 1:  J*(a - t) + H*(b - m) = 0 (Data.block_relation), and
      (a + F b)/Delta = pu - A m F with F = H/J: 34's slow system is M181's system (20).
 (C7) the Wronskian in tau of (1, u, F + tau*u), u = dF/dtau, is 3 u'^2 - 2 u u'' (three-point elimination).
 (C8) 3 u'^2 - 2 u u'' = -2 u^2 * Schwarzian(F; tau): the bracket vanishes iff F is a Moebius function of tau.
 (C9) multiplying the entries s, w of the layer rows by W (pi = D(W)/W) gives 34's Row.advance for the
      derivation E = W*D, with i/W and G~ = E F; the pivot is multiplied by W. So Row.wronskian is reused as it is.
Exit status 0 iff all checks pass."""
import random, sys
from fractions import Fraction as Fr

N = 14          # series length in l
KEEP = 5        # compare this many coefficients (each T loses one; at most 6 T's are applied)

class S:
    """Truncated power series in l with Fraction coefficients; `n` valid coefficients."""
    __slots__ = ('c',)
    def __init__(self, c): self.c = list(c)
    @staticmethod
    def const(a, n=N): return S([Fr(a)] + [Fr(0)]*(n-1))
    def __add__(self, o):
        o = o if isinstance(o, S) else S.const(o, len(self.c))
        n = min(len(self.c), len(o.c)); return S([self.c[i]+o.c[i] for i in range(n)])
    __radd__ = __add__
    def __neg__(self): return S([-x for x in self.c])
    def __sub__(self, o): return self + (-o if isinstance(o, S) else S.const(-Fr(o), len(self.c)))
    def __rsub__(self, o): return (-self) + o
    def __mul__(self, o):
        if not isinstance(o, S): return S([x*Fr(o) for x in self.c])
        n = min(len(self.c), len(o.c)); out = [Fr(0)]*n
        for i, a in enumerate(self.c[:n]):
            if a:
                for k in range(n-i): out[i+k] += a*o.c[k]
        return S(out)
    __rmul__ = __mul__
    def inv(self):
        n = len(self.c); a0 = self.c[0]; assert a0 != 0
        out = [Fr(1)/a0] + [Fr(0)]*(n-1)
        for k in range(1, n):
            out[k] = -sum(self.c[i]*out[k-i] for i in range(1, k+1))/a0
        return S(out)
    def T(self): return S([(i+1)*self.c[i+1] for i in range(len(self.c)-1)])
    def head(self, k=KEEP):
        assert len(self.c) >= k, 'series too short for the comparison'
        return self.c[:k]

class E:
    """a0 + eps a1 + eps^2 a2 (truncated), coefficients series in l; T eps = 0."""
    __slots__ = ('a',)
    def __init__(self, a): self.a = list(a)
    def __add__(self, o): return E([x+y for x, y in zip(self.a, o.a)])
    def __neg__(self): return E([-x for x in self.a])
    def __sub__(self, o): return self + (-o)
    def __mul__(self, o):
        n = len(self.a)
        return E([sum((self.a[i]*o.a[k-i] for i in range(k+1)), S.const(0, 1)) if False else
                  _sum([self.a[i]*o.a[k-i] for i in range(k+1)]) for k in range(n)])
    def T(self): return E([x.T() for x in self.a])
def _sum(xs):
    out = xs[0]
    for x in xs[1:]: out = out + x
    return out

def rser(rng, n=N, unit=True):
    c = [Fr(rng.randint(-5, 5), rng.randint(1, 4)) for _ in range(n)]
    if unit: c[0] = Fr(rng.randint(2, 7), rng.randint(1, 3))
    return S(c)

NAMES = ['c', 'delta', 'B', 'm', 'beta', 'f', 'pd', 'pu', 'jd', 'ju']

def build(g, H, A, mul, T):
    """Data.block, obs and the Krylov rows; generic over the coefficient ring."""
    M = lambda *xs: _prod(xs, mul)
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
    return dict(obs=obs, J=J, I=I, Dl=Dl, blk=blk, rows=(q0, q1, q2, q3))

def _prod(xs, mul):
    out = xs[0]
    for x in xs[1:]: out = mul(out, x)
    return out

def det4(rows):
    import itertools
    tot = None
    for perm in itertools.permutations(range(4)):
        sgn = 1
        for i in range(4):
            for k in range(i+1, 4):
                if perm[i] > perm[k]: sgn = -sgn
        term = rows[0][perm[0]]*rows[1][perm[1]]*rows[2][perm[2]]*rows[3][perm[3]]
        term = term if sgn == 1 else -term
        tot = term if tot is None else tot + term
    return tot

ok = True
def report(name, cond):
    global ok
    print(f'{name}: {"PASS" if cond else "FAIL"}'); sys.stdout.flush()
    ok = ok and cond

# ---------- (C1), (C5): exact identities for general H ----------
for seed in [1, 2]:
    rng = random.Random(seed)
    g = {n: rser(rng) for n in NAMES}
    g['ci'] = g['c'].inv()
    H = rser(rng, unit=False); A = S.const(Fr(3, 2))
    r = build(g, H, A, lambda x, y: x*y, lambda x: x.T())
    lhs = r['obs']; rhs = -(r['J']*r['J']*r['I']*r['Dl']*det4(r['rows']))
    report(f'(C1) seed {seed}: obs = -J^2 I Delta det[q0..q3]', lhs.head() == rhs.head())
    b = r['blk']
    rel = r['J']*(b['a'] - b['t']) + H*(b['b'] - b['m'])
    report(f'(C5a) seed {seed}: J(a-t) + H(b-m) = 0', all(x == 0 for x in rel.head(8)))
    # (a + F b)/Delta = pu - A m F, cleared: J a + H b = Delta (J pu - A m H)
    rel2 = r['J']*b['a'] + H*b['b'] - r['Dl']*(r['J']*g['pu'] - A*g['m']*H)
    report(f'(C5b) seed {seed}: J a + H b = Delta (J pu - A m H)', all(x == 0 for x in rel2.head(8)))

# ---------- (C2): the eps^2 coefficient ----------
for A0 in [Fr(3, 2), Fr(0)]:
    for seed in [1, 2, 3]:
        rng = random.Random(100 + seed)
        g0 = {n: rser(rng) for n in NAMES}; g0['ci'] = g0['c'].inv()
        g1 = {n: rser(rng, unit=False) for n in NAMES}
        # ci = 1/c to first order in eps: ci1 = -c1/c0^2 (second order is irrelevant at eps^2: checked by (2) of the brief)
        g1['ci'] = -(g1['c']*g0['ci']*g0['ci'])
        h = rser(rng, unit=False)
        z = S.const(0)
        gE = {n: E([g0[n], g1[n], z]) for n in g0}
        r = build(gE, E([z, h, z]), E([S.const(A0), S.const(Fr(1, 3)), z]), lambda x, y: x*y, lambda x: x.T())
        o = r['obs'].a
        J0 = r['J'].a[0]; I0 = r['I'].a[0]; D0 = r['Dl'].a[0]
        Ii = I0.inv()
        dot = lambda x: x.T()*Ii
        F = h*J0.inv(); G = dot(F); pi = g0['pu']*Ii
        br = 3*dot(G)*dot(G) - 2*G*dot(dot(G)) - (2*dot(pi) + pi*pi)*G*G
        def pw(x, n):
            out = S.const(1)
            for _ in range(n): out = out*x
            return out
        pred = pw(I0, 7)*pw(J0, 6)*pw(D0, 7)*br
        c0 = all(x == 0 for x in o[0].head()) and all(x == 0 for x in o[1].head())
        c2 = o[2].head() == pred.head()
        nz = any(x != 0 for x in o[2].head())
        report(f'(C2) A0={A0} seed {seed}: eps^0, eps^1 vanish: {c0}; [eps^2]obs = I^7 J^6 Delta^7 * bracket(A1): {c2}; nonzero: {nz}',
               c0 and c2 and nz)

# ---------- (C3), (C4): symbolic, one derivation D ----------
import sympy as sp
x = sp.Symbol('x')
i, jj, G, pi, B2 = [sp.Function(n)(x) for n in ['i', 'j', 'G', 'pi', 'B2']]
D = lambda e: sp.diff(e, x)
def adv(l):
    s, w, u, r = l
    return (i*(D(s) + pi*s), i*(D(w) + pi*w + G*s), i*(D(u) + s), i*(D(r) + w + G*u))
q = adv((jj, 0, 0, 0)); l = adv(q); k = adv(l)
pivot = (q[2]*l[1] - l[2]*q[1])*(q[2]*k[3] - k[2]*q[3]) - (q[2]*l[3] - l[2]*q[3])*(q[2]*k[1] - k[2]*q[1])
br = 3*D(G)**2 - 2*G*D(D(G)) - (2*D(pi) + pi**2)*G**2
report('(C3) pivot = i^3 q.u^4 * (3(DG)^2 - 2 G D^2G - (2 D pi + pi^2) G^2)',
       sp.expand(pivot - i**3*q[2]**4*br) == 0)
u = sp.Function('u')(x)
Dp = lambda e: B2*D(e)
brb = br.subs(pi, D(B2)/B2).subs(G, u/B2).doit()
report("(C4) bracket = (3 (D'u)^2 - 2 u D'D'u)/B2^4 with pi = D(B2)/B2, u = B2 G, D' = B2 D",
       sp.simplify(brb - (3*Dp(u)**2 - 2*u*Dp(Dp(u)))/B2**4) == 0)

# ---------- (C7), (C8): the bracket as a Wronskian and as a Schwarzian (inbox test, three points) ----------
tau = sp.Symbol('tau')
Ff = sp.Function('F')(tau)
uu = sp.diff(Ff, tau)
Wr = sp.Matrix([[1, uu, Ff + tau*uu],
                [0, sp.diff(uu, tau), sp.diff(Ff + tau*uu, tau)],
                [0, sp.diff(uu, tau, 2), sp.diff(Ff + tau*uu, tau, 2)]]).det()
report("(C7) Wronskian in tau of (1, u, F + tau u), u = dF/dtau, equals 3 u'^2 - 2 u u''",
       sp.expand(Wr - (3*sp.diff(uu, tau)**2 - 2*uu*sp.diff(uu, tau, 2))) == 0)
schw = sp.diff(Ff, tau, 3)/uu - sp.Rational(3, 2)*(sp.diff(Ff, tau, 2)/uu)**2
report("(C8) 3 u'^2 - 2 u u'' = -2 u^2 * Schwarzian(F; tau)",
       sp.simplify(3*sp.diff(uu, tau)**2 - 2*uu*sp.diff(uu, tau, 2) + 2*uu**2*schw) == 0)

# ---------- (C9): rescaling (s, w) by W = B2 turns the modified advance into 34's Row.advance ----------
# 34's advance: s' = i(Es), w' = i(Ew + G s), u' = i(Eu + s), r' = i(Er + w + G u)   (ZeroJoinHighWronskian.lean)
Wt, Fq = sp.Function('W')(x), sp.Function('F')(x)
piW = D(Wt)/Wt
Gq = D(Fq)
def adv0(l):      # the order-j layer at nonzero pairing, pi = D(W)/W, G = D F
    s, w, u, r = l
    return (i*(D(s) + piW*s), i*(D(w) + piW*w + Gq*s), i*(D(u) + s), i*(D(r) + w + Gq*u))
E = lambda e: Wt*D(e)
def adv34(l):     # Row.advance E (i/W) (E F)
    s, w, u, r = l
    it, Gt = i/Wt, E(Fq)
    return (it*E(s), it*(E(w) + Gt*s), it*(E(u) + s), it*(E(r) + w + Gt*u))
resc = lambda l: (Wt*l[0], Wt*l[1], l[2], l[3])
gen = tuple(sp.Function(n)(x) for n in ['s0', 'w0', 'u0', 'r0'])
report('(C9a) rescale(adv0(l)) = Row.advance E (i/W) (E F) (rescale l) for a general row l, E = W D',
       all(sp.simplify(a - b) == 0 for a, b in zip(resc(adv0(gen)), adv34(resc(gen)))))
def piv(q, l, k):
    return (q[2]*l[1] - l[2]*q[1])*(q[2]*k[3] - k[2]*q[3]) - (q[2]*l[3] - l[2]*q[3])*(q[2]*k[1] - k[2]*q[1])
gen2 = tuple(sp.Function(n)(x) for n in ['s1', 'w1', 'u1', 'r1'])
gen3 = tuple(sp.Function(n)(x) for n in ['s2', 'w2', 'u2', 'r2'])
report('(C9b) pivot(rescaled rows) = W * pivot(rows)',
       sp.expand(piv(resc(gen), resc(gen2), resc(gen3)) - Wt*piv(gen, gen2, gen3)) == 0)
q0 = adv0((jj, 0, 0, 0)); l0 = adv0(q0); k0 = adv0(l0)
Gt = E(Fq)
report("(C9c) pivot of the layer rows = (i/W)^3 (q.u)^4 (3 (E G~)^2 - 2 G~ E E G~) / W, G~ = E F  (34's pivot_calc with E)",
       sp.simplify(piv(q0, l0, k0) - (i/Wt)**3*q0[2]**4*(3*E(Gt)**2 - 2*Gt*E(E(Gt)))/Wt) == 0)

print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
sys.exit(0 if ok else 1)
