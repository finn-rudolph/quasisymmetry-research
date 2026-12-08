"""M164 first test: Groebner basis of X84's eight census polynomials over Q(r) (or F_p(r)), several routes.
Usage: qr_basis.py ROUTE [TIMEOUT]
  ROUTE: p_param   ring (32003,r),(u,v,z),dp; std            (timing only, not a certificate)
         q_param   ring (0,r),(u,v,z),dp; std                 (the route that timed out at 105 s in X84)
         q_block   ring 0,(u,v,z,r),(dp(3),dp(1)); std        (block order: a GB of I over Q[r] restricts to one over Q(r))
         q_slim    as q_block with slimgb
         q_mod     as q_block with modStd (modstd.lib, with its final exactness test)
Prints the basis (leading monomials in u,v,z and its vdim over the parameter field) and whether it equals the conic
ideal (u-rv, z-(4r^2+2)v+2r(r^2+1), v^2-4rv+2(r^2+1)) over the parameter field."""
import os; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # the repository root
import sys, time
from qslib import singular
route = sys.argv[1]
timeout = float(sys.argv[2]) if len(sys.argv) > 2 else 600
lines = [l.split(" ", 1) for l in open(ROOT + "/swarm/M164/brief/census8.txt").read().splitlines()]
polys = ",".join(p for k, p in lines)
conic = "u-r*v, z-(4*r^2+2)*v+2*r*(r^2+1), v^2-4*r*v+2*(r^2+1)"
if route in ("p_param", "q_param"):
    ch = 32003 if route == "p_param" else 0
    body = f"ring A=({ch},r),(u,v,z),dp; short=0; option(redSB); ideal I={polys};\n"
    body += "int t0=timer; ideal G=std(I); int t1=timer;\n"
    body += f"ideal C={conic}; C=std(C);\n"
else:
    body = "ring A=0,(u,v,z,r),(dp(3),dp(1)); short=0; option(redSB); ideal I=" + polys + ";\n"
    if route == "q_block":
        body += "int t0=timer; ideal G=std(I); int t1=timer;\n"
    elif route == "q_slim":
        body += "int t0=timer; ideal G=slimgb(I); int t1=timer;\n"
    elif route == "q_mod":
        body += 'LIB "modstd.lib"; int t0=timer; ideal G=modStd(I); int t1=timer;\n'
    # pass to the parameter field to read the generic fibre
    body += "ring B=(0,r),(u,v,z),dp; short=0; option(redSB); ideal G=imap(A,G); int t2=timer; G=std(G); int t3=timer;\n"
    body += f"ideal C={conic}; C=std(C);\n"
    body += 'print("restricted to Q(r): extra std seconds "+string(t3-t2));\n'
body += singular.emit("seconds", "t1-t0") + singular.emit("size", "size(G)") + singular.emit("vdim", "vdim(std(G))")
body += singular.emit("lead", "lead(G)")
body += singular.emit("equal_conic", "size(reduce(G,C))==0 && size(reduce(C,std(G)))==0")
if route in ("q_block", "q_slim", "q_mod"):
    body += "setring A;\n" + singular.emit("lead_full", "lead(G)")
    body += 'int k; intvec wr=0,0,0,1; for(k=1;k<=size(G);k++){print("LC_R "+string(k)+" lead "+string(leadmonom(G[k]))+" r-degree "+string(deg(G[k],wr))+" terms "+string(size(G[k])));}\n'
start = time.monotonic()
out = singular.run(body, timeout=timeout, max_rss_gb=1.0)
print("route", route, out.summary(), flush=True)
if not out.ok:
    print(out.error_lines[:6]); print("NO ANSWER"); raise SystemExit(3)
for k, val in out.values.items():
    print(k, val if len(val) < 3000 else val[:3000] + " ...")
for line in out.output.splitlines():
    if line.startswith("LC_R") or line.startswith("restricted"):
        print(line)
print("wall seconds", round(time.monotonic() - start, 1))
