# Last updated 2026-11-23 15:56 by the strategy assessor of round 10 (Claude Fable 5.2)
"""(ii) at s0 = 0, M52's symbolic stage-10 core (27 rows, guards g0, h0, 8h0 + g0 only; nr2 protected) at one
parameter point mod p, WITHOUT ratio coordinates and without inverting nr2:
(1) the ideal of the 27 rows: its Groebner basis, dimension, and whether it equals the linear ideal of the symmetric
    jets (s1v, nr2, nr3);
(2) for a weight vector w: the rows homogenised with a variable hh of weight 1; is the saturation of that ideal
    the linear ideal (no other projective solution), and from which degree on do the two Hilbert functions agree?
    If they agree from degree D0 on, the w-Macaulay matrix of the rows has rank N_L(D) (the number of monomials of
    degree <= D divisible by s1v, nr2 or nr3) for D >= D0: a pure rank criterion for all of (ii) at the point,
    which transfers from a reduction mod p to characteristic 0 (STRATEGY_i.md).
usage: rel_iia.py P h0 g0 SCRATCH [stage]"""
import sys, os, json, subprocess, time
from fractions import Fraction

P = int(sys.argv[1]); h0 = Fraction(sys.argv[2]); g0 = Fraction(sys.argv[3]); scr = sys.argv[4]
stage = sys.argv[5] if len(sys.argv) > 5 else 'stage10'
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
d = json.load(open(os.path.join(ROOT, 'swarm', 'M52', 'work', 'core_iia_L10_nr2_top_allow.json')))
names = d['names']
hp = h0.numerator % P * pow(h0.denominator, -1, P) % P
gp = g0.numerator % P * pow(g0.denominator, -1, P) % P
ih, ig = names.index('h0'), names.index('g0')
polys = []
used = set()
for terms in d[stage]['polys']:
    q = {}
    for m, c in terms:
        num, _, den = c.partition('/')
        v = int(num) * pow(int(den) if den else 1, -1, P) % P
        v = v * pow(hp, m[ih], P) * pow(gp, m[ig], P) % P
        key = tuple(a if i not in (ih, ig) else 0 for i, a in enumerate(m))
        q[key] = (q.get(key, 0) + v) % P
    q = {e: v for e, v in q.items() if v}
    for e in q:
        used.update(i for i, a in enumerate(e) if a)
    polys.append(q)
vs = [names[i] for i in sorted(used)]
ix = sorted(used)
polys = [{tuple(e[i] for i in ix): v for e, v in q.items()} for q in polys]
print('M52 core, %s, at (h0, g0) = (%s, %s) mod %d: %d rows in %s; terms %s' % (stage, h0, g0, P, len(polys), vs, [len(q) for q in polys]))
txt = lambda q, nm: '+'.join('%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(nm, e) if a)) for e, v in q.items())


def sing(name, text, sec=1200):
    f = os.path.join(scr, name + '.sing')
    open(f, 'w').write(text + '\nquit;\n')
    t = time.time()
    try:
        r = subprocess.run('ulimit -v 3000000; Singular -q < %s' % f, shell=True, capture_output=True, text=True, timeout=sec)
        return r.stdout.strip(), time.time() - t
    except subprocess.TimeoutExpired:
        return 'TIMEOUT', time.time() - t


out, el = sing('rel_affine', 'ring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\nideal G = std(I);\n'
               'print("dim " + string(dim(G)) + " mult " + string(mult(G)));\nprint("size " + string(size(G)));\n'
               'int i; for (i = 1; i <= size(G); i++) { if (size(G[i]) <= 4) { print("gen " + string(G[i])); } }\n'
               'ideal L = s1v, nr2, nr3;\nprint("I in L: " + string(size(reduce(G, std(L))) == 0));\n'
               'print("L in I: " + string(size(reduce(L, G)) == 0));'
               % (P, ','.join(vs), ',\n'.join(txt(q, vs) for q in polys)))
print('affine ideal of the rows (%.1f s):\n  %s' % (el, out.replace('\n', '\n  ')))
WS = [w.split('=') for w in os.environ.get('WLIST', '').split(';') if w]
for tag, w in WS:
    wv = [int(a) for a in w.split(',')]
    assert len(wv) == len(vs)
    deg = lambda e: sum(a * b for a, b in zip(wv, e))
    hom = []
    for q in polys:
        D = max(deg(e) for e in q)
        hom.append({tuple(e) + (D - deg(e),): v for e, v in q.items()})
    nm = vs + ['hh']
    text = ('LIB "elim.lib";\nring r = %d, (%s), wp(%s,1);\nideal I = %s;\nideal G = std(I);\n'
            'print("hdim " + string(dim(G)) + " mult " + string(mult(G)));\n'
            'ideal L = s1v, nr2, nr3;\nideal GL = std(L);\n'
            'intvec ww = %s,1;\nintvec h1 = hilb(G, 1, ww);\nintvec h2 = hilb(GL, 1, ww);\n'
            'print("numdeg I^h " + string(size(h1) - 2) + ", L " + string(size(h2) - 2));\n'
            'ideal T = subst(I, hh, 0);\nideal GT = std(T);\nprint("tops dim " + string(dim(GT)) + " mult " + string(mult(GT)));\n'
            'print("tops in L: " + string(size(reduce(GT, GL)) == 0));\n'
            'ideal S = sat(G, maxideal(1))[1];\nprint("sat equals L: " + string(size(reduce(S, GL)) == 0 and size(reduce(L, std(S))) == 0));\n'
            'print("sat degree " + string(sat(G, maxideal(1))[2]));'
            % (P, ','.join(nm), w, ',\n'.join(txt(q, nm) for q in hom), w))
    out, el = sing('rel_hom_' + tag, text)
    print('weights %s = %s on %s (%.1f s):\n  %s' % (tag, w, vs, el, out.replace('\n', '\n  ')[:1500]))
