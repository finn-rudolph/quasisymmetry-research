# Last updated 2026-11-23 21:33 by M83 (Claude Fable 5.2)
"""M83 (extension): the loci of high order on the boundary of the chart cv (weights w, five jet unknowns, no inverse
row) at one parameter value t0, full rows modulo p (Singular): E_k := V(I : tau^k), the boundary points at which
tau^k is NOT in I locally, for k = 1..kmax: dimension, multiplicity and minimal primes of each.
usage: orders5.py SYS.json P t0 w chartvar kmax"""
import sys, json
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart5, pstr5, singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3]) % P; w = [int(x) for x in sys.argv[4].split(',')]; cv = sys.argv[5]
kmax = int(sys.argv[6])
yn, rows, lab, Ds = chart5(S, P, w, cv, t0)
vs = yn + ['tau']
code = ('LIB "primdec.lib";\nring r = %d, (t,%s), dp;\noption(redSB);\nideal I = %s;\nI = I + ideal(t);\nideal Is = std(I);\nint k; int i; ideal Q; list L;\n' % (P, ','.join(vs), ',\n'.join(pstr5(r, yn) for r in rows)) +
        'for (k = 1; k <= %d; k++) {\n  Q = std(quotient(Is, ideal(tau^k)));\n  if (reduce(1, Q) == 0) { print("E_" + string(k) + ": empty (tau^" + string(k) + " in I)"); } else {\n' % kmax +
        '    print("E_" + string(k) + ": dim " + string(dim(Q)) + " mult " + string(mult(Q)));\n    L = minAssGTZ(Q);\n    for (i = 1; i <= size(L); i++) { print("   component dim " + string(dim(std(L[i]))) + ": " + string(std(L[i]))); }\n  }\n}\nquit;\n')
print('p = %d, t0 = %d, w = %s, chart %s: E_k = points of the boundary where tau^k is not in I' % (P, t0, w, cv))
print(singular(code, timeout=1200))
