"""M328. Exact resultant chain over Q for the jet-chart curves (vars g, mu, b, J): eliminate mu with Im N3
(linear in mu), then J, then b.  Prints sizes and the factors in g of the final polynomial(s).
usage: reschain.py bJ_pickle"""
import sys, pickle, time
sys.path.insert(0, "swarm/M328/review/code")
from weil import fromdict
from flint import fmpq_mpoly_ctx
d = pickle.load(open(sys.argv[1], "rb"))
R = fmpq_mpoly_ctx.get(d["vars"]); g, mu, b, J = R.gens()
F = {l: fromdict(R, q) for l, q in d["res"]}
t0 = time.time()
def info(name, f):
    print(f"{name}: terms {len(f)} degrees(g,mu,b,J) {f.degrees()}  [{time.time()-t0:.1f}s]", flush=True)
N3 = F["N3i"]
K = {}
for l in ["M4r", "N4i", "M5r", "N5i"]:
    K[l] = N3.resultant(F[l], "mu")
    info("Res_mu(N3i,%s)" % l, K[l])
R1 = K["M4r"].resultant(K["N4i"], "J"); info("Res_J(K_M4, K_N4)", R1)
R2 = K["M4r"].resultant(K["M5r"], "J"); info("Res_J(K_M4, K_M5)", R2)
G12 = R1.gcd(R2); info("gcd", G12)
D = R1.resultant(R2, "b"); info("Res_b", D)
fl = D.factor()
print("factors of Res_b:", [(str(f)[:80], e, f.degrees()) for f, e in fl[1]])
