# Last updated 2026-11-19 10:40 by M55 (Claude Opus 5.5)
"""Point-lift sizes for the links of a chain (cost proxy for the first link), at a random h = t0 mod P.
For an ax0_q.py export E (h symbolic; unknowns = E['active'] minus h) and coordinates c (unknowns or target names):
  rab:  lift(I + (T*c - 1), 1)        I = (E_1..E_n, T2*gM - 1)     (Rabinowitsch form, M53's chain links)
  mem:  reduce(c, std(I)) == 0 ?  then lift(I, c)                    (direct ideal membership: c in I)
Reports the number of cofactor terms and the time; Singular under singrun.py (wall clock + RSS guard).
usage: lifts.py EXPORT.json[.xz] c1,c2,... [--zero a,b] [--vars v1,..] [--mode rab,mem] [--seconds 120] [--ord dp] [--seed 7]
--vars: keep only the equations whose unknowns (after --zero) lie in this set (a subsystem; the unknowns = the set)."""
import sys, os, json, lzma, random
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from singrun import run


def opt(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


f = sys.argv[1]
cs = sys.argv[2].split(',')
zero = [z for z in opt('--zero', '').split(',') if z]
modes = opt('--mode', 'rab,mem').split(',')
sec = float(opt('--seconds', '120'))
order = opt('--ord', 'dp')
seed = int(opt('--seed', '7'))
E = json.loads(lzma.open(f).read() if f.endswith('.xz') else open(f).read())
names = E['names']
ih = names.index('h')
unk = [n for n in E['active'] if n != 'h' and n not in zero]
keepv = [v for v in opt('--vars', '').split(',') if v]
P = 2147483629
t0 = random.Random(seed).randrange(1, P)


def mod_coef(c, P):
    return c.numerator % P * pow(c.denominator, -1, P) % P


def sp(terms):
    d = {}
    for e, c in terms.items():
        e = [int(x) for x in e.split(',')]
        if any(e[names.index(z)] for z in zero):
            continue
        mon = '*'.join('%s^%d' % (names[j], k) for j, k in enumerate(e) if k and j != ih)
        v = mod_coef(Fraction(c), P) * pow(t0, e[ih], P) % P
        d[mon] = (d.get(mon, 0) + v) % P
    return '+'.join('%d%s' % (v, '*' + m if m else '') for m, v in d.items() if v) or '0'


def cpoly(c):
    return c if c in unk else sp(E['targets'][c])


def varset(terms):
    vs = set()
    for e in terms:
        ev = [int(x) for x in e.split(',')]
        if any(ev[names.index(z)] for z in zero):
            continue
        vs |= {names[j] for j, k in enumerate(ev) if k and j != ih}
    return vs


eqs = E['equations']
if keepv:
    eqs = [e for e in eqs if varset(e) and varset(e) <= set(keepv)]
    unk = [n for n in unk if n in keepv]
base = ',\n'.join(sp(e) for e in eqs)
gm = sp(E['gM'])
work = os.path.join(HERE, 'work')
os.makedirs(work, exist_ok=True)
print('t0 = %d mod %d; unknowns %s; zero %s; %d equations' % (t0, P, unk, zero, len(eqs)), flush=True)
for c in [x for x in cs if x not in zero]:
    for mode in modes:
        if mode == 'rab':
            head = 'ring r = %d, (%s,T2,T), %s; option(redSB);\nideal I = %s,\nT2*(%s)-1,\nT*(%s)-1;\n' % (
                P, ','.join(unk), order, base, gm, cpoly(c))
            body = 'matrix L = lift(I, ideal(1));\n'
        else:
            head = 'ring r = %d, (%s,T2), %s; option(redSB);\nideal I = %s,\nT2*(%s)-1;\n' % (
                P, ','.join(unk), order, base, gm)
            body = ('ideal G = std(I); poly c = %s; if (reduce(c, G) != 0) { print("NOTMEMBER"); quit; }\n'
                    'matrix L = lift(I, ideal(c));\n' % cpoly(c))
        s = head + 'int t0 = timer; system("--ticks-per-sec", 1000); t0 = timer;\n' + body
        s += ('int i; int tot = 0; int nz = 0; for (i = 1; i <= nrows(L); i++) { tot = tot + size(L[i,1]); '
              'if (L[i,1] != 0) { nz = nz + 1; } }\n'
              'int md = 0; for (i = 1; i <= nrows(L); i++) { if (deg(L[i,1]) > md) { md = deg(L[i,1]); } }\n'
              'print("LIFT terms " + string(tot) + " cofactors " + string(nz) + " maxdeg " + string(md) + " ms " + string(timer - t0));\nquit;\n')
        sf = os.path.join(work, 'lift_%s_%s.sing' % (c, mode))
        open(sf, 'w').write(s)
        rc, el, peak, why = run(sf, sf + '.out', sec, 2.7)
        txt = open(sf + '.out').read()
        l = [x for x in txt.split('\n') if x.startswith('LIFT') or x.startswith('NOTMEMBER')]
        print('  %-5s %s: %s  (%.1f s, %.2f GB%s)' % (c, mode, l[0].strip() if l else 'NO ANSWER',
                                                    el, peak, ', ' + why if why else ''), flush=True)
