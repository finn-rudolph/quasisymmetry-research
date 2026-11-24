# Last updated 2026-11-23 19:02 by M83 (Claude Fable 5.2)
"""M83: the weighted-homogeneous order-k boundary ideal J_k^h(t0) = (sum_{i<k} x0^i l_{j,i}(x), x0^k) of the rows of a
chart-N line system (l_{j,i} = the piece of w-degree D_j - i of row j; the inverse row is left out): Singular std in
the ring with weights (1, w), leading monomials, Hilbert series; optional saturation by a variable (the chart).
The Hilbert function decides flatness over Z_(p) (theorem.md, Lemma F).
usage: jkh_lm.py SYS.json P t0 w_a2v,..,w_nr3 k [satvar]"""
import sys, json, hashlib
sys.path.insert(0, 'swarm/M83/work')
from chartlib import singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3]) % P; w = [int(x) for x in sys.argv[4].split(',')]
k = int(sys.argv[5]); sat = sys.argv[6] if len(sys.argv) > 6 else ''
names = S['vars'][:5]
F = []
for p_ in S['polys']:
    if p_['label'] == 'inv': continue
    d = {}
    for kk, e, c in p_['terms']:
        assert e[5] == 0
        v = int(c) % P * pow(t0, int(kk), P) % P
        key = tuple(e[:5]); d[key] = (d.get(key, 0) + v) % P
    d = {e: v for e, v in d.items() if v}
    D = max(sum(a * b for a, b in zip(w, e)) for e in d)
    terms = []
    for e, v in d.items():
        i = D - sum(a * b for a, b in zip(w, e))
        if i < k:
            terms.append('%d%s%s' % (v, '*x0^%d' % i if i else '', ''.join('*%s^%d' % (n, a) for n, a in zip(names, e) if a)))
    F.append('+'.join(terms))
code = ('LIB "elim.lib";\nring r = %d, (%s,x0), wp(%s,1);\noption(redSB);\nideal I = %s;\nI = I + ideal(x0^%d);\nideal Is = std(I);\n' % (P, ','.join(names), ','.join(map(str, w)), ',\n'.join(F), k) +
        ('def SS = sat(Is, %s); if (typeof(SS) == "list") { ideal Is2 = SS[1]; } else { ideal Is2 = SS; } Is = std(Is2);\n' % sat if sat else '') +
        'int i; for (i = 1; i <= size(Is); i++) { print("LM " + string(leadmonom(Is[i]))); }\n'
        'intvec wv = %s,1;\nprint("dim " + string(dim(Is)) + " hilb1 " + string(hilb(Is, 1, wv)));\nquit;\n' % ','.join(map(str, w)))
out = singular(code, timeout=1200)
lm = sorted(l[3:].strip() for l in out.split('\n') if l.startswith('LM '))
h = [l for l in out.split('\n') if l.startswith('dim')]
print('p = %d, t0 = %d, w = %s, k = %d%s: %d basis elements, LM sha256 %s, %s' % (P, t0, w, k, ', saturated by ' + sat if sat else '', len(lm), hashlib.sha256('\n'.join(lm).encode()).hexdigest()[:16], (h[0][:160] if h else out[-300:])))
