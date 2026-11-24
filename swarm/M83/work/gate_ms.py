# Last updated 2026-11-23 18:46 by M83 (Claude Fable 5.2)
"""M83 gate, second engine: the leading-monomial ideal (DRL, tau last) of the stage-K chart ideal I(t0) from msolve
(-g 2, qslib.msolve) against Singular's std; and whether tau^k is in I (reduced basis element tau^k).
usage: gate_ms.py SYS.json P t0 w kv SCRATCH"""
import sys, json, os
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart, singular
from qslib import msolve
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3]); w = [int(x) for x in sys.argv[4].split(',')]; kv = sys.argv[5]
scr = sys.argv[6]
yn, F, lab, Ds = chart(S, P, w, kv, t0)
order = [v for v in yn if v != 'tau'] + ['tau']
path = os.path.join(scr, 'gate_ms_%s_%d_%s.ms' % (os.path.basename(sys.argv[1])[:6], t0, kv))
info = msolve.write_input(path, F, P, order)
run = msolve.run_msolve(path, timeout=600, mode='g2', threads=2)
ans = run.answer
assert ans.ok, ans.reason
lm_ms = sorted(set(m.replace(' ', '') for m in ans.leading_monomials()))
code = ('ring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\nideal Is = std(I);\nint i; for (i = 1; i <= size(Is); i++) { print("LM " + string(leadmonom(Is[i]))); }\n'
        'print("dim " + string(dim(Is)) + " mult " + string(mult(Is)));\nquit;\n' % (P, ','.join(order), ',\n'.join(F)))
out = singular(code)
lm_si = sorted(set(l[3:].strip() for l in out.split('\n') if l.startswith('LM ')))
def norm(m):   # y_a2v^2*tau -> canonical
    return '*'.join(sorted(x if '^' in x else x + '^1' for x in m.split('*')))
a, b = sorted(norm(m) for m in lm_ms), sorted(norm(m) for m in lm_si)
print('t0 = %d, weights %s, chart %s: msolve basis %d elements, Singular %d; leading monomials equal: %s' % (t0, w, kv, len(a), len(b), a == b))
print('  tau^k as leading monomial (msolve):', [m for m in a if m.startswith('tau^')], '|', [l for l in out.split('\n') if l.startswith('dim')])
print('  pure-tau basis elements (msolve):', [g.replace(' ', '') for g in ans.basis if set(g.replace(' ', '').replace('tau', '').replace('^', '').replace('*', '')) <= set('0123456789+-')][:3])
