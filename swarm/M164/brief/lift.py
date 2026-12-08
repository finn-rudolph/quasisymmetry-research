"""M164 first test, part (b'): cofactor certificate.  Over Q(r): cofactors c_{k,i} with g_k = sum_i c_{k,i} p_i for the
three conic generators g_k; prints their sizes (terms, max r-degree of numerators and denominators is not printed:
Singular normalizes over Q(r)).  Timing only; the stored certificate is the lane's job.
Route "block" is wrong as written (the conic generators lie in I only after multiplying by polynomials in r, so lift
over Q[r] has no solution); it was stopped by the memory watchdog and is not reported."""
import os; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # the repository root
import sys
from qslib import singular
lines = [l.split(" ", 1) for l in open(ROOT + "/swarm/M164/brief/census8.txt").read().splitlines()]
polys = ",".join(p for k, p in lines)
route = sys.argv[1] if len(sys.argv) > 1 else "param"
conic = "u-r*v, z-(4*r^2+2)*v+2*r*(r^2+1), v^2-4*r*v+2*(r^2+1)"
if route == "param":
    body = f"ring A=(0,r),(u,v,z),dp; short=0; ideal I={polys}; ideal C={conic};\n"
else:
    body = f"ring A=0,(u,v,z,r),(dp(3),dp(1)); short=0; ideal I={polys}; ideal C={conic};\n"
body += "int t0=timer; matrix T=lift(I,C); int t1=timer;\n"
body += "matrix chk=matrix(I)*T-matrix(C); int bad=0; int i; int j; for(i=1;i<=nrows(chk);i++){for(j=1;j<=ncols(chk);j++){if(chk[i,j]!=0){bad++;}}}\n"
body += "int tot=0; for(i=1;i<=nrows(T);i++){for(j=1;j<=ncols(T);j++){tot=tot+size(T[i,j]);}}\n"
body += singular.emit("seconds", "t1-t0") + singular.emit("terms", "tot") + singular.emit("identity_fails", "bad")
body += 'link l=":w ' + ROOT + '/scratch/M164_lift_' + route + '.txt"; write(l,string(T)); close(l);\n'
out = singular.run(body, timeout=float(sys.argv[2]) if len(sys.argv) > 2 else 600, max_rss_gb=1.0)
print(route, out.summary())
if not out.ok:
    print(out.error_lines[:5]); print("NO ANSWER"); raise SystemExit(3)
for k, v in out.values.items(): print(k, v)
