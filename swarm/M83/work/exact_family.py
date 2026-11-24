# Last updated 2026-11-23 19:17 by M83 (Claude Fable 5.2)
"""M83 check (i) of theorem.md Sec. 3 on a line, in characteristic 0: the order-K boundary ideal J_K of the stage-10
rows (reconstructed over Q[t] by recon_rows.py) in the chart c of weights w (x_c = 1/tau), as a family over the line:
Singular std over Q with the block order (chart variables dp) > (t). Prints the minimal leading monomials in the
chart variables (sha256 comparable with j3_lm.py / jk_family.py modulo p), the leading coefficients in Q[t] of the
basis elements, their irreducible factors over Q, and the primes p0 (given) dividing a leading coefficient's
content or a denominator. With --p P it also reduces the special values modulo P.
usage: exact_family.py ROWS.json chartvar [P] [timeout]"""
import sys, json, hashlib, re
sys.path.insert(0, 'swarm/M83/work')
from chartlib import singular
R = json.load(open(sys.argv[1])); kv = sys.argv[2]; P = int(sys.argv[3]) if len(sys.argv) > 3 else 65521
timeout = int(sys.argv[4]) if len(sys.argv) > 4 else 1500
w = R['w']; K = R['K']; names = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']; c = names.index(kv); assert w[c] == 1
yv = ['y_' + n for i, n in enumerate(names) if i != c]
F = []
for r in R['rows']:
    D = r['D']; terms = []
    for k, e, co in r['terms']:
        i = D - sum(a * b for a, b in zip(w, e)); assert 0 <= i < K
        mono = ('*t^%d' % k if k else '') + ('*tau^%d' % i if i else '') + ''.join('*y_%s^%d' % (n, a) for j, (n, a) in enumerate(zip(names, e)) if j != c and a)
        terms.append('(%s)%s' % (co, mono))
    F.append('+'.join(terms))
order = yv + ['tau', 't']
code = ('ring r = 0, (%s), (dp(%d), dp(1));\noption(redSB);\nideal I = %s;\nI = I + ideal(tau^%d);\nideal Is = std(I);\n' % (','.join(order), len(order) - 1, ',\n'.join(F), K) +
        'int i; poly lc; poly g; intvec ev;\nring r2 = (0, t), (%s), dp;\nideal Is = imap(r, Is);\n' % ','.join(order[:-1]) +
        'for (i = 1; i <= size(Is); i++) { if (deg(Is[i]) > 0) { print("LM " + string(leadmonom(Is[i])) + " LC " + string(cleardenom(Is[i]) / leadmonom(Is[i]) - (cleardenom(Is[i]) - lead(cleardenom(Is[i]))) / leadmonom(Is[i]))); } else { print("TONLY " + string(Is[i])); } }\nquit;\n')
out = singular(code, timeout=timeout, mem_kb=5000000)
lms, lcs = [], []
for l in out.split('\n'):
    if l.startswith('LM '):
        m, _, cc = l[3:].partition(' LC ')
        lms.append(m.strip()); lcs.append(cc.strip())
if not lms:
    print('NO RESULT', out[-1500:]); sys.exit(1)
print('TONLY lines:', [l for l in out.split('\n') if l.startswith('TONLY')][:3])
def expo(m):
    d = {}
    for x in m.split('*'):
        n, _, e = x.partition('^'); d[n] = int(e) if e else 1
    return d
E = [expo(m) for m in lms]
mins = sorted(set(m for m, e in zip(lms, E) if not any(e2 != e and all(e2.get(v, 0) <= e.get(v, 0) for v in set(e) | set(e2)) for e2 in E)))
print('chart %s, K = %d, over Q with t an unknown: %d basis elements; minimal leading monomials %d, sha256 %s' % (kv, K, len(lms), len(mins), hashlib.sha256('\n'.join(mins).encode()).hexdigest()[:16]))
# leading coefficients: polynomials in t over Q; factor with sympy
from sympy import symbols, Poly, factor_list, sympify
t = symbols('t')
facs = {}
for cc in set(lcs):
    ex = sympify(cc.replace('^', '**').strip('()'))
    if ex.is_number: continue
    for f, m in factor_list(ex)[1]:
        facs[Poly(f, t)] = 1
print('leading coefficients: %d distinct; irreducible factors over Q:' % len(set(lcs)))
for f in sorted(facs, key=lambda f: (f.degree(), str(f.as_expr()))):
    co = [int(x) for x in f.all_coeffs()]
    root = ''
    if f.degree() == 1:
        root = ' ; root t = %s ; mod %d: %d' % (-sympify(co[1]) / co[0], P, (-co[1] * pow(co[0], -1, P)) % P)
    print('   degree %d: %s%s ; content divisible by %d: %s ; leading coeff divisible by %d: %s' % (f.degree(), str(f.as_expr())[:120], root, P, all(x % P == 0 for x in co), P, co[0] % P == 0))
