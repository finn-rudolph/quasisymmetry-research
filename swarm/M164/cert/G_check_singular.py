"""M164 Part 1, second engine (Singular) for the generic resultants of G_cert.py.
Reads the plane polynomials cert/phi.txt; computes RA = Res_v(N31, N30), RB = Res_v(N31, M31_41) over Q[a, v, r];
compares them with flint's (scratch/M164/RA.txt, RB.txt; regenerate with G_cert.py); checks: a-degrees 46 and 34,
lc_a(RA) at r = 5 nonzero, gcd(RA, RB) free of a, and gcd(RA(5,a), RB(5,a)) = 1.  Usage: G_check_singular.py"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from qslib import singular
phi = dict(l.split(" ", 1) for l in open(ROOT + "/swarm/M164/cert/phi.txt").read().splitlines() if not l.startswith("#"))
RA = open(ROOT + "/scratch/M164/RA.txt").read().strip(); RB = open(ROOT + "/scratch/M164/RB.txt").read().strip()
body = "ring A=0,(a,v,r),dp; short=0;\n"
body += "poly N31=" + phi["N31"] + "; poly N30=" + phi["N30"] + "; poly M3141=" + phi["M31_41"] + ";\n"
body += "poly fA=" + RA + "; poly fB=" + RB + ";\n"
body += "poly RA=resultant(N31,N30,v); poly RB=resultant(N31,M3141,v);\n"
body += "intvec wa=1,0,0; intvec wv=0,1,0;\n"
body += singular.emit("RA_equals_flint_up_to_sign", "(RA-fA==0) || (RA+fA==0)")
body += singular.emit("RB_equals_flint_up_to_sign", "(RB-fB==0) || (RB+fB==0)")
body += singular.emit("RA_a_degree", "deg(RA,wa)") + singular.emit("RB_a_degree", "deg(RB,wa)")
body += singular.emit("RA_RB_free_of_v", "deg(RA,wv)==0 && deg(RB,wv)==0")
body += "poly lcA=jet(RA,deg(RA,wa),wa)-jet(RA,deg(RA,wa)-1,wa); lcA=subst(lcA,a,1);\n"
body += singular.emit("lc_a_RA_at_r5_nonzero", "subst(lcA,r,5)!=0")
body += "poly G=gcd(RA,RB);\n" + singular.emit("gcd_a_degree", "deg(G,wa)")
body += "poly G5=gcd(subst(RA,r,5),subst(RB,r,5));\n" + singular.emit("gcd_at_r5_a_degree", "deg(G5,wa)")
out = singular.run(body, timeout=600, max_rss_gb=1.5)
print(out.summary())
if not out.ok:
    print(out.error_lines[:6]); print("NO ANSWER"); raise SystemExit(3)
vals = out.values
for k, val in vals.items():
    print(k, val)
ok = (vals["RA_equals_flint_up_to_sign"] == "1" and vals["RB_equals_flint_up_to_sign"] == "1"
      and vals["RA_a_degree"] == "46" and vals["RB_a_degree"] == "34" and vals["RA_RB_free_of_v"] == "1"
      and vals["lc_a_RA_at_r5_nonzero"] == "1" and vals["gcd_a_degree"] == "0" and vals["gcd_at_r5_a_degree"] == "0")
print("ALL PASS (Singular)" if ok else "FAILED"); raise SystemExit(0 if ok else 1)
