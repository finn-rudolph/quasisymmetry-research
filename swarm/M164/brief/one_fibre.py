"""M164 first test, part (c): can one fibre replace the census?  For weights (a,b,c) on (u,v,z) (w has weight 1),
take the weighted top forms of the eight census polynomials at r = r0 and test whether they have only the trivial
common zero (dim 0 of the top-form ideal = no point at infinity of the weighted projective fibre), and print the
affine vdim at r0.  If both hold with vdim 2, upper semicontinuity of fibre length for the proper map
V(weighted homogenizations) -> A^1_r bounds the generic fibre by 2.
Usage: one_fibre.py a b c r0"""
import os; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # the repository root
import sys
from qslib import singular
a, b, c, r0 = map(int, sys.argv[1:5])
lines = [l.split(" ", 1) for l in open(ROOT + "/swarm/M164/brief/census8.txt").read().splitlines()]
polys = ",".join(p for k, p in lines)
body = f"ring A=0,(u,v,z,w),wp({a},{b},{c},1); short=0; option(redSB); poly r={r0}; ideal I={polys};\n"
body += f"intvec wt={a},{b},{c},0; int k; ideal T; for(k=1;k<=size(I);k++){{T[k]=jet(I[k],deg(I[k],wt),wt)-jet(I[k],deg(I[k],wt)-1,wt);}}\n"
body += "ideal ST=std(T);\n"
body += singular.emit("top_dim", "dim(ST)") + singular.emit("top_degrees", "deg(T[1],wt),deg(T[2],wt),deg(T[3],wt),deg(T[4],wt),deg(T[5],wt),deg(T[6],wt),deg(T[7],wt),deg(T[8],wt)")
body += "ring B=0,(u,v,z),dp; ideal I=imap(A,I); ideal G=std(I);\n" + singular.emit("affine_vdim", "vdim(G)")
out = singular.run(body, timeout=600, max_rss_gb=1.0)
print("weights", (a, b, c), "r0", r0, out.summary())
if not out.ok:
    print(out.error_lines[:6]); raise SystemExit(3)
for k, val in out.values.items(): print(k, val)
