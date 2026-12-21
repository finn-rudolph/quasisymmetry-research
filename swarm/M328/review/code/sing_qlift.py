"""M328. Cofactors of 1 = sum a_i f_i over Q(g) (Singular lift, g a parameter) for the five curves; their size.
usage: sing_qlift.py bJ_pickle labels"""
import sys, pickle, time
sys.path.insert(0, "swarm/M328/review/code"); sys.path.insert(0, ".")
from qslib import singular
from sing_qg import text
d = pickle.load(open(sys.argv[1], "rb")); labs = sys.argv[2].split(",")
polys = [text(qd) for lab, qd in d["res"] if lab in labs]
script = "ring r = (0,g),(mu,b,J),dp;\nideal I = " + ",\n".join(polys) + ";\n"
script += "matrix L = lift(I, ideal(1));\n"
script += "string sz = \"\"; int i; for (i = 1; i <= nrows(L); i++) { sz = sz + string(size(L[i,1])) + \"/\" + string(deg(L[i,1])) + \" \"; }\n"
script += singular.emit("sizes", "sz") + "\n" + singular.emit("chars", "size(string(L))") + "\n"
t0 = time.time()
run = singular.run(script, timeout=float(sys.argv[3]) if len(sys.argv) > 3 else 300, max_rss_gb=2.5, cores="12-13")
print("Singular ok", run.ok, "%.1fs" % (time.time() - t0), run.summary()[:300] if not run.ok else "")
if run.ok:
    for k, v in run.values.items():
        print(k, ":", str(v)[:600])
