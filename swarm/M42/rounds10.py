"""M42 (rounds10 = rounds_p0 with an optional core_*.json stage-10 input, argv[5]): at a slice, iterate 'syzygy rounds': generators G (start: the 5 core polys); T = B-top forms of G;
new generators = sum_j mu_j G_j for the generators mu of syz(T) (only those whose B-top form is not in (T)).
Report dim / components of (T) after each round, and the B-initial ideal of the fibre.  Singular mod p."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
w = tuple(map(int, (sys.argv[1] if len(sys.argv) > 1 else '2,4,1,3,2').split(',')))
p = int(sys.argv[2]) if len(sys.argv) > 2 else 32003
pt = tuple(Fraction(v) for v in (sys.argv[3].split(',') if len(sys.argv) > 3 else ['1', '-2', '3/2']))
nr = int(sys.argv[4]) if len(sys.argv) > 4 else 4
spec = load_slice(sys.argv[5], stage=10) if len(sys.argv) > 5 else specialise(load_sym(), pt)
W = ','.join(map(str, w))
scr = 'LIB "primdec.lib";\nring r = %d, (%s), wp(%s);\noption(redSB);\n' % (p, ','.join(X), W)
scr += 'ideal F = %s;\n' % ',\n'.join(to_str(q, X, p) for q in spec)
scr += '''
intvec ww = %s;
proc topw(poly f) { int m = deg(f, ww); poly t = 0; int i; for (i = 1; i <= size(f); i++) { if (deg(f[i], ww) == m) { t = t + f[i]; } } return(t); }
int i; int j; int k; poly g; ideal Q; ideal TS;
ideal G = F;
ideal T; for (i = 1; i <= size(G); i++) { T[i] = topw(G[i]); }
ideal FG = std(F); ideal INB; for (i = 1; i <= size(FG); i++) { INB[i] = topw(FG[i]); } ideal SIN = std(INB);
print("fibre: vdim " + string(vdim(FG)) + "; in_B(fibre) vdim " + string(vdim(SIN)));
for (k = 1; k <= %d; k++) {
  TS = std(T);
  print("round " + string(k-1) + ": " + string(size(G)) + " generators, dim(T) " + string(dim(TS)) + ", vdim " + string(vdim(TS)));
  if (dim(TS) <= 0) { break; }
  list L = minAssGTZ(T); for (i = 1; i <= size(L); i++) { Q = std(L[i]); print("   component: dim " + string(dim(Q)) + " deg " + string(mult(Q)) + " " + string(Q[1]) + " ..."); if (dim(Q) <= 1) { print(Q); } } kill L;
  module Z = syz(T); int added = 0;
  for (j = 1; j <= size(Z); j++) { g = 0; for (i = 1; i <= size(G); i++) { g = g + Z[j][i] * G[i]; }
     if (g != 0) { if (reduce(topw(g), TS) != 0) { G[size(G)+1] = g; T[size(T)+1] = topw(g); added++; } } }
  print("   syzygies " + string(size(Z)) + ", new generators " + string(added)); kill Z; kill added;
}
quit;
''' % (W, nr)
r = subprocess.run(['timeout', '1200', 'Singular', '-q'], input=scr, capture_output=True, text=True)
print(r.stdout[-6000:], r.stderr[-1500:])
