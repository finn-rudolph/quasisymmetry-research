"""M328. Exact membership over Q: is E(g) = (g+1)^k (362g^4-15g^3+33g^2-25g-3)(28g^2-21g-8)^3 in the ideal of the
five order-5 curves (unknowns b, J, mu; g a variable)?  Singular std over Q in (b,J,mu,g) with an elimination-friendly
block order, then reduce.  Also eliminate(b,J,mu) to read the elimination ideal itself.

usage: sing_E.py bJ_pickle labels k"""
import sys, pickle, time
sys.path.insert(0, "swarm/M328/review/code"); sys.path.insert(0, ".")
from qslib import singular
from sing_qg import text
d = pickle.load(open(sys.argv[1], "rb"))
labs = sys.argv[2].split(","); k = int(sys.argv[3])
polys = [text(qd) for lab, qd in d["res"] if lab in labs]
script = "ring r = 0,(b,J,mu,g),(dp(3),dp(1));\n"
script += "ideal I = " + ",\n".join(polys) + ";\n"
script += "ideal G = std(I);\n" + singular.emit("size", "size(G)") + "\n"
script += f"poly E = (g+1)^{k}*(362*g^4-15*g^3+33*g^2-25*g-3)*(28*g^2-21*g-8)^3;\n"
script += singular.emit("redE", "reduce(E, G)") + "\n"
script += "ideal El; int i; for (i = 1; i <= size(G); i++) { if (G[i] == subst(subst(subst(G[i],b,0),J,0),mu,0)) { El = El, G[i]; } }\n"
script += singular.emit("elim", "El") + "\n"
script += "ideal F = factorize(El[2], 1);\n" + singular.emit("F", "F") + "\n"
t0 = time.time()
run = singular.run(script, timeout=1700, max_rss_gb=2.8, cores="12-13")
print("Singular ok", run.ok, "%.1fs" % (time.time() - t0), run.summary()[:300] if not run.ok else "")
if run.ok:
    for kk, v in run.values.items():
        print(kk, ":", str(v)[:1500])
