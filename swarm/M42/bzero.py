"""M42: zero set of the B-top forms at p0 in C^5 (Singular mod p): dimension, minimal associated primes."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
w = tuple(map(int, (sys.argv[1] if len(sys.argv) > 1 else '2,4,1,3,2').split(',')))
p = int(sys.argv[2]) if len(sys.argv) > 2 else 32003
pt = tuple(Fraction(v) for v in (sys.argv[3].split(',') if len(sys.argv) > 3 else ['1', '-2', '3/2']))
spec = specialise(load_sym(), pt)
tops = [face(q, w)[0] for q in spec]
scr = 'LIB "primdec.lib";\nring r = %d, (%s), wp(%s);\n' % (p, ','.join(X), ','.join(map(str, w)))
scr += 'ideal I = %s;\n' % ',\n'.join(to_str(t, X, p) for t in tops)
scr += 'ideal S = std(I); print("dim " + string(dim(S)));\n'
scr += 'list L = minAssGTZ(I); int k; for (k = 1; k <= size(L); k++) { ideal Q = std(L[k]); print("component " + string(k) + ": dim " + string(dim(Q)) + " deg " + string(mult(Q)) + " ngens " + string(size(Q))); if (size(Q) <= 6) { print(Q); } }\nquit;\n'
r = subprocess.run(['timeout', '600', 'Singular', '-q'], input=scr, capture_output=True, text=True)
print(r.stdout[-6000:], r.stderr[-1500:])
