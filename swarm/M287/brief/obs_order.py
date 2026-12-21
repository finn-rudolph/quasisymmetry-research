"""First test for M287 (brief writer): flux order of 34's slow test `obs`
(Data.obs = Row.obstruction T (block T) J H, ZeroJoinHighSystem.lean / ZeroJoinHighSlow.lean,
transcribed by hand) at a join where H = eps*h, eps standing for xi^j, and A = A0 != 0.
T = d/dl; eps is T-constant (T is tangent to the flux surfaces, so T xi = 0).
Every other coefficient is g0(l) + eps*g1(l). Arithmetic is truncated at eps^2.
Concrete random polynomial coefficients over Q (exact). Checks:
 (1) the eps^0 and eps^1 coefficients of obs vanish;
 (2) the eps^2 coefficient does not change when all g1 are set to zero;
 (3) the eps^2 coefficient vanishes when F = h/J0 is constant (J0 = ci*beta*f at eps^0),
     and not otherwise, so it depends on h only through F' (M181's G);
 (4) with A0 = 0 the same holds (control: 34's case at a join with H = O(xi^j))."""
import random, sys
import sympy as sp
l = sp.Symbol('l')
N = 3  # keep eps^0, eps^1, eps^2

def mul(a, b):
    return [sp.expand(sum(a[i]*b[k-i] for i in range(k+1))) for k in range(N)]
def add(*xs): return [sp.expand(sum(x[k] for x in xs)) for k in range(N)]
def neg(a): return [-x for x in a]
def T(a): return [sp.diff(x, l) for x in a]
def const(c): return [sp.sympify(c), 0, 0]
def M(*xs):
    out = const(1)
    for x in xs: out = mul(out, x)
    return out

names = ['c','ci','delta','B','kappa','m','alpha','beta','f','py','pd','pu','bar','jy','jd','ju','ly','ld','lu']
def rpoly(rng): return sum(sp.Rational(rng.randint(-5, 5), rng.randint(1, 4))*l**i for i in range(4)) + 7

def obs(g, H, A):
    gam = M(A, H, g['c'])
    J = M(g['ci'], g['beta'], g['f'])
    V1 = add(M(g['B'], g['ju']), M(g['pd'], g['f']), neg(g['m']))
    C = add(M(g['B'], g['jd']), neg(T(M(g['c'], g['B']))), M(g['pu'], g['c'], g['B']))
    I = M(g['delta'], g['B'])
    Dl = add(M(g['beta'], J), neg(M(gam, gam, g['B'])))
    dd = M(gam, A, H); du = neg(M(g['beta'], A, H))
    blk = dict(d=Dl, a=add(M(C, dd), M(V1, du), M(g['pu'], Dl)),
               b=M(A, add(M(V1, g['c'], g['B'], dd), M(C, g['f'], du), M(add(V1, neg(g['m'])), Dl))),
               i=M(I, Dl), t=M(g['pu'], Dl), m=neg(M(A, g['m'], Dl)))
    def nxt(q):
        s, w, u, r = q
        return (add(M(blk['d'], T(s)), M(s, blk['a']), M(w, blk['b'])),
                add(M(blk['d'], T(w)), M(w, blk['t'])),
                add(M(blk['d'], T(u)), M(s, blk['i']), M(r, blk['m'])),
                add(M(blk['d'], T(r)), M(w, blk['i'])))
    z = const(0)
    q = nxt((J, H, z, z)); L = nxt(q); k = nxt(L)
    left = lambda q, l_: add(M(q[2], add(M(J, l_[1]), neg(M(H, l_[0])))),
                             neg(M(l_[2], add(M(J, q[1]), neg(M(H, q[0]))))))
    right = lambda q, l_: M(J, add(M(q[2], l_[3]), neg(M(l_[2], q[3]))))
    return add(M(left(q, L), right(q, k)), neg(M(right(q, L), left(q, k)))), J

ok = True
for A0 in [sp.Rational(3, 2), sp.Integer(0)]:
    for seed in [1, 2]:
        rng = random.Random(seed)
        g0 = {n: rpoly(rng) for n in names}
        g1 = {n: rpoly(rng) for n in names}
        hfun = rpoly(rng)
        A = const(A0)
        gfull = {n: [g0[n], g1[n], 0] for n in names}
        gzero = {n: [g0[n], 0, 0] for n in names}
        o_full, J = obs(gfull, [0, hfun, 0], A)
        o_zero, _ = obs(gzero, [0, hfun, 0], A)
        J0 = J[0]
        o_cF, _ = obs(gzero, [0, sp.expand(sp.Rational(5, 3)*J0), 0], A)
        r1 = (o_full[0] == 0 and o_full[1] == 0)
        r2 = sp.expand(o_full[2] - o_zero[2]) == 0
        r3a = sp.expand(o_cF[2]) == 0
        r3b = sp.expand(o_zero[2]) != 0
        print(f'A0={A0} seed={seed}: (1) eps^0,eps^1 vanish: {r1}; (2) eps^2 independent of g1: {r2}; '
              f'(3) zero for constant F: {r3a}, nonzero here: {r3b}; deg_l(eps^2 coeff) = {sp.degree(o_zero[2], l)}')
        sys.stdout.flush()
        ok = ok and r1 and r2 and r3a and r3b
print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
