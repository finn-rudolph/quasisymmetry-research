"""Referee of M132: does the lane's candidate P* (exact_point.json) satisfy the referee's independently derived
level-<=4 conditions on the helical family (hel_sys.json from nearaxis_helical.py)? EXACT arithmetic in
K1 = Q(sqrt D)(gam), gam^2 = G in Q(sqrt D), both conjugates sqrt(D) -> +-sqrt(D). Real and imaginary parts are
checked separately (valid: K1 has a real embedding, so i is not in K1).
Values: y = gam, w = gam - 2 bet = gam (1 - 2 (gam bet)/gam^2), omG = lFG = 0; hFFF solved from the first condition
that contains it.  Usage: python check_candidate_indep.py hel_sys.json"""
import json, sys
from fractions import Fraction as Fr
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
ex = json.loads((HERE.parent / 'lane' / 'exact_point.json').read_text())
D = ex['D']
S = json.loads(Path(sys.argv[1]).read_text())
VARS = S['vars']


class K0:
    """a + b sqrt(D)"""
    __slots__ = ('a', 'b')

    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    def __add__(s, o):
        o = o if isinstance(o, K0) else K0(o)
        return K0(s.a + o.a, s.b + o.b)

    def __sub__(s, o):
        o = o if isinstance(o, K0) else K0(o)
        return K0(s.a - o.a, s.b - o.b)

    def __mul__(s, o):
        o = o if isinstance(o, K0) else K0(o)
        return K0(s.a * o.a + D * s.b * o.b, s.a * o.b + s.b * o.a)

    def inv(s):
        n = s.a * s.a - D * s.b * s.b
        return K0(s.a / n, -s.b / n)

    def iszero(s):
        return s.a == 0 and s.b == 0

    def __float__(s):
        return float(s.a) + float(s.b) * D ** 0.5


class K1:
    """a + b gam, gam^2 = G"""
    G = None
    __slots__ = ('a', 'b')

    def __init__(self, a, b=None):
        self.a = a if isinstance(a, K0) else K0(a)
        self.b = b if b is not None else K0(0)

    def __add__(s, o):
        return K1(s.a + o.a, s.b + o.b)

    def __sub__(s, o):
        return K1(s.a - o.a, s.b - o.b)

    def __mul__(s, o):
        if not isinstance(o, K1):
            o = K1(o if isinstance(o, K0) else K0(o))
        return K1(s.a * o.a + s.b * o.b * K1.G, s.a * o.b + s.b * o.a)

    def iszero(s):
        return s.a.iszero() and s.b.iszero()


def val(name, emb):
    a, b, _ = ex['coords'][name]
    return K0(Fr(a), emb * Fr(b))


syms = sp.symbols(VARS)


def todict(s):
    P = sp.Poly(sp.sympify(s.replace('^', '**'), locals=dict(zip(VARS, syms))), *syms)
    return list(zip(P.monoms(), [Fr(int(c.p), int(c.q)) for c in P.coeffs()]))


def ev(terms, vals):
    tot = K1(0)
    for m, c in terms:
        t = K1(K0(c))
        for k, e in enumerate(m):
            for _ in range(e):
                t = t * vals[k]
        tot = tot + t
    return tot


eqs = []
for nm, rows in S['conds'].items():
    for k, re, im in rows:
        eqs.append(('%s x^%d re' % (nm, k), todict(re)))
        eqs.append(('%s x^%d im' % (nm, k), todict(im)))
ih = VARS.index('hFFF')
for emb in (1, -1):
    G = val('gam*gam', emb)
    K1.G = G
    gam = K1(K0(0), K0(1))
    GB = val('gam*bet', emb)
    w = gam * (K0(1) - GB * G.inv() * K0(2))
    vals = {'w': w, 'y': gam, 'omG': K1(0), 'lFG': K1(0)}
    for k in ('hF', 'hFF', 'omF', 'lFF', 'lGG'):
        vals[k] = K1(val(k, emb))
    # hFFF: linear; solve from the first equation where it appears
    hsol = None
    for name, terms in eqs:
        lin = [(m, c) for m, c in terms if m[ih] == 1]
        if not lin or any(m[ih] > 1 for m, c in terms):
            continue
        vals0 = [vals.get(v, K1(0)) if v != 'hFFF' else K1(0) for v in VARS]
        r0 = ev(terms, vals0)
        vals1 = list(vals0)
        vals1[ih] = K1(1)
        r1 = ev(terms, vals1) - r0
        if r1.iszero():
            continue
        # hFFF in K1: r0 + hFFF r1 = 0 with r1 = a + b gam: invert in K1
        a, b = r1.a, r1.b
        n = a * a - b * b * G
        inv = K1(a * n.inv(), K0(0) - b * n.inv())
        hsol = K1(K0(0)) - r0 * inv
        print('emb %+d: hFFF solved from %s: %r + %r gam' % (emb, name, float(hsol.a), float(hsol.b)))
        break
    vals['hFFF'] = hsol
    vl = [vals[v] for v in VARS]
    nz = [name for name, terms in eqs if terms and not ev(terms, vl).iszero()]
    print('emb %+d: %d equations (x-coefficients, re and im), nonzero at P*: %d %s' % (emb, len(eqs), len(nz), nz[:6]))
    print('   numerically: gam^2 = %.6g, w/gam = %.10g (51/14 = %.10g)' % (float(G), float(K1(w.a).a) if False else float(w.b), 51 / 14))
