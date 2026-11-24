# Last updated 2026-11-23 20:45 by M83 (Claude Fable 5.2)
"""M83: the boundary components of direction w over Q(t): the zero set of the top forms (J_1 without tau) of the
stage-10 rows (reconstructed over Q[t], recon_rows.py) in the chart nr2, Singular over Q(t): reduced Groebner basis
and minimal associated primes. Shows where the components meet the coordinate strata (special values of t).
usage: top_components.py ROWS_Q.json"""
import sys, json
sys.path.insert(0, 'swarm/M83/work')
from chartlib import singular
R = json.load(open(sys.argv[1])); w = R['w']; names = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']; c = 3
yv = ['y_a2v', 'y_a3v', 'y_s1v', 'y_nr3']
F = []
for r in R['rows']:
    D = r['D']; tt = []
    for k, e, co in r['terms']:
        if D - sum(a * b for a, b in zip(w, e)) != 0: continue
        tt.append('(%s)%s%s' % (co, '*t^%d' % k if k else '', ''.join('*y_%s^%d' % (n, a) for j, (n, a) in enumerate(zip(names, e)) if j != c and a)))
    F.append('+'.join(tt))
code = ('LIB "primdec.lib";\nring r = (0, t), (%s), dp;\noption(redSB);\nideal I = %s;\nideal Is = std(I);\nprint("top forms over Q(t), chart nr2: dim " + string(dim(Is)) + " mult " + string(mult(Is)));\nprint(Is);\n'
        'list L = minAssGTZ(Is);\nint i; for (i = 1; i <= size(L); i++) { print("-- component " + string(i) + ": mult " + string(mult(std(L[i])))); print(std(L[i])); }\nquit;\n' % (','.join(yv), ',\n'.join(F)))
print(singular(code, timeout=600))
