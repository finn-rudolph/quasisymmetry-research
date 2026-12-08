"""M164 first test: a 4-row subset over Q(r) (exact): std, comparison with the conic ideal, then lift (cofactors of the
three conic generators), with sizes.  Usage: subset_q.py KEY1,KEY2,... [TIMEOUT]"""
import os; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # the repository root
import sys
from qslib import singular
keys = sys.argv[1].split(",")
P = dict(l.split(" ", 1) for l in open(ROOT + "/swarm/M164/brief/census8.txt").read().splitlines())
conic = "u-r*v, z-(4*r^2+2)*v+2*r*(r^2+1), v^2-4*r*v+2*(r^2+1)"
body = f"ring A=(0,r),(u,v,z),dp; short=0; option(redSB); ideal I={','.join(P[k] for k in keys)}; ideal C={conic};\n"
body += "int t0=timer; ideal G=std(I); int t1=timer; ideal SC=std(C);\n"
body += singular.emit("std_seconds", "t1-t0") + singular.emit("vdim", "vdim(G)")
body += singular.emit("equal_conic", "size(reduce(G,SC))==0 && size(reduce(C,G))==0")
body += "int t2=timer; matrix T=lift(I,C); int t3=timer;\n"
body += "matrix chk=matrix(I)*T-matrix(C); int bad=0; int i; int j; int tot=0;\n"
body += "for(i=1;i<=nrows(chk);i++){for(j=1;j<=ncols(chk);j++){if(chk[i,j]!=0){bad++;}}}\n"
body += "for(i=1;i<=nrows(T);i++){for(j=1;j<=ncols(T);j++){tot=tot+size(T[i,j]);}}\n"
body += singular.emit("lift_seconds", "t3-t2") + singular.emit("cofactor_terms", "tot") + singular.emit("identity_fails", "bad")
body += "string sT=string(T);\n" + singular.emit("cofactor_chars", "size(sT)")
out = singular.run(body, timeout=float(sys.argv[2]) if len(sys.argv) > 2 else 600, max_rss_gb=1.0)
print(keys, out.summary())
for k, v in out.values.items(): print(k, v)
if not out.ok:
    print(out.error_lines[:5]); print("NO ANSWER (values above, if any, are from before the stop)"); raise SystemExit(3)
