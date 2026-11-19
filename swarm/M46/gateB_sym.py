"""M46 Gate B for ALL points of the drop plane h0 = s0 (exact, symbolic in h = h0, g = g0).
p = (h, g, h + d); chart nr2 = 1; S1 = (4 + d Y1)/h, S2 = (8 + d Y2)/h^3, N3 = (4/3 + d Y3)/h^2, I2 = (-2 + d Y4)/h
(so Y here = h^w times the Y of gateB.py), sigma = d^2 s.  For the five stage-9 rows, multiplied by powers of h,
Psi_j = d a_j(Y) + d^2 b_j(s, Y) + O(d^3).  Claim: the branch
   s* = (9g - 4h)/(24 g h^4),  Y* = ( -(5g + 16h)/(3gh), -(34g + 32h)/(3gh), -11/(9h), (5g + 32h)/(6gh) )
solves the leading system for all (h, g): a_j(Y*) = 0 and b(s*, Y*) lies in the column space of the linear level
(rank 1), i.e. all 2 x 2 minors of [v | b(s*, Y*)] vanish (v = a non-zero column of the matrix of a).
Then (with simplicity of the zero, checked at 11 points by gateB.py) sigma = s* d^2 + O(d^3) on the whole plane."""
import time
import sympy as sp
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from m46lib import load_core, chart_nr2

ctx = fmpq_mpoly_ctx.get(('h', 'g', 'd', 's', 'Y1', 'Y2', 'Y3', 'Y4'), Ordering.lex)
H, G, D, Sg, Y1, Y2, Y3, Y4 = ctx.gens()


def const(a, b=1):
    return ctx.from_dict({(0,) * 8: fmpq(a, b)})


W = (1, 3, 2, 1)                                     # h-weights of S1, S2, N3, I2
num = [const(4) + D * Y1, const(8) + D * Y2, const(4, 3) + D * Y3, const(-2) + D * Y4]
s0 = H + D
sig = D * D * Sg
F = load_core()
t0 = time.time()
h, g, s, y1, y2, y3, y4 = sp.symbols('h g s Y1 Y2 Y3 Y4')
SY = (h, g, None, s, y1, y2, y3, y4)
A, Bq = [], []
for j in range(5):
    ch = chart_nr2(F[j])
    E = max(W[0] * e1 + W[1] * e2 + W[2] * e4 + W[3] * e5 for (k, e1, e2, e4, e5) in ch)
    pw = {}

    def P(f, k, key):
        if (key, k) not in pw:
            pw[(key, k)] = f ** k if k else const(1)
        return pw[(key, k)]
    tot = ctx.from_dict({})
    for (k, e1, e2, e4, e5), cp in ch.items():
        if k > 1:
            continue                                  # sigma^k = d^(2k) s^k: only k <= 1 reaches d^2
        c = ctx.from_dict({})
        for (a, b, cc), v in cp.items():
            c = c + const(v) * P(H, a, 'h') * P(G, b, 'g') * P(s0, cc, 's0')
        wt = W[0] * e1 + W[1] * e2 + W[2] * e4 + W[3] * e5
        tot = tot + c * P(H, E - wt, 'h') * P(sig, k, 'sig') * P(num[0], e1, 0) * P(num[1], e2, 1) * P(num[2], e4, 2) * P(num[3], e5, 3)
    dd = tot.to_dict()
    assert min(m[2] for m in dd) >= 1, 'row %d does not vanish at z5 for all (h, g)' % j
    co = {1: 0, 2: 0}
    for m, c in dd.items():
        if m[2] in co:
            term = sp.Rational(int(c.p), int(c.q))
            for sym, e in zip(SY, m):
                if sym is not None and e:
                    term *= sym ** e
            co[m[2]] += term
    A.append(sp.expand(co[1]))
    Bq.append(sp.expand(co[2]))
    print('row %d expanded  %.1fs' % (j, time.time() - t0), flush=True)
star = {s: (9 * g - 4 * h) / (24 * g * h**4), y1: -(5 * g + 16 * h) / (3 * g * h), y2: -(34 * g + 32 * h) / (3 * g * h),
        y3: -sp.Rational(11, 9) / h, y4: (5 * g + 32 * h) / (6 * g * h)}
lin = sp.Matrix([[sp.diff(a, v) for v in (y1, y2, y3, y4)] for a in A])
print('linear level: rank over Q(h, g) =', lin.rank())
a_star = [sp.simplify(a.subs(star)) for a in A]
print('a_j(Y*) =', a_star)
b_star = [sp.factor(sp.together(b.subs(star))) for b in Bq]
col = None
for k in range(4):
    if any(sp.simplify(lin[i, k]) != 0 for i in range(5)):
        col = k
        break
v = [lin[i, col] for i in range(5)]
minors = [sp.simplify(v[i] * b_star[j] - v[j] * b_star[i]) for i in range(5) for j in range(i + 1, 5)]
print('2 x 2 minors of [v | b(s*, Y*)]:', minors)
print('GATE B FOR ALL (h0, g0):', all(x == 0 for x in a_star) and all(x == 0 for x in minors), '%.1fs' % (time.time() - t0))
# negative control: a wrong coefficient must fail
bad = dict(star)
bad[s] = (9 * g - 5 * h) / (24 * g * h**4)
b_bad = [sp.together(b.subs(bad)) for b in Bq]
print('negative control (s* changed): all minors zero?', all(sp.simplify(v[i] * b_bad[j] - v[j] * b_bad[i]) == 0 for i in range(5) for j in range(i + 1, 5)))
