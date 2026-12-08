"""M166: dimension of the common zero set of the six top forms (a:1,u:1,v:1,e:2) as G varies (Singular, over Q).
Usage: swarm/sw run M166 swarm/M166/work/topdim.py"""
import os, sys
from qslib import singular
HERE = os.path.dirname(os.path.abspath(__file__))
defs = open(os.path.join(HERE, "topforms_G.sing")).read()
script = """LIB "primdec.lib";
ring r = 0, (a,u,v,e,G), dp;
%s
ideal I = TR0, TR1, TR2, TR3, TDR1, TDR2;
option(redSB);
ideal S = std(I);
int dI = dim(S);
list P = minAssGTZ(I);
string desc = "";
int k;
for (k = 1; k <= size(P); k++) {
  ideal Q = std(P[k]);
  ideal QG = eliminate(Q, a*u*v*e);
  desc = desc + "component " + string(k) + ": dim " + string(dim(Q)) + "; G-part " + string(QG) + "; gens " + string(Q) + " | ";
}
%s
%s
%s
""" % (defs, singular.emit("dimI", "dI"), singular.emit("ncomp", "size(P)"), singular.emit("comps", "desc"))
run = singular.run(script, timeout=1200, max_rss_gb=2.5)
print(run.summary())
if not run.ok:
    print("NOT FINISHED:", run.reason); sys.exit(3)
print("dim V(top forms) in C^5 (a,u,v,e,G):", run.values["dimI"])
print("number of minimal primes:", run.values["ncomp"])
for c in run.values["comps"].split(" | "):
    print(c)
