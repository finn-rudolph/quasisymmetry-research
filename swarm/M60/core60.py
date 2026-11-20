"""M60: mod-p core of the raw (AX)(i) conditions on a parameter line or plane.

usage: core60.py RAW.json p "h0expr" "g0expr" "s0expr" OUT.pkl [--order lin|m43] [--stages 9,10,11]
  RAW.json : dump of exp60.py (qexp format) with h0, g0, s0 symbolic (or some of them fixed)
  exprs    : polynomials over Q in the new parameters t, u, v (e.g. "3", "t", "u", "3+5*t", "t*u"); a name that is fixed
             in RAW must be given as '-'
  --order lin : qslib lin_elim (greedy: numeric pivots first, then shortest parameter pivot)
  --order m43 : CORE10's order (M43): a6v ni6 nr6 a5v ni5 nr5 a4v ni4 nr4 s4v a3v ni3 s3v a2v, then per stage
                w >= 10: a(w-3)v ni(w-3) nr(w-3) s(w-5)v; every pivot must be a polynomial in the parameters only;
                then greedy lin_elim for anything left that is linear with a parameter pivot (s1v s2v nr2 nr3 ni2 kept)
  --stages : keep only the raw conditions of these stages (default: all)
Pivots are recorded; their irreducible factors are guards (divided out of the substituted polynomials, as lin_elim).
Writes a pickle {p, names, params, polys (dicts exp->int), guards (dicts), pivots, meta}.
"""
import sys, os, time, pickle, argparse
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M31'))
import qexp
import sympy
from flint import nmod_mpoly_ctx

ap = argparse.ArgumentParser()
ap.add_argument('raw'); ap.add_argument('p', type=int)
ap.add_argument('h0'); ap.add_argument('g0'); ap.add_argument('s0'); ap.add_argument('out')
ap.add_argument('--order', default='lin'); ap.add_argument('--stages', default='')
A = ap.parse_args()
p = A.p
t0 = time.time()
ctxq, names, conds, meta = qexp.load(A.raw)
if A.stages:
    keep = set(int(x) for x in A.stages.split(','))
    conds = [c for c in conds if c[0] in keep]
print('raw: %d conditions in %d names (%.1fs)' % (len(conds), len(names), time.time() - t0), flush=True)
pars_new = [q for q in ('t', 'u', 'v') if any(q in e for e in (A.h0, A.g0, A.s0) if e != '-')]
unk = [n for n in names if n not in ('h0', 'g0', 's0')]
N2 = unk + pars_new
C2 = nmod_mpoly_ctx.get(N2, p, 'degrevlex')
g2 = dict(zip(N2, C2.gens()))
syms = {q: sympy.Symbol(q) for q in pars_new}


def to_c2(expr):
    P = sympy.Poly(sympy.sympify(expr, locals=syms), *[syms[q] for q in pars_new]) if pars_new else None
    if P is None:
        c = sympy.Rational(sympy.sympify(expr))
        return C2.constant(int(c.p) * pow(int(c.q), -1, p) % p)
    acc = C2.from_dict({})
    for mon, c in P.terms():
        c = sympy.Rational(c)
        term = C2.constant(int(c.p) * pow(int(c.q), -1, p) % p)
        for q, e in zip(pars_new, mon):
            term = term * g2[q] ** e
        acc += term
    return acc


img = []
for n in names:
    if n in ('h0', 'g0', 's0'):
        e = getattr(A, n)
        assert e != '-', 'parameter %s is symbolic in RAW: give an expression' % n
        img.append(to_c2(e))
    else:
        img.append(g2[n])
Cq = nmod_mpoly_ctx.get(names, p, 'degrevlex')


def red(f):
    d = {}
    for m, c in zip(f.monoms(), f.coeffs()):
        v = int(c.p) * pow(int(c.q), -1, p) % p
        if v:
            d[tuple(m)] = v
    return Cq.from_dict(d)


pset = set(pars_new)
pivots = []
guards = []
stages_of = [st for st, lab, f in conds]
polys = [(st, red(f).compose(*img, ctx=C2)) for st, lab, f in conds]
polys = [(st, g) for st, g in polys if not g.is_zero()]


def is_par(c):
    return (not c.is_zero()) and all(N2[i] in pset for i, dg in enumerate(c.degrees()) if dg)


def subst(polys, fid, i, c, f):
    """eliminate variable i using f = c*v + g (c a parameter polynomial), as qslib lin_elim does"""
    zero = C2.from_dict({})
    gens = list(C2.gens())
    mg = -(f - c * gens[i])
    if c.total_degree() > 0:
        for q, _e in c.factor()[1]:
            if all(str(q) != str(g_) for g_ in guards):
                guards.append(q)
    img0 = list(gens); img0[i] = zero
    new = []
    for k_, (st, h_) in enumerate(polys):
        if k_ == fid:
            continue
        d = h_.degrees()[i]
        if d == 0:
            new.append((st, h_)); continue
        acc, cur, fact = zero, h_, 1
        for k in range(d + 1):
            hk = cur.compose(*img0, ctx=C2) * pow(fact, -1, p)
            if not hk.is_zero():
                acc = acc + hk * mg ** k * c ** (d - k)
            cur = cur.derivative(i); fact *= (k + 1)
        for q in guards:
            while not acc.is_zero():
                quo, rem = divmod(acc, q)
                if not rem.is_zero():
                    break
                acc = quo
        if not acc.is_zero():
            new.append((st, acc))
    return new


def best_pivot(polys, i, numeric_first):
    best = None
    for k_, (st, f) in enumerate(polys):
        if f.degrees()[i] != 1:
            continue
        c = f.derivative(i)
        if not is_par(c):
            continue
        key = ((0 if c.total_degree() == 0 else 1) if numeric_first else 0, st, len(c), len(f))
        if best is None or key < best[0]:
            best = (key, k_, f, c)
    return best


def eliminate(polys, v):
    i = N2.index(v)
    b = best_pivot(polys, i, numeric_first=False)
    if b is None:
        return polys, False
    _, k_, f, c = b
    polys = subst(polys, k_, i, c, f)
    pivots.append((v, str(c), b[0][1]))
    return polys, True


protect = set()
if A.order == 'm43':
    order = 'a6v ni6 nr6 a5v ni5 nr5 a4v ni4 nr4 s4v a3v ni3 s3v a2v'.split()
    L = meta.get('L', 11)
    for w in range(10, L + 1):
        order += ['a%dv' % (w - 3), 'ni%d' % (w - 3), 'nr%d' % (w - 3), 's%dv' % (w - 5)]
    for v in order:
        if v not in N2:
            continue
        polys, ok = eliminate(polys, v)
        print('  %s %s, %d polys (%.1fs)' % ('eliminated' if ok else 'NO PIVOT for', v, len(polys), time.time() - t0), flush=True)
    protect = {'s1v', 's2v', 'nr2', 'nr3', 'ni2'}
# greedy pass (qslib lin_elim's rule: numeric pivots first, then shortest parameter pivot), stage labels kept
while True:
    best = None
    for k_, (st, f) in enumerate(polys):
        for i, dgi in enumerate(f.degrees()):
            if dgi != 1 or N2[i] in pset or N2[i] in protect:
                continue
            c = f.derivative(i)
            if not is_par(c):
                continue
            key = (0 if c.total_degree() == 0 else 1, len(c), len(f))
            if best is None or key < best[0]:
                best = (key, k_, f, i, c, st)
    if best is None:
        break
    _, k_, f, i, c, st = best
    polys = subst(polys, k_, i, c, f)
    pivots.append((N2[i], str(c), st))
red_stage = [st for st, f in polys]
red_polys = [f for st, f in polys]
vs = [n for i, n in enumerate(N2) if any(f.degrees()[i] for f in red_polys)]
unk_left = [n for n in vs if n not in pset]
print('core: %d polys in %s + %s; tdeg %s; terms %s; guards %s; pivots %s (%.1fs)' % (
    len(red_polys), unk_left, pars_new, [f.total_degree() for f in red_polys], [len(f) for f in red_polys],
    [str(g) for g in guards], [(v, st) for v, c, st in pivots], time.time() - t0), flush=True)
outn = unk_left + pars_new
ix = [N2.index(n) for n in outn]


def todict(f):
    return {tuple(m[i] for i in ix): int(c) for m, c in zip(f.monoms(), f.coeffs())}


assert all(all(m[i] == 0 for i in range(len(N2)) if i not in ix) for f in red_polys for m in f.monoms())
out = dict(p=p, names=outn, params=pars_new, polys=[todict(f) for f in red_polys],
           guards=[todict(g) for g in guards], guard_str=[str(g) for g in guards], pivots=pivots, stages=red_stage,
           meta=dict(raw=os.path.basename(A.raw), L=meta.get('L'), exprs=(A.h0, A.g0, A.s0), order=A.order,
                     stages=A.stages))
pickle.dump(out, open(A.out, 'wb'))
print('WROTE', A.out, flush=True)
