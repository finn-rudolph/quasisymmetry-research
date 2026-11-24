# Last updated 2026-11-23 20:24 by M83 (Claude Fable 5.2)
"""M83: second engine for jk_family.py: the order-k boundary ideal J_k of a chart-N line system as a family over the
line, Singular std modulo p in the block order (chart variables, dp) > (t). Prints the minimal leading monomials in
the chart variables (same sha256 convention as jk_family.py) and the roots of the leading coefficients.
usage: jk_family_sing.py SYS.json P w kv k [timeout]"""
import sys, json, hashlib, re
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart, singular
from flint import nmod_poly
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); w = [int(x) for x in sys.argv[3].split(',')]; kv = sys.argv[4]; k = int(sys.argv[5])
timeout = int(sys.argv[6]) if len(sys.argv) > 6 else 150
yn, F, lab, Ds = chart(S, P, w, kv, None, maxtau=k - 1)
cv = [v for v in yn if v not in ('tau', 't')] + ['tau']
code = ('ring r = %d, (%s,t), (dp(%d), dp(1));\noption(redSB);\nideal I = %s;\nI = I + ideal(tau^%d);\nideal Is = std(I);\n' % (P, ','.join(cv), len(cv), ',\n'.join(F), k) +
        'ring r2 = (%d, t), (%s), dp;\nideal Is = imap(r, Is);\nint i; for (i = 1; i <= size(Is); i++) { print("LM " + string(leadmonom(Is[i])) + " LC " + string(leadcoef(cleardenom(Is[i])))); }\nquit;\n' % (P, ','.join(cv)))
try:
    out = singular(code, timeout=timeout)
except Exception as ex:
    print('p = %d, chart %s, k = %d: Singular: NO ANSWER within %d s (unfinished)' % (P, kv, k, timeout)); sys.exit(0)
E, roots = [], set()
for l in out.split('\n'):
    if not l.startswith('LM '): continue
    m, _, cc = l[3:].partition(' LC ')
    e = {}
    for x in m.strip().split('*'):
        n, _, a = x.partition('^'); e[n] = int(a) if a else 1
    E.append(e)
    co = {}
    for sign, c, tt, ex in re.findall(r'([+-]?)(\d*)\*?(t?)\^?(\d*)', cc.strip().strip('()')):
        if not c and not tt: continue
        cvv = int(c) if c else 1
        if sign == '-': cvv = -cvv
        ev = (int(ex) if ex else 1) if tt else 0
        co[ev] = (co.get(ev, 0) + cvv) % P
    if co and max(co) > 0:
        for f, mm in nmod_poly([co.get(i, 0) for i in range(max(co) + 1)], P).factor()[1]:
            cf = [int(x) for x in f.coeffs()]
            roots.add((-cf[0] * pow(cf[1], -1, P)) % P if len(cf) == 2 else 'degree %d' % (len(cf) - 1))
E = [e for e in E if e and set(e) != {'1'}]
mins = [e for e in E if not any(e2 != e and all(e2.get(v, 0) <= e.get(v, 0) for v in set(e) | set(e2)) for e2 in E)]
order = cv + ['t']
s = sorted(set('*'.join('%s^%d' % (n, e[n]) if e[n] > 1 else n for n in order if e.get(n)) for e in mins))
print('p = %d, w = %s, chart %s, k = %d: Singular block-order std: %d elements; minimal leading monomials %d, sha256 %s; roots of the leading coefficients %s' %
      (P, w, kv, k, len(E), len(s), hashlib.sha256('\n'.join(s).encode()).hexdigest()[:16], sorted(roots, key=str)))
