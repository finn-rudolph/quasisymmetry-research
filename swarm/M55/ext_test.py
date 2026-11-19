# Last updated 2026-11-19 11:20 by M55 (Claude Opus 5.5)
"""Test a factor f(h) of D mod P at its roots in an extension field: Singular ring (P, a) with minpoly f(a), h = a;
is the coordinate c in the radical of (E, T2 gM - 1) there?  (std(I + T c - 1) == 1)  For the subsystem of a line
file (its rows) and for the full export.  usage: ext_test.py EXPORT LINE.json P c0,c1,...(f coefficients, deg 0 up)"""
import sys, os, json, lzma
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction
from singrun import run
E = json.loads(lzma.open(sys.argv[1]).read() if sys.argv[1].endswith('.xz') else open(sys.argv[1]).read())
L = json.load(open(sys.argv[2]))
P = int(sys.argv[3])
f = [int(x) for x in sys.argv[4].split(',')]
names = E['names']
ih = names.index('h')
c = L['source']['target']


def mc(x):
    x = Fraction(x)
    return x.numerator % P * pow(x.denominator, -1, P) % P


def sp_export(terms, unk):
    out = []
    for e, co in terms.items():
        e = [int(x) for x in e.split(',')]
        mon = ['a^%d' % e[ih]] if e[ih] else []
        mon += ['%s^%d' % (names[j], k) for j, k in enumerate(e) if k and j != ih]
        v = mc(co)
        if v:
            out.append('%d%s' % (v, ('*' + '*'.join(mon)) if mon else ''))
    return '+'.join(out) or '0'


def sp_line(p, jet):
    out = []
    for k, e, co in p['terms']:
        mon = ['a^%d' % k] if k else []
        mon += ['%s^%d' % (n, a) for n, a in zip(jet, e) if a]
        v = mc(co)
        if v:
            out.append('%d%s' % (v, ('*' + '*'.join(mon)) if mon else ''))
    return '+'.join(out) or '0'


minpoly = '+'.join('%d*a^%d' % (x % P, k) for k, x in enumerate(f) if x % P)
unk = [n for n in E['active'] if n != 'h']
for label, ring_vars, polys in [
        ('line file %s' % os.path.basename(sys.argv[2]), L['vars'], [sp_line(p, L['vars']) for p in L['polys']]),
        ('full export', unk + ['T2'], [sp_export(t, unk) for t in E['equations']] + ['T2*(%s)-1' % sp_export(E['gM'], unk)])]:
    s = 'ring r = (%d, a), (%s,T), dp; minpoly = %s; option(redSB);\n' % (P, ','.join(ring_vars), minpoly)
    s += 'ideal I = %s;\n' % ',\n'.join(polys)
    s += 'ideal J = std(I + ideal(T*%s-1)); print("UNIT " + string(J[1] == 1) + " size " + string(size(J)));\nquit;\n' % c
    sf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'work', 'ext_test.sing')
    open(sf, 'w').write(s)
    rc, el, peak, why = run(sf, sf + '.out', 900, 2.5)
    txt = open(sf + '.out').read()
    print('%s at the roots of f mod %d: %s (%.1f s, %.2f GB%s)' % (label, P, [l for l in txt.split('\n') if l.startswith('UNIT') or l.startswith('?')][:3], el, peak, ', ' + why if why else ''), flush=True)
