"""M43: round-1 bad set at infinity over a rational p, intrinsic form: Bad(p) = V(in_B F, all 4x4 minors of [J | L1])
in C^5 (J = Jacobian of the five B-faces, L1 = the next B-layer of the five core polynomials).  A boundary point
outside Bad(p) on a component that persists in p is not in Z9 (local lemma).  Singular, char 0 or a prime;
prints dim/degree of Bad(p) and its minimal associated primes.  usage: bad1.py h,g,s [char=0]"""
import sys, os
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'M42'))
from m42lib import load_sym, specialise, X
from singrun import run_sing
from math import lcm
B = (2, 4, 1, 3, 2)
pt = tuple(Fraction(v) for v in sys.argv[1].split(','))
ch = int(sys.argv[2]) if len(sys.argv) > 2 else 0
spec = specialise(load_sym(), pt)


def txt(d):
    den = 1
    for c in d.values():
        den = lcm(den, c.denominator)
    ts = []
    for e, c in d.items():
        v = int(c * den)
        if ch:
            v %= ch
        mono = '*'.join('%s^%d' % (n, k) for n, k in zip(X, e) if k)
        ts.append('(%d)%s' % (v, '*' + mono if mono else ''))
    return '+'.join(ts) if ts else '0'


L0, L1 = [], []
for q in spec:
    m = max(sum(w * e for w, e in zip(B, ee)) for ee in q)
    L0.append(txt({e: c for e, c in q.items() if sum(w * x for w, x in zip(B, e)) == m}))
    L1.append(txt({e: c for e, c in q.items() if sum(w * x for w, x in zip(B, e)) == m - 1}))
scr = 'LIB "primdec.lib";\nring r = %d, (%s), wp(2,4,1,3,2);\n' % (ch, ','.join(X))
scr += 'ideal I0 = %s;\nideal I1 = %s;\n' % (',\n'.join(L0), ',\n'.join(L1))
scr += 'matrix Jm = jacob(I0);\nmatrix M[5][5];\nint i; int j;\nfor (i = 1; i <= 5; i++) { for (j = 1; j <= 5; j++) { M[i,j] = Jm[i,j]; } M[i,5] = 0; }\n'
scr += 'for (i = 1; i <= 5; i++) { M[i,5] = I1[i]; }\n'
scr += 'ideal Bad = I0 + minor(M, 4);\nideal SB = std(Bad);\nprint("Bad: dim " + string(dim(SB)) + " (cone in C^5; projective dim = dim - 1)");\n'
scr += 'list Lp = minAssGTZ(Bad); int k; for (k = 1; k <= size(Lp); k++) { ideal Q = std(Lp[k]); print("component " + string(k) + ": dim " + string(dim(Q)) + " deg " + string(mult(Q))); print(Q); kill Q; }\nquit;\n'
out, why, sec, peak = run_sing(scr, timeout=1500, cores='10')
print('p', [str(v) for v in pt], 'char', ch, 'killed', why, '%.1fs %dMB' % (sec, peak))
print(out[-4000:])
