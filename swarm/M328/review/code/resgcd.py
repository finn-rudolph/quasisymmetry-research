"""M328 referee. Exact generic-g exclusion by resultants and a gcd over Q (flint), a second algorithm beside
Singular's std over Q(g).  On the lane's jet-chart curves (vars g, mu, b, J):
  K_l = Res_mu(N3i, l) for l = M4r, N4i, M5r;  R1 = Res_J(K_M4, K_N4), R2 = Res_J(K_M4, K_M5);  G = gcd(R1, R2).
If G has b-degree 0, then for all g off the roots of G * Res_b(R1/G, R2/G) (a nonzero polynomial in g) the four
curves N3i, M4r, N4i, M5r have no common zero (mu, b, J) over C.  Also checks that N3i is linear in mu with a
coefficient in Q[g] alone, and factors G.
usage: resgcd.py bJ_pickle"""
import sys, pickle, time
sys.path.insert(0, "swarm/M328/review/code")
from weil import fromdict
from flint import fmpq_mpoly_ctx
d = pickle.load(open(sys.argv[1], "rb"))
R = fmpq_mpoly_ctx.get(d["vars"]); g, mu, b, J = R.gens()
F = {l: fromdict(R, q) for l, q in d["res"]}
t0 = time.time()
for l in ("N3i", "M4r"):
    f = F[l]
    c1 = f.derivative("mu")
    print(l, "deg_mu", f.degrees()[1], "; d/dmu depends only on g:", all(x == 0 for x in c1.degrees()[1:]),
          "; d/dmu =", c1.factor())
K = {l: F["N3i"].resultant(F[l], "mu") for l in ("M4r", "N4i", "M5r", "N5i")}
for l, k in K.items():
    print("K", l, len(k), k.degrees())
R1 = K["M4r"].resultant(K["N4i"], "J"); R2 = K["M4r"].resultant(K["M5r"], "J")
print("R1", len(R1), R1.degrees(), "R2", len(R2), R2.degrees(), "%.1fs" % (time.time() - t0))
G = R1.gcd(R2)
print("gcd(R1,R2): terms", len(G), "degrees (g,mu,b,J)", G.degrees())
fl = G.factor()
print("factors of the gcd:", [(str(x)[:90], e) for x, e in fl[1]])
R1p, r1 = divmod(R1, G); R2p, r2 = divmod(R2, G)
assert r1 == 0 and r2 == 0
print("cofactors b-degrees", R1p.degrees()[2], R2p.degrees()[2], "; gcd of cofactors terms", len(R1p.gcd(R2p)))
# the same with N5i in place of M5r
R3 = K["M4r"].resultant(K["N5i"], "J")
G3 = R1.gcd(R3)
print("gcd(R1, Res_J(K_M4,K_N5)): degrees", G3.degrees())
print("total %.1fs" % (time.time() - t0))
