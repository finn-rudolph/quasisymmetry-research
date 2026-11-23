# Last updated 2026-11-23 18:58 by M83 (Claude Fable 5.2)
"""M83: the order-k boundary ideal J_k(t0) = (rows truncated at tau^k, tau^k) of a chart-N line system in the chart
of weights w: its leading-monomial ideal (Singular std, dp, tau last), dimension, multiplicity, Hilbert series; a
sha256 of the sorted leading monomials for comparison across primes and parameter values.
usage: j3_lm.py SYS.json P t0 w kv k"""
import sys, json, hashlib
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart, singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3]) % P; w = [int(x) for x in sys.argv[4].split(',')]; kv = sys.argv[5]
k = int(sys.argv[6])
yn, F, lab, Ds = chart(S, P, w, kv, t0, maxtau=k - 1)
order = [v for v in yn if v != 'tau'] + ['tau']
code = ('ring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\nI = I + ideal(tau^%d);\nideal Is = std(I);\nint i; for (i = 1; i <= size(Is); i++) { print("LM " + string(leadmonom(Is[i]))); }\n'
        'print("dim " + string(dim(Is)) + " mult " + string(mult(Is)) + " hilb1 " + string(hilb(Is, 1)));\nquit;\n' % (P, ','.join(order), ',\n'.join(F), k))
out = singular(code)
lm = sorted(l[3:].strip() for l in out.split('\n') if l.startswith('LM '))
print('p = %d, t0 = %d, w = %s, chart %s, k = %d: %d basis elements, %s, LM sha256 %s' % (P, t0, w, kv, k, len(lm), [l for l in out.split('\n') if l.startswith('dim')], hashlib.sha256('\n'.join(lm).encode()).hexdigest()[:16]))
