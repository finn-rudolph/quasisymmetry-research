# Last updated 2026-11-23 21:25 by M83 (Claude Fable 5.2)
"""M83 (extension): the chart cv of the closure of weights w for the five jet unknowns (no inverse row; mu-cover if
w_c > 1) at one parameter value t0, full rows modulo p (Singular): dimension and multiplicity of the chart ideal I,
the smallest k with tau^k in I, the minimal primes of the boundary (I + tau), and for each prime the local order
(smallest k with tau^k in I : (generic complement), computed by saturating away the other components).
usage: probe5.py SYS.json P t0 w_a2v,..,w_nr3 chartvar [kmax]"""
import sys, json
sys.path.insert(0, 'swarm/M83/work')
from chartlib import chart5, pstr5, singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3]) % P; w = [int(x) for x in sys.argv[4].split(',')]; cv = sys.argv[5]
kmax = int(sys.argv[6]) if len(sys.argv) > 6 else 12
yn, rows, lab, Ds = chart5(S, P, w, cv, t0)
vs = yn + ['tau']
code = ('LIB "primdec.lib";\nLIB "elim.lib";\nring r = %d, (t,%s), dp;\noption(redSB);\nideal I = %s;\nI = I + ideal(t);\nideal Is = std(I);\n' % (P, ','.join(vs), ',\n'.join(pstr5(r, yn) for r in rows)) +
        'print("I: dim " + string(dim(Is)) + " mult " + string(mult(Is)));\nint k; int kk = 0; for (k = 1; k <= %d; k++) { if (kk == 0) { if (reduce(tau^k, Is) == 0) { kk = k; } } }\nprint("smallest k with tau^k in I: " + string(kk));\n' % kmax +
        'ideal Bd = std(Is + ideal(tau));\nprint("boundary I + tau: dim " + string(dim(Bd)) + " mult " + string(mult(Bd)));\nlist L = minAssGTZ(Bd);\nint i; int j; ideal Q; ideal Qs;\n'
        'for (i = 1; i <= size(L); i++) {\n  print("-- boundary component " + string(i) + ": dim " + string(dim(std(L[i]))) + " mult " + string(mult(std(L[i]))));\n  print(std(L[i]));\n'
        '  // local order at the generic point of the component: tau^k in the localisation of I at the prime L[i]\n'
        '  kk = 0; for (k = 1; k <= %d; k++) { if (kk == 0) { Q = quotient(Is, ideal(tau^k)); Qs = std(Q); if (size(reduce(Qs, std(L[i]))) > 0) { kk = k; } } }\n' % kmax +
        '  print("   local order of tau at its generic point: " + string(kk));\n}\nquit;\n')
print('p = %d, t0 = %d, w = %s, chart %s (no inverse row): %d rows' % (P, t0, w, cv, len(rows)))
print(singular(code, timeout=900))
