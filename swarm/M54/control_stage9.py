# Last updated 2026-11-19 10:38 by M54
"""Positive control for the gcd test (K64 style): the same pipeline on the STAGE-9 line system, where the statement is
known to FAIL at finitely many h0 (M31's referee, swarm/ORCH/referee_round3.md l. 1849-1853: with s1 h0 inverted the
stage-9 ideal is in shape position mod p, h0 a root of an even polynomial of degree 248).

1. M31's stage-9 line dump swarm/M31/cert/iib_A_L9.json (= the stage <= 9 part of the stage-10 dump), the eliminations of
   reduce_ld.py (M31's SLP class, guards h0, s1v; variables absent at stage 9 skipped), the remaining polynomials +
   tt*s1v - 1 as a line system (t = h0): work/ctl9/st9.json.
2. Support (Singular lift at a random t0 mod 2147483629), two column orders, D mod P = 2147483629 by the series route.
3. The eliminant e(h0) of (polys, tt*s1v - 1) mod P by Singular (eliminate a2v, nr3, s1v, tt; written here).
Expected (the pipeline sees genuine exceptional values): e has positive degree (about 248), e | D_1 and e | D_2 mod P,
so gcd(D_1, D_2) mod P is NOT a power of t.
usage: control_stage9.py [N]      (repository root, under swarm/sw run)"""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
sys.path.insert(0, HERE)
os.chdir(ROOT)
from fractions import Fraction
from iib_cert import SLP, linear_elim
import cert_line as cl
from singrun import run as singrun
from flint import nmod_poly

N = int(sys.argv[1]) if len(sys.argv) > 1 else 900
W = os.path.join(HERE, 'work', 'ctl9')
os.makedirs(W, exist_ok=True)
t0 = time.time()
S = SLP(os.path.join(ROOT, 'swarm', 'M31', 'cert', 'iib_A_L9.json'), ['h0', 's1v'], extra_names=['tt'])
order = ['s2v', 'ni3', 's3v', 'ni4', 'nr4', 's4v', 'ni5', 'nr5', 's5v', 'ni6', 'nr6', 's6v', 'ni7', 'nr7']
active, pivots = linear_elim(S, list(range(S.nraw)), [v for v in order if v in S.ix], verbose=False)
act2, piv2 = linear_elim(S, active, [v for v in ['a3v', 'a4v', 'a5v', 'a6v'] if v in S.ix], pars=('h0', 's1v'),
                         verbose=False)
left = [S.el[k] for k in act2]
used = sorted({S.names[i] for f in left for i, d in enumerate(f.degrees()) if d})
print('stage 9: %d raw; eliminated %s; %d polynomials left, terms %s, variables %s' % (
    S.nraw, [v for v, k in pivots + piv2], len(left), [len(f) for f in left], used))
jet = [v for v in used if v != 'h0'] + ['tt']
polys = []
for f in left:
    d = {}
    for mon, c in f.to_dict().items():
        e = dict(zip(S.names, [int(x) for x in mon]))
        key = (e['h0'], tuple(e[v] for v in jet[:-1]) + (0,))
        d[key] = d.get(key, 0) + Fraction(int(c.p), int(c.q))
    polys.append({k: v for k, v in d.items() if v})
polys.append({(0, (0,) * (len(jet) - 2) + (1, 1)): Fraction(1), (0, (0,) * len(jet)): Fraction(-1)})
assert jet[-2] == 's1v'
sysf = os.path.join(W, 'st9.json')
cl.write_system(sysf, 't', jet, polys, ['G%d' % i for i in range(len(left))] + ['tt*s1v-1'],
                dict(control='stage-9 line system (M31 cert/iib_A_L9.json), target s1'))
supp = os.path.join(W, 'st9.supp.json')
cl.support(sysf, supp)
P = cl.PRIMES[1]
Ds = {}
for o in ('degasc_rev', 'rev'):
    st = os.path.join(W, 'st9.%s.struct.json' % o)
    cl.struct(sysf, supp, st, o)
    pre = os.path.join(W, o)
    fn = '%s_%d.npz' % (pre, P)
    if os.path.exists(fn):
        os.remove(fn)
    cl.series(sysf, st, pre, 1, 2, N)
    Pp, Dc, Cm, degs = cl.per_prime(fn, 12)
    os.remove(fn)
    Ds[o] = nmod_poly(Dc, P)
    print('order %-10s: deg D mod P = %d' % (o, Ds[o].degree()), flush=True)
# eliminant mod P (Singular, text written here)
names = S.names
def sp(f):
    terms = []
    for mon, c in f.to_dict().items():
        cm = int(c.p) % P * pow(int(c.q), -1, P) % P
        m = '*'.join('%s^%d' % (n, int(e)) for n, e in zip(names, mon) if int(e))
        terms.append('%d%s' % (cm, '*' + m if m else ''))
    return '+'.join(terms)
ring = [v for v in jet] + ['h0']
scr = ['ring r = %d, (%s), dp;' % (P, ','.join(ring)), 'option(redSB);',
       'ideal I = %s,\ntt*s1v-1;' % ',\n'.join(sp(f) for f in left),
       'ideal E = eliminate(I, %s);' % '*'.join(jet),
       'int i; for (i = 1; i <= ncols(E); i++) { print("ELIM " + string(E[i])); }', 'print("END");', 'quit;']
open(os.path.join(W, 'elim.sing'), 'w').write('\n'.join(scr) + '\n')
rc, el, peak, why = singrun(os.path.join(W, 'elim.sing'), os.path.join(W, 'elim.out'), 1200, 2.8)
txt = open(os.path.join(W, 'elim.out')).read().split('\n')
els = [l[5:] for l in txt if l.startswith('ELIM ')]
print('Singular eliminate: rc %s, %.1f s, peak %.2f GB%s; %d generators' % (rc, el, peak, ' KILLED ' + why if why else '',
                                                                            len(els)))
assert 'END' in txt and len(els) == 1, txt[:5]
e = {}
for term in els[0].replace('-', '+-').split('+'):
    if not term:
        continue
    parts = term.split('*')
    c = int(parts[0]) if parts[0].lstrip('-').isdigit() else (-1 if parts[0].startswith('-') else 1)
    k = 0
    for q in parts:
        q = q.lstrip('-')
        if q.startswith('h0'):
            k = int(q.split('^')[1]) if '^' in q else 1
    e[k] = (e.get(k, 0) + c) % P
E = nmod_poly([e.get(k, 0) for k in range(max(e) + 1)], P)
tp = 0
while E.coeffs()[tp] == 0:
    tp += 1
E = nmod_poly(E.coeffs()[tp:], P)
print('eliminant mod P: degree %d (t-power %d removed), even: %s, factor degrees %s' % (
    E.degree(), tp, all(c == 0 for c in E.coeffs()[1::2]), sorted([f.degree() for f, m in E.factor()[1]], reverse=True)[:8]))
G = Ds['degasc_rev'].gcd(Ds['rev'])
while G.degree() > 0 and G.coeffs()[0] == 0:
    G = nmod_poly(G.coeffs()[1:], P)
Er = E
for f, m in E.factor()[1]:
    pass
div = [(Ds[o] % E).is_zero() for o in Ds]
print('E | D_degasc_rev: %s, E | D_rev: %s; gcd(D_1, D_2) without t: degree %d; E | gcd: %s' % (
    div[0], div[1], G.degree(), (G % E).is_zero()))
ok = E.degree() > 0 and all(div) and (G % E).is_zero()
print('RESULT: positive control %s (the pipeline\'s gcd test sees the %d exceptional values of the stage-9 system) '
      '(%.1fs)' % ('PASSED' if ok else 'FAILED', E.degree(), time.time() - t0))
