"""M42: at a slice, compare (a) T0 = ideal of the B-top forms of the 5 core polynomials, (b) T1 = T0 + B-top forms of
sum_j mu_j f_j for the generators mu of syz(in_B f), (c) the B-initial ideal of the fibre (GB w.r.t. wp(B)).
Singular mod p.  usage: inB_p0.py [w=2,4,1,3,2] [p=32003] [pt=1,-2,3/2]"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
w = tuple(map(int, (sys.argv[1] if len(sys.argv) > 1 else '2,4,1,3,2').split(',')))
p = int(sys.argv[2]) if len(sys.argv) > 2 else 32003
pt = tuple(Fraction(v) for v in (sys.argv[3].split(',') if len(sys.argv) > 3 else ['1', '-2', '3/2']))
spec = specialise(load_sym(), pt)
W = ','.join(map(str, w))
scr = 'LIB "primdec.lib";\nring r = %d, (%s), wp(%s);\noption(redSB);\n' % (p, ','.join(X), W)
scr += 'ideal F = %s;\n' % ',\n'.join(to_str(q, X, p) for q in spec)
scr += '''
proc topw(poly f) { intvec ww = %s; int m = deg(f, ww); poly t = 0; int i; for (i = 1; i <= size(f); i++) { if (deg(f[i], ww) == m) { t = t + f[i]; } } return(t); }
intvec ww = %s;
int i; int j;
ideal T0; for (i = 1; i <= 5; i++) { T0[i] = topw(F[i]); }
ideal S0 = std(T0); print("T0: dim " + string(dim(S0)));
module Z = syz(T0); print("syzygies of T0: " + string(size(Z)) + " generators");
ideal T1 = T0; ideal R1;
for (j = 1; j <= size(Z); j++) { poly g = 0; for (i = 1; i <= 5; i++) { g = g + Z[j][i] * F[i]; } if (g != 0) { R1[size(R1)+1] = topw(g); } }
T1 = T0 + R1;
ideal S1 = std(T1); print("T1: dim " + string(dim(S1)) + ", vdim " + string(vdim(S1)));
list L = minAssGTZ(T1); for (i = 1; i <= size(L); i++) { ideal Q = std(L[i]); print("  T1 component " + string(i) + ": dim " + string(dim(Q)) + " deg " + string(mult(Q))); }
ideal G = std(F); print("fibre: vdim " + string(vdim(G)) + ", GB size " + string(size(G)));
ideal IN; for (i = 1; i <= size(G); i++) { IN[i] = topw(G[i]); }
ideal SIN = std(IN); print("in_B(fibre): dim " + string(dim(SIN)) + ", vdim " + string(vdim(SIN)));
intvec dg; for (i = 1; i <= size(G); i++) { dg[i] = deg(G[i], ww); } print("B-degrees of GB elements: min " + string(dg[1]) + " max " + string(dg[size(G)]));
ideal RR = reduce(T1, SIN); print("T1 contained in in_B(fibre): " + string(size(RR)));
quit;
''' % (W, W)
r = subprocess.run(['timeout', '900', 'Singular', '-q'], input=scr, capture_output=True, text=True)
print(r.stdout[-5000:], r.stderr[-1500:])
