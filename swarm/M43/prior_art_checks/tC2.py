"""prior M43, test C2: components of V(in_B F) through O*(p) at further points p (mod 32003)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'm42')); sys.path.insert(0, HERE)
from m42lib import *
from singrun import run_sing
B = (2, 4, 1, 3, 2); p = 32003
sym = load_sym()
for pt in [(Fraction(3), Fraction(5), Fraction(7)), (Fraction(-5, 2), Fraction(9), Fraction(1, 3)), (Fraction(1), Fraction(7), Fraction(1))]:
    spec = specialise(sym, pt)
    tops = [face(q, B)[0] for q in spec]
    ni = Fraction(32) / pt[1]
    m = lambda c: (c.numerator % p) * pow(c.denominator % p, -1, p) % p
    scr = 'LIB "primdec.lib";\nring r = %d, (%s), wp(2,4,1,3,2);\n' % (p, ','.join(X))
    scr += 'ideal I = %s;\n' % ',\n'.join(to_str(t, X, p) for t in tops)
    scr += 'map O = r, %d, 0, 1, 0, %d;\n' % (m(-ni), m(ni))
    scr += 'print("I at O*: " + string(O(I)));\nmatrix Jm = jacob(I); print("rank J(O*) = " + string(rank(O(Jm))));\n'
    scr += 'list L = minAssGTZ(I); int k; for (k = 1; k <= size(L); k++) { ideal Q = std(L[k]); ideal QO = O(Q); int cont = (size(QO) == 0); print("component " + string(k) + ": dim " + string(dim(Q)) + " deg " + string(mult(Q)) + " contains O*: " + string(cont)); kill cont; kill QO; kill Q; }\nquit;\n'
    out, why, sec, peak = run_sing(scr, timeout=200, maxmb=1200)
    print('== p =', [str(v) for v in pt], 'killed:', why, '%.1fs' % sec, '%d MB' % peak)
    print(out[-1500:], flush=True)
