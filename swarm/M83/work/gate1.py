# Last updated 2026-11-23 19:00 by M83 (Claude Fable 5.2)
"""M83 gate, step 1: the boundary structure of the stage-9 / stage-10 rows in the chart of weights w at t = t0.
Prints: the top forms' zero set in the (y) torus, the primary structure of I + tau^k, Hilbert data.
usage: gate1.py SYS.json P t0 w kv"""
import sys, json
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart, singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3]); w = [int(x) for x in sys.argv[4].split(',')]; kv = sys.argv[5]
yn, F, lab, Ds = chart(S, P, w, kv, t0)
code = ('LIB "primdec.lib";\nring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\n' % (P, ','.join(yn), ',\n'.join(F)) +
        'ideal Is = std(I);\nprint("I: dim " + string(dim(Is)) + " mult " + string(mult(Is)));\n'
        'ideal T = std(subst(I, tau, 0));\nprint("top forms (tau = 0): dim " + string(dim(T)) + " mult " + string(mult(T)));\nprint(T);\n'
        'list L = minAssGTZ(T);\nint i; for (i = 1; i <= size(L); i++) { print("-- component " + string(i) + ": dim " + string(dim(std(L[i])))); print(L[i]); }\n'
        'int k; for (k = 1; k <= 4; k++) { ideal J = std(I + ideal(tau^k)); print("I + tau^" + string(k) + ": dim " + string(dim(J)) + " mult " + string(mult(J))); }\n'
        'print("tau^k in I for k = 1..6:"); for (k = 1; k <= 6; k++) { print(string(k) + ": " + string(reduce(tau^k, Is) == 0)); }\n'
        'quit;\n')
print('t0 = %d, weights %s, chart %s; %d rows' % (t0, w, kv, len(F)))
print(singular(code))
