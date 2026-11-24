# Last updated 2026-11-23 18:34 by M83 (Claude Fable 5.2)
"""M83 gate, step 2: the reduced Groebner basis (lex-like, tau last) and the primary decomposition of the stage-K
chart ideal I(t0) (weights w, chart kv) -- the non-reduced boundary structure.
usage: gate2.py SYS.json P t0 w kv [nopd]"""
import sys, json
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart, singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3]); w = [int(x) for x in sys.argv[4].split(',')]; kv = sys.argv[5]
yn, F, lab, Ds = chart(S, P, w, kv, t0)
order = [v for v in yn if v != 'tau'] + ['tau']
code = ('LIB "primdec.lib";\nring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\nideal Is = std(I);\n' % (P, ','.join(order), ',\n'.join(F)) +
        'print("reduced dp basis of I:"); print(Is);\n' +
        ('' if len(sys.argv) > 6 else
         'list L = primdecGTZ(Is);\nint i; for (i = 1; i <= size(L); i++) { print("-- primary " + string(i) + ": dim " + string(dim(std(L[i][1]))) + " mult " + string(mult(std(L[i][1]))) + "; prime mult " + string(mult(std(L[i][2])))); print(std(L[i][1])); print("   prime:"); print(std(L[i][2])); }\n') +
        'quit;\n')
print('t0 = %d, weights %s, chart %s; %d rows' % (t0, w, kv, len(F)))
print(singular(code))
