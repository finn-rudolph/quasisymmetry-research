"""Referee of M61: is M61's line chart AN on g0 = 6 (chart61.py --spec g0=6) the plane chart AN (chart61.py --spec
plane, the cluster input of M61/IIA10W) restricted to g0 = 6? If so, the line's [1] and the plane's [1] are runs on the
same system up to unit factors, and the M84 checker's check over Q of the plane input (swarm/M84/review/
iia10w_inputs_check.txt) covers the line input too.
Own parser for msolve inputs (not qslib); python-flint nmod_mpoly. Per row: substitute g0 = 6 into the plane row,
strip the unit factors h0, 8 h0 + 6 and nr2 (each as often as it divides), make monic; the line rows likewise; compare
the two row lists in order and as sets. The last polynomial of each input is the inverse zt T - 1: T compared up to a
non-zero constant.
Last updated 2026-11-25 07:50 by the referee of M61 (Claude Opus 5.5)
usage: python swarm/M61/review/restrict_g6.py PLANE.ms LINE.ms"""
import hashlib, re, sys
from flint import nmod_mpoly_ctx, Ordering

TERM = re.compile(r'([+-]?)([^+-]+)')


def parse(path):
    txt = open(path).read()
    head, char, body = txt.split('\n', 2)
    names = head.strip().split(',')
    p = int(char.strip())
    out = []
    for s in body.replace('\n', '').replace(' ', '').split(','):
        if not s:
            continue
        d = {}
        for sg, t in TERM.findall(s):
            c, e = 1, [0] * len(names)
            for f in t.split('*'):
                if f[0].isdigit():
                    c *= int(f)
                else:
                    v, _, k = f.partition('^')
                    e[names.index(v)] += int(k) if k else 1
            c = -c if sg == '-' else c
            d[tuple(e)] = (d.get(tuple(e), 0) + c) % p
        out.append({k: v for k, v in d.items() if v})
    return names, p, out, hashlib.sha256(txt.encode()).hexdigest()


pn, p, pp, psha = parse(sys.argv[1])
ln, p2, lp, lsha = parse(sys.argv[2])
assert p == p2, (p, p2)
assert ln == [n for n in pn if n != 'g0'], (pn, ln)
ctx = nmod_mpoly_ctx.get(ln, p, Ordering.degrevlex)
ig = pn.index('g0')


def restrict(d):
    out = {}
    for e, c in d.items():
        k = tuple(x for i, x in enumerate(e) if i != ig)
        out[k] = (out.get(k, 0) + c * pow(6, e[ig], p)) % p
    return ctx.from_dict({k: v for k, v in out.items() if v})


def line(d):
    return ctx.from_dict(d)


g = dict(zip(ln, ctx.gens()))
units = [g['h0'], 8 * g['h0'] + 6, g['nr2']]


def strip(f):
    for u in units:
        while not f.is_zero():
            q, r = divmod(f, u)
            if not r.is_zero():
                break
            f = q
    return f


def monic(f):
    return f * pow(int(f.leading_coefficient()), -1, p)


R = [monic(strip(restrict(d))) for d in pp[:-1]]
L = [monic(strip(line(d))) for d in lp[:-1]]
print('plane %s: %d rows + inverse, variables %s' % (psha[:16], len(pp) - 1, ','.join(pn)))
print('line  %s: %d rows + inverse, variables %s' % (lsha[:16], len(lp) - 1, ','.join(ln)))
same_order = len(R) == len(L) and all(a == b for a, b in zip(R, L))
sR, sL = {str(x) for x in R}, {str(x) for x in L}
print('rows equal in order (after g0 = 6, unit stripping, monic):', same_order)
print('rows equal as sets:', sR == sL, '| only in plane|g0=6:', len(sR - sL), '| only in line:', len(sL - sR))
for i, (a, b) in enumerate(zip(R, L)):
    if a != b:
        print('  row %d differs: %d vs %d terms' % (i, len(a), len(b)))
# the inverse zt T - 1
zt = g['zt']


def T_of(f):
    q, r = divmod(f + 1, zt)
    assert r.is_zero(), 'last polynomial is not zt T - 1'
    return q


Tp, Tl = T_of(restrict(pp[-1])), T_of(line(lp[-1]))
print('inverse: T(plane|g0=6) = const x T(line):', monic(Tp) == monic(Tl), '| terms', len(Tp), len(Tl))
print('RESTRICT', 'OK' if (sR == sL and monic(Tp) == monic(Tl)) else 'FAIL')
