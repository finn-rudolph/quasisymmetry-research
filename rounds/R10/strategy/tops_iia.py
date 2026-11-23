# Last updated 2026-11-23 15:53 by the strategy assessor of round 10 (Claude Fable 5.2)
"""First test for the rank-transfer route, (ii-a) first target: M52's chart N (23 rows, no split, no inverse row;
built by swarm/M72/prior/chart72.py --chart N --ratio 1 --json) at one point t0 of a line, mod p.
(1) control: the rows alone are the unit ideal (dim -1); (2) for weight vectors w on the jet unknowns, the dimension
of the common zero set of the w-top forms of the 23 rows (0 = no solution at infinity: the w-Macaulay matrix then
has full column rank in high degree); (3) if a weighting with dimension 0 is found: the Hilbert function of the
homogenised rows, i.e. the degree D at which the Macaulay matrix has full column rank and its number of columns.
usage: tops_iia.py SYS.json t0 SCRATCH WMAX"""
import sys, os, json, subprocess, time, itertools
from fractions import Fraction
from math import gcd
from functools import reduce

S = json.load(open(sys.argv[1])); t0 = int(sys.argv[2]); scr = sys.argv[3]; WMAX = int(sys.argv[4])
P = 2147483647
names = S['vars']
jet = [n for n in names if n != 'zt']
ix = [names.index(n) for n in jet]
polys = []
for p in S['polys']:
    if p['label'] == 'inv':
        continue
    d = {}
    for k, e, c in p['terms']:
        c = Fraction(c)
        v = c.numerator % P * pow(c.denominator, -1, P) * pow(t0, int(k), P) % P
        assert e[names.index('zt')] == 0
        key = tuple(e[i] for i in ix)
        d[key] = (d.get(key, 0) + v) % P
    d = {e: v for e, v in d.items() if v}
    if d:
        polys.append(d)
txt = lambda d, nm=jet: '+'.join('%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(nm, e) if a)) for e, v in d.items())


def sing(name, text, sec=900):
    f = os.path.join(scr, name + '.sing')
    open(f, 'w').write(text + '\nquit;\n')
    t = time.time()
    r = subprocess.run('ulimit -v 3000000; Singular -q < %s' % f, shell=True, capture_output=True, text=True, timeout=sec)
    return r.stdout, time.time() - t


print('chart N at t0 = %d mod %d: jet unknowns %s, %d rows, terms %s' % (t0, P, jet, len(polys), [len(d) for d in polys]))
out, el = sing('ctl', 'ring r = %d, (%s), dp;\nideal I = %s;\nideal G = std(I);\nprint("dim " + string(dim(G)));'
               % (P, ','.join(jet), ',\n'.join(txt(d) for d in polys)))
print('control, the rows alone: %s (%.1f s)' % (out.strip(), el))
ws = [w for w in itertools.product(range(1, WMAX + 1), repeat=len(jet)) if reduce(gcd, w) == 1]
if (2, 4, 1, 1, 2) not in ws:
    ws.append((2, 4, 1, 1, 2))
res = {}
t1 = time.time()
CH = 200
for k in range(0, len(ws), CH):
    body = []
    for w in ws[k:k + CH]:
        deg = lambda e: sum(a * b for a, b in zip(w, e))
        tops = []
        for d in polys:
            D = max(deg(e) for e in d)
            tops.append({e: v for e, v in d.items() if deg(e) == D})
        body.append('ring r = %d, (%s), dp;\nideal T = %s;\nideal G = std(T);\nprint("W %s " + string(dim(G)));\nkill r;'
                    % (P, ','.join(jet), ',\n'.join(txt(t) for t in tops), ','.join(map(str, w))))
    out, el = sing('scan_%d' % k, '\n'.join(body), 3000)
    for line in out.split('\n'):
        if line.startswith('W '):
            _, w, d = line.split()
            res[w] = int(d)
hist = {}
for w, d in res.items():
    hist[d] = hist.get(d, 0) + 1
print('%d primitive weight vectors in {1..%d}^%d (+ M72\'s 2,4,1,1,2), %d answered, %.0f s' % (len(ws), WMAX, len(jet), len(res), time.time() - t1))
print('dimension of the zero set of the top forms -> number of weight vectors:', dict(sorted(hist.items())))
print('M72 weights 2,4,1,1,2:', res.get('2,4,1,1,2'))
best = min(hist)
bw = [w for w, d in res.items() if d == best]
print('smallest dimension %d at %d weight vectors, e.g. %s' % (best, len(bw), bw[:30]))
if best == 0:
    for w in bw[:3]:
        wv = [int(a) for a in w.split(',')]
        deg = lambda e: sum(a * b for a, b in zip(wv, e))
        hom = []
        for d in polys:
            D = max(deg(e) for e in d)
            hom.append({tuple(e) + (D - deg(e),): v for e, v in d.items()})
        nm = jet + ['hh']
        text = ('ring r = %d, (%s), wp(%s,1);\nideal I = %s;\nideal G = std(I);\nprint("hdim " + string(dim(G)));\n'
                'print("hvdim " + string(vdim(G)));\nintvec hv = hilb(G, 2);\nprint("hilb " + string(hv));'
                % (P, ','.join(nm), w, ',\n'.join(txt(d, nm) for d in hom)))
        out, el = sing('hom_%s' % w.replace(',', '_'), text, 1500)
        print('weights %s, homogenised rows: %s (%.1f s)' % (w, out.strip().replace('\n', ' | ')[:1500], el))
