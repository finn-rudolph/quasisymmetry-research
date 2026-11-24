# Last updated 2026-11-23 19:10 by M83 (Claude Fable 5.2)
"""M83: the order-k boundary ideal J_k = (rows truncated at tau^k, tau^k) of a chart-N line system in the chart of
weights w, over the function field F_p(t) of the line (Singular, ring (p,t)): reduced Groebner basis (dp, tau last),
leading monomials (sha256 comparable with j3_lm.py), and the special values of t: the roots of the denominators and
of the leading coefficients (numerators) of the reduced basis, after clearing (criterion F-GB of theorem.md).
usage: jk_sym.py SYS.json P w kv k"""
import sys, json, hashlib, re
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart, singular
from flint import nmod_poly
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); w = [int(x) for x in sys.argv[3].split(',')]; kv = sys.argv[4]; k = int(sys.argv[5])
yn, F, lab, Ds = chart(S, P, w, kv, None, maxtau=k - 1)
order = [v for v in yn if v not in ('tau', 't')] + ['tau']
code = ('ring r = (%d, t), (%s), dp;\noption(redSB);\nideal I = %s;\nI = I + ideal(tau^%d);\nideal Is = std(I);\nint i; for (i = 1; i <= size(Is); i++) { print("LM " + string(leadmonom(Is[i]))); }\n'
        'print("dim " + string(dim(Is)) + " mult " + string(mult(Is)));\n'
        'ideal Js = simplify(Is, 1);\n'    # monic
        'poly den = 1; int j; for (i = 1; i <= size(Js); i++) { poly c = cleardenom(Js[i]); print("LC " + string(leadcoef(c))); kill c; }\nquit;\n'
        % (P, ','.join(order), ',\n'.join(F), k))
out = singular(code, timeout=3000)
lm = sorted(l[3:].strip() for l in out.split('\n') if l.startswith('LM '))
print('over F_%d(t), w = %s, chart %s, k = %d: %d basis elements, LM sha256 %s; %s' % (P, w, kv, k, len(lm), hashlib.sha256('\n'.join(lm).encode()).hexdigest()[:16], [l for l in out.split('\n') if l.startswith('dim')]))
# the leading coefficients after clearing denominators: polynomials in t whose roots are the candidates for special t
fac = {}
for l in out.split('\n'):
    if l.startswith('LC '):
        s = l[3:].strip().strip('()')
        # parse a univariate polynomial in t with integer coefficients
        co = {}
        for sign, c, tt, e in re.findall(r'([+-]?)(\d*)\*?(t?)\^?(\d*)', s):
            if not c and not tt: continue
            cv = int(c) if c else 1
            if sign == '-': cv = -cv
            ev = (int(e) if e else 1) if tt else 0
            co[ev] = (co.get(ev, 0) + cv) % P
        pol = nmod_poly([co.get(i, 0) for i in range(max(co) + 1)], P)
        for f, m in pol.factor()[1]:
            key = tuple(int(x) for x in f.coeffs())
            fac[key] = max(fac.get(key, 0), m)
print('irreducible factors of the cleared leading coefficients (degree: count):', {d: sum(1 for kk in fac if len(kk) - 1 == d) for d in sorted(set(len(kk) - 1 for kk in fac))})
print('rational special values of t:', sorted((-kk[0] * pow(kk[1], -1, P)) % P for kk in fac if len(kk) == 2))
print('total degree of the special locus on the line:', sum(len(kk) - 1 for kk in fac))
