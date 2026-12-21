"""M328. Exact check over Q(g) (Singular, g a parameter): std of the order-5 reflection-symmetric curves.

usage: sing_qg.py bJ_pickle labels [lift]
Ring (0,g),(mu,b,J),dp.  Expect std = 1 (no common point for generic g, any mu).  With 'lift': the cofactors
of 1 = sum a_i f_i over Q(g); prints their sizes (terms, numerator/denominator degrees in g)."""
import sys, pickle, time
sys.path.insert(0, "swarm/M328/review/code"); sys.path.insert(0, ".")
from qslib import singular
d = pickle.load(open(sys.argv[1], "rb"))
labs = sys.argv[2].split(",")
names = d["vars"]  # g mu b J


def text(qd):
    out = []
    for m, (a, b) in qd.items():
        e = dict(zip(names, m))
        mono = "*".join(f"{v}^{e[v]}" for v in names if e[v])
        c = f"({a}/{b})" if b != 1 else f"({a})"
        out.append(c + ("*" + mono if mono else ""))
    return "+".join(out)


polys = [text(qd) for lab, qd in d["res"] if lab in labs]
script = "ring r = (0,g),(mu,b,J),dp;\noption(redSB);\n"
script += "ideal I = " + ",\n".join(polys) + ";\n"
script += "int t0 = timer;\nideal G = std(I);\n"
script += singular.emit("size", "size(G)") + "\n" + singular.emit("G", "G") + "\n"
if len(sys.argv) > 3:
    script += "matrix L = lift(I, ideal(1));\n"
    script += "int i; for (i = 1; i <= nrows(L); i++) { " + singular.emit("L_i", "size(L[i,1])").replace("L_i", "L") + " }\n"
    script += "string s = string(L); " + singular.emit("len", "size(s)") + "\n"
t0 = time.time()
run = singular.run(script, timeout=540, max_rss_gb=2.5, cores="12-13")
print("Singular ok", run.ok, "%.1fs" % (time.time() - t0), run.summary()[:300] if not run.ok else "")
if run.ok:
    for k, v in run.values.items():
        print(k, ":", str(v)[:600])
