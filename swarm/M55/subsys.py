# Last updated 2026-11-19 11:15 by M55 (Claude Opus 5.5)
"""Which coordinates vanish on the variety of a SUBSYSTEM (the equations whose variables lie in a set S) with the
guard gM != 0, at a random h = t0 mod P (Singular std of I_S + (T2 gM - 1) + (T c - 1) == 1 ?), and the dimension of
I_S + guard.  Exploration for a cheap chain.  usage: subsys.py EXPORT.json [--zero a,b] [--seconds 120] [--seed 7]"""
import sys, os, json, lzma, random
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from singrun import run


def opt(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


f = sys.argv[1]
zero = [z for z in opt('--zero', '').split(',') if z]
sec = float(opt('--seconds', '120'))
seed = int(opt('--seed', '7'))
E = json.loads(lzma.open(f).read() if f.endswith('.xz') else open(f).read())
names = E['names']
ih = names.index('h')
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


def varset(terms):
    vs = set()
    for e in terms:
        ev = [int(x) for x in e.split(',')]
        if any(ev[names.index(z)] for z in zero):
            continue
        vs |= {names[j] for j, k in enumerate(ev) if k and j != ih}
    return vs


eqv = [varset(e) for e in E['equations']]
gv = varset(E['gM'])
import re as _re
order = sorted([v for v in E['active'] if v != 'h' and v not in zero],
               key=lambda v: tuple(int(x) for x in _re.findall(r'\d+', v)))      # by level, then index
seen = set()
for k in range(len(order)):
    S = set(order[:k + 1]) | gv
    idx = [i for i, v in enumerate(eqv) if v and v <= S]
    if not idx or tuple(idx) in seen:
        continue
    seen.add(tuple(idx))
    used = sorted(set().union(*[eqv[i] for i in idx]) | gv, key=order.index)
    head = 'ring r = %d, (%s,T2,T), dp; option(redSB);\nideal I = %s,\nT2*(%s)-1;\n' % (
        P, ','.join(used), ',\n'.join(sp(E['equations'][i]) for i in idx), sp(E['gM']))
    s = head + 'ideal G = std(I); print("DIM " + string(dim(G) - 1) + " (T free)");\n'
    for c in used:
        s += 'if (std(I + ideal(T*%s-1))[1] == 1) { print("VAN %s"); }\n' % (c, c)
    s += 'quit;\n'
    sf = os.path.join(HERE, 'work', 'subsys_%d.sing' % k)
    open(sf, 'w').write(s)
    rc, el, peak, why = run(sf, sf + '.out', sec, 2.7)
    txt = open(sf + '.out').read().split('\n')
    van = [l.split()[1] for l in txt if l.startswith('VAN')]
    dim = [l for l in txt if l.startswith('DIM')]
    print('S = %s: %d eqs; %s; vanishing: %s (%.1f s%s)' % (
        ' '.join(used), len(idx), dim[0] if dim else '?', ' '.join(van) or '-', el, ', ' + why if why else ''), flush=True)
