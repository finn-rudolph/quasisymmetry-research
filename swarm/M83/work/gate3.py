# Last updated 2026-11-23 18:34 by M83 (Claude Fable 5.2)
"""M83 gate, step 3: the stage-9 chart ideal I9(t0) (weights w, chart kv): finite part (saturation by tau), boundary
part I9 + tau^k, and the points of the boundary where its structure differs from the generic one (limit points of
escaping sheets): the embedded components of I9 + tau^k.
usage: gate3.py SYS9.json P t0 w kv k"""
import sys, json
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart, singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3]); w = [int(x) for x in sys.argv[4].split(',')]; kv = sys.argv[5]
k = int(sys.argv[6])
yn, F, lab, Ds = chart(S, P, w, kv, t0)
order = [v for v in yn if v != 'tau'] + ['tau']
code = ('LIB "primdec.lib";\nLIB "elim.lib";\nproc SAT(ideal I, poly f) { def S = sat(I, f); if (typeof(S) == "list") { ideal R = S[1]; } else { ideal R = S; } return(std(R)); }\n'
        'ring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\nideal Is = std(I);\n' % (P, ','.join(order), ',\n'.join(F)) +
        'print("I9: dim " + string(dim(Is)) + " mult " + string(mult(Is)));\n'
        'ideal Fin = SAT(Is, tau);\nprint("finite part (I9 : tau^oo): dim " + string(dim(Fin)) + " vdim " + string(vdim(Fin)));\n'
        'int k; for (k = 1; k <= %d; k++) { ideal J = std(Is + ideal(tau^k)); print("I9 + tau^" + string(k) + ": dim " + string(dim(J)) + " mult " + string(mult(J)) + "  hilb " + string(hilb(J, 2))); }\n' % k +
        'ideal J = std(Is + ideal(tau^%d));\n' % k +
        'list L = primdecGTZ(J);\nint i; for (i = 1; i <= size(L); i++) { print("-- primary " + string(i) + ": dim " + string(dim(std(L[i][1]))) + " mult " + string(mult(std(L[i][1]))) + "; prime:"); print(std(L[i][2])); }\n'
        'quit;\n')
print('t0 = %d, weights %s, chart %s; %d rows' % (t0, w, kv, len(F)))
print(singular(code))
