# Last updated 2026-11-23 16:01 by the strategy assessor of round 10 (Claude Fable 5.2)
"""(ii) at s0 = 0, M52's stage-10 core (27 rows in a2v..a6v, s1v, nr2, nr3) at one parameter point mod p:
for weight vectors w, the ideal T_w of the w-top forms of the rows.  Is its zero set the symmetric family
L = {s1v = nr2 = nr3 = 0} and nothing else (set-theoretically: powers of s1v, nr2, nr3 in T_w)?  If so, there is no
solution at infinity outside the closure of L for that weighting.
usage: rel_tops.py P h0 g0 SCRATCH 'tag=w1,...,w8;tag=...'"""
import sys, os, json, subprocess, time
from fractions import Fraction

P = int(sys.argv[1]); h0 = Fraction(sys.argv[2]); g0 = Fraction(sys.argv[3]); scr = sys.argv[4]
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
d = json.load(open(os.path.join(ROOT, 'swarm', 'M52', 'work', 'core_iia_L10_nr2_top_allow.json')))
names = d['names']
hp = h0.numerator % P * pow(h0.denominator, -1, P) % P
gp = g0.numerator % P * pow(g0.denominator, -1, P) % P
ih, ig = names.index('h0'), names.index('g0')
polys, used = [], set()
for terms in d['stage10']['polys']:
    q = {}
    for m, c in terms:
        num, _, den = c.partition('/')
        v = int(num) * pow(int(den) if den else 1, -1, P) % P * pow(hp, m[ih], P) * pow(gp, m[ig], P) % P
        key = tuple(a if i not in (ih, ig) else 0 for i, a in enumerate(m))
        q[key] = (q.get(key, 0) + v) % P
    q = {e: v for e, v in q.items() if v}
    for e in q:
        used.update(i for i, a in enumerate(e) if a)
    polys.append(q)
ix = sorted(used); vs = [names[i] for i in ix]
polys = [{tuple(e[i] for i in ix): v for e, v in q.items()} for q in polys]
txt = lambda q: '+'.join('%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(vs, e) if a)) for e, v in q.items())
print('M52 stage-10 core at (h0, g0) = (%s, %s) mod %d, unknowns %s' % (h0, g0, P, vs))
for item in sys.argv[5].split(';'):
    tag, w = item.split('=')
    wv = [int(a) for a in w.split(',')]
    deg = lambda e: sum(a * b for a, b in zip(wv, e))
    tops, degs = [], []
    for q in polys:
        D = max(deg(e) for e in q)
        degs.append(D)
        tops.append({e: v for e, v in q.items() if deg(e) == D})
    text = ('ring r = %d, (%s), dp;\nideal T = %s;\nideal G = std(T);\nprint("dim " + string(dim(G)) + " mult " + string(mult(G)));\n'
            'ideal L = s1v, nr2, nr3;\nprint("T in L: " + string(size(reduce(G, std(L))) == 0));\n'
            'int n; int k; string s = "";\n'
            'for (k = 1; k <= 3; k++) { for (n = 1; n <= 40; n++) { if (reduce(L[k]^n, G) == 0) { break; } } s = s + string(L[k]) + "^" + string(n) + " "; }\n'
            'print("smallest powers in T (41 = none up to 40): " + s);\nquit;\n'
            % (P, ','.join(vs), ',\n'.join(txt(t) for t in tops)))
    f = os.path.join(scr, 'rel_tops_%s.sing' % tag)
    open(f, 'w').write(text)
    t = time.time()
    try:
        r = subprocess.run('ulimit -v 3000000; Singular -q < %s' % f, shell=True, capture_output=True, text=True, timeout=120)
        out = r.stdout.strip().replace('\n', ' | ')
    except subprocess.TimeoutExpired:
        out = 'TIMEOUT 120 s'
    print('weights %s = %s: row w-degrees %s..%s; %s (%.1f s)' % (tag, w, min(degs), max(degs), out, time.time() - t))
