"""M328. Size of a Nullstellensatz-type certificate E(g) = sum a_i f_i for the five order-5 curves, in char p
(Singular lift; g a ring variable).  Same support as over Q; only the coefficient sizes differ.

usage: sing_lift.py bJ_pickle labels k p"""
import sys, pickle, time
sys.path.insert(0, "swarm/M328/review/code"); sys.path.insert(0, ".")
from qslib import singular
d = pickle.load(open(sys.argv[1], "rb"))
labs = sys.argv[2].split(","); k = int(sys.argv[3]); P = int(sys.argv[4])
names = d["vars"]


def text(qd):
    out = []
    for m, (a, b) in qd.items():
        e = dict(zip(names, m))
        mono = "*".join(f"{v}^{e[v]}" for v in names if e[v])
        c = (a * pow(b, -1, P)) % P
        out.append(f"{c}" + ("*" + mono if mono else ""))
    return "+".join(out)


polys = [text(qd) for lab, qd in d["res"] if lab in labs]
script = f"ring r = {P},(b,J,mu,g),dp;\n"
script += "ideal I = " + ",\n".join(polys) + ";\n"
import os
script += "poly E = " + os.environ.get("EPOLY", f"(g+1)^{k}*(362*g^4-15*g^3+33*g^2-25*g-3)*(28*g^2-21*g-8)^3") + ";\n"
script += "ideal G = std(I);\n" + singular.emit("redE", "reduce(E, G)") + "\n"
script += "matrix L = lift(I, ideal(E));\n"
script += "int i; string sz = \"\"; for (i = 1; i <= nrows(L); i++) { sz = sz + string(size(L[i,1])) + \"/\" + string(deg(L[i,1])) + \" \"; }\n"
script += singular.emit("sizes", "sz") + "\n"
script += "poly chk = E; for (i = 1; i <= nrows(L); i++) { chk = chk - L[i,1]*I[i]; }\n" + singular.emit("check", "chk") + "\n"
t0 = time.time()
run = singular.run(script, timeout=float(sys.argv[5]) if len(sys.argv) > 5 else 540, max_rss_gb=2.5, cores="12-13")
print("Singular ok", run.ok, "%.1fs" % (time.time() - t0), run.summary()[:300] if not run.ok else "")
if run.ok:
    for kk, v in run.values.items():
        print(kk, ":", str(v)[:800])
