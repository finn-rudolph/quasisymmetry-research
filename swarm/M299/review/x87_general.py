"""M299 referee. X87's direct exporter (swarm/X87/boozer.py) on a free-jet ring for general particular-branch data:
jets of x = -n sigma (X0..X7) and of h = 1/K (h1..h7, h = L^2), k with D k = -k^3 h1/2, L = 1/k,
sigma = -X0/n, tau from Riccati: tau = I2 - K (sigma' + n (1 + sigma^2 + h^2))/2.
Writes review/x87_general.pkl (rows Q2, C32, Q3) and reports the parity of the net power of k.
"""
import sys, time, pickle
sys.path.insert(0, ".")
from swarm.X87.boozer import AxisRing, Geometry, Sources

NJ = 8
t0 = time.time()
names = ["L", "ni", "k", "nu"] + [f"X{j}" for j in range(NJ)] + [f"h{j}" for j in range(1, NJ)]
r = AxisRing(names)
g = r.g
L, ni, k, nu = (g[s] for s in ["L", "ni", "k", "nu"])
X = [g[f"X{j}"] for j in range(NJ)]
H = [None] + [g[f"h{j}"] for j in range(1, NJ)]
r.rules = [L * k - 1, ni * nu - 1]
r.derivatives.update(k=-k**3 * H[1] / 2, L=k * H[1] / 2)
for j in range(NJ - 1):
    r.derivatives[f"X{j}"] = X[j + 1]
for j in range(1, NJ - 1):
    r.derivatives[f"h{j}"] = H[j + 1]
r.last_jets += [f"X{NJ-1}", f"h{NJ-1}"]
r.k, r.ki, r.nu, r.ni = k, L, nu, ni
sig = r.red(-X[0] * ni)
r.sigma = sig
r.tau = r.red(g["I2"] - k**2 * (r.D(sig) + nu * (1 + sig**2 + L**4)) / 2)
zero_upper = {nm: 0 for nm in "e40 e31 e22 e13 e04 g50 g41 g32 g23 g14 g05 j4 I6 pp2 pp4".split()}
src = Sources(r, zero_upper)
geo = Geometry(r, src)
geo.first()
rows = {}
rows.update(geo.level(2))
print("level 2", round(time.time() - t0, 1), "s", flush=True)
rows.update(geo.level(3))
print("level 3", round(time.time() - t0, 1), "s", {kk: len(v) for kk, v in rows.items()}, flush=True)
for nm, f in rows.items():
    ik, iL = r.idx["k"], r.idx["L"]
    par = {(m[ik] - m[iL]) % 2 for m in f.to_dict()}
    used = [s for s in r.names if f.degrees()[r.idx[s]] > 0]
    print(nm, "terms", len(f), "parity of net k-power:", par, "uses:", used, flush=True)
pickle.dump({nm: (r.names, f.to_dict()) for nm, f in rows.items()}, open("swarm/M299/review/x87_general.pkl", "wb"))
print("done", round(time.time() - t0, 1), "s")
