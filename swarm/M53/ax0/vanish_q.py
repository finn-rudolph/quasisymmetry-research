# Last updated 2026-11-19 09:22 by M53
"""For an ax0_q.py export: at a random h = t0 mod p, which unknowns c satisfy 1 in (E, T2 g_M - 1, T c - 1)
(Singular std), and for those the size of Singular's lift (support of a point certificate; time-limited).
usage: vanish_q.py EXPORT.json[.xz] [lift_seconds] [zero=a,b]"""
import sys, os, json, lzma, random
sys.path.insert(0, 'swarm/M53')
from fractions import Fraction
from singrun import run
from cert_line import mod_coef
f = sys.argv[1]; sec = float(sys.argv[2]) if len(sys.argv) > 2 else 60
zero = sys.argv[3].split(',') if len(sys.argv) > 3 and sys.argv[3] else []
E = json.loads(lzma.open(f).read() if f.endswith('.xz') else open(f).read())
names = E['names']; ih = names.index('h')
unk = [n for n in E['active'] if n != 'h' and n not in zero]
P = 2147483629; t0 = random.Random(7).randrange(1, P)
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
base = ',\n'.join(sp(e) for e in E['equations'])
gm = sp(E['gM'])
head = 'ring r = %d, (%s,T2,T), dp; option(redSB);\nideal I = %s,\nT2*(%s)-1;\n' % (P, ','.join(unk), base, gm)
s = head + ''.join('ideal J%d = std(I + ideal(T*%s-1)); print("VAR %s " + string(J%d[1]));\n' % (a, c, c, a) for a, c in enumerate(unk)) + 'quit;\n'
out = 'swarm/M53/runs/ax0/vanish.sing'
open(out, 'w').write(s)
rc, el, peak, why = run(out, out + '.out', 300, 2.5)
res = [l.split() for l in open(out + '.out') if l.startswith('VAR')]
van = [r[1] for r in res if r[2] == '1']
print('vanishing at t0:', van, '; not vanishing:', [r[1] for r in res if r[2] != '1'], '(%.1f s)' % el)
for c in van:
    s = head + 'int t0 = timer; system("--ticks-per-sec", 1000); t0 = timer;\nmatrix L = lift(I + ideal(T*%s-1), ideal(1));\n' % c
    s += 'int i; int tot = 0; for (i = 1; i <= nrows(L); i++) { tot = tot + size(L[i,1]); } print("LIFT " + string(tot) + " ms " + string(timer - t0));\nquit;\n'
    open(out, 'w').write(s)
    rc, el, peak, why = run(out, out + '.out', sec, 2.5)
    l = [x for x in open(out + '.out') if x.startswith('LIFT')]
    print('  %s: %s' % (c, l[0].strip() if l else 'NO ANSWER (%.0f s, %.2f GB, %s)' % (el, peak, why)), flush=True)
