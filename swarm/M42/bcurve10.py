"""M42: torus part of the zero set of the B-top forms of the 18 stage-10 polys at a slice: minimal primes (mod p)."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
path = sys.argv[1]; p = 32003
w = tuple(map(int, (sys.argv[2] if len(sys.argv) > 2 else '2,4,1,3,2').split(',')))
P = load_slice(path, stage=10)
tops = [face(q, w)[0] for q in P]
print('B-degrees', [face(q, w)[1] for q in P])
scr = 'LIB "primdec.lib"; LIB "elim.lib";\nring r = %d, (%s), wp(%s);\n' % (p, ','.join(X), ','.join(map(str, w)))
scr += 'ideal I = %s;\n' % ',\n'.join(to_str(t, X, p) for t in tops)
scr += 'print("all: dim " + string(dim(std(I))));\n'
scr += 'list L = minAssGTZ(I); int k; for (k = 1; k <= size(L); k++) { ideal Q = std(L[k]); print("component " + string(k) + ": dim " + string(dim(Q)) + " deg " + string(mult(Q))); print(Q); }\nquit;\n'
r = subprocess.run(['timeout', '900', 'Singular', '-q'], input=scr, capture_output=True, text=True)
print(r.stdout[-5000:].replace('// ** redefining Q', ''), r.stderr[-800:])
