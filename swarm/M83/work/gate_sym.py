# Last updated 2026-11-23 19:00 by M83 (Claude Fable 5.2)
"""M83 gate: the stage-K chart ideal over the function field F_p(t) of the line (weights w, chart kv): reduced
Groebner basis size, leading monomials (compare with fixed t), dimension, multiplicity, tau^k membership, and the
primary decomposition (the boundary components as functions of t).
usage: gate_sym.py SYS.json P w kv [pd]"""
import sys, json, hashlib
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart, singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); w = [int(x) for x in sys.argv[3].split(',')]; kv = sys.argv[4]
yn, F, lab, Ds = chart(S, P, w, kv, None)
order = [v for v in yn if v not in ('tau', 't')] + ['tau']
code = ('LIB "primdec.lib";\nring r = (%d, t), (%s), dp;\noption(redSB);\nideal I = %s;\nideal Is = std(I);\nint i; for (i = 1; i <= size(Is); i++) { print("LM " + string(leadmonom(Is[i]))); }\n'
        'print("dim " + string(dim(Is)) + " mult " + string(mult(Is)));\n'
        'int k; for (k = 1; k <= 4; k++) { print("tau^" + string(k) + " in I: " + string(reduce(tau^k, Is) == 0)); }\n' % (P, ','.join(order), ',\n'.join(F)) +
        ('list L = primdecGTZ(Is);\nfor (i = 1; i <= size(L); i++) { print("-- primary " + string(i) + ": dim " + string(dim(std(L[i][1]))) + " mult " + string(mult(std(L[i][1]))) + "; prime:"); print(std(L[i][2])); }\n' if len(sys.argv) > 5 else '') +
        'quit;\n')
out = singular(code, timeout=1500)
lm = sorted(l[3:].strip() for l in out.split('\n') if l.startswith('LM '))
print('over F_%d(t), w = %s, chart %s: %d basis elements, LM sha256 %s' % (P, w, kv, len(lm), hashlib.sha256('\n'.join(lm).encode()).hexdigest()[:16]))
print('\n'.join(l for l in out.split('\n') if not l.startswith('LM ')))
