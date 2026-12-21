"""M293. The symbolic-g system (out/sym_real_6.json) as an msolve unit test: g is a variable.
Generators: the chosen equations (nu^4 -> y), L1 (from B5 + 2/5 M3); guards: H, the product of the inverted g-factors, y.
usage: ms.py <json> <prime> <labels,comma> <timeout s> [guard weight] [threads]
Expected answer: [1]  (no place with H != 0 off the exceptional values of g).
"""
import json, sys, time
import sympy as sp
from qslib import msolve
d = json.load(open(sys.argv[1]))
st = json.load(open(sys.argv[1].replace('.json', '_struct.json')))
p = int(sys.argv[2]); labels = sys.argv[3].split(','); timeout = int(sys.argv[4])
gw = int(sys.argv[5]) if len(sys.argv) > 5 else 1
threads = int(sys.argv[6]) if len(sys.argv) > 6 else 1
vs = d['variables']
loc = dict(zip(vs, sp.symbols(vs)))
y, g, W, P, A, R = sp.symbols('y g W P A R')
ren = {loc['vnu']: sp.Symbol('nu'), loc['vg']: g, loc['vW']: W, loc['vP']: P, loc['vA']: A, loc['vR']: R}
def conv(s):
    e = sp.sympify(s.replace('^', '**'), locals=loc).xreplace(ren)
    q = sp.Poly(sp.expand(e), sp.Symbol('nu'), g, W, P, A, R)
    out = 0
    for (a, *rest), c in q.terms():
        assert a % 4 == 0
        out += c*y**(a//4)*sp.Mul(*[v**k for v, k in zip((g, W, P, A, R), rest)])
    num, den = sp.fraction(sp.together(out))
    return sp.expand(out*sp.ilcm(*[sp.Rational(c).q for c in sp.Poly(out, y, g, W, P, A, R).coeffs()]))
D5 = sp.sympify(st['D5'], locals=loc)
L1 = [f for f, m in sp.factor_list(D5)[1] if len(f.free_symbols) > 1][0].xreplace(ren)
polys = [conv(d['eqs'][k]) if k != 'L1' else sp.expand(L1) for k in labels]
guards = [conv(d['H']), conv(d['lam']), y]
path = 'swarm/M293/out/ms_%s_p%d_g%d.ms' % ('_'.join(labels), p, gw)
opts = dict(guards=guards)
if gw != 1:
    opts['guard_weight'] = gw
info = msolve.write_input(path, polys, p, variables=['R', 'W', 'A', 'y', 'P', 'g'], **opts)
print('input', path, info.variables, info.n_polys, info.sha256[:16], flush=True)
t0 = time.time()
run = msolve.run_msolve(info.path, timeout=timeout, mode='g2', threads=threads, linalg=44, max_rss_gb=2.5)
print(run.summary(), flush=True)
ans = run.answer
print('RESULT:', 'NO ANSWER (%s)' % ans.reason if not ans.ok else 'UNIT [1]' if ans.is_unit else 'NOT UNIT', '| %.0f s' % (time.time() - t0))
sys.exit(0 if ans.ok else 3)
