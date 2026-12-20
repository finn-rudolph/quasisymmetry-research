"""M299 referee. The rows Q2, C32, Q3 on the rigid-ellipse stratum from X87's direct E1-E5 exporter
(swarm/X87/boozer.py; independent of X162's cartesian.py, which the lane used).

Stratum ring: S, L=1/k, ni=1/nu, k, nu=n, A, w0..w7 (jets of w = u/2 - n), with
    S^2 = -k^4 + 2 A k^2 - 1,  D k = -S (w0+n) L,  D S = 2 (k^2 - A)(w0 + n),  D w_j = w_{j+1},
    sigma = -S/K,  tau = Y + I2 - n/K,  Y = w0 (A - 1/K).
The exporter itself checks the Riccati identity on this ring.
Output: pickled dict of the rows as strings (flint repr) in review/x87_stratum.pkl, and a check of
proof.md (1.1) against X87's Q2.
"""
import sys, time, pickle
sys.path.insert(0, ".")
from flint import fmpq
from swarm.X87.boozer import AxisRing, Geometry, Sources, PROFILES

NJ = 8
t0 = time.time()
names = ["S", "L", "ni", "k", "nu", "A"] + [f"w{j}" for j in range(NJ)]
r = AxisRing(names)
g = r.g
S, L, ni, k, nu, A = (g[s] for s in ["S", "L", "ni", "k", "nu", "A"])
W = [g[f"w{j}"] for j in range(NJ)]
r.rules = [S * S + k**4 - 2 * A * k**2 + 1, L * k - 1, ni * nu - 1]
u2 = W[0] + nu  # u/2
r.derivatives.update(k=-S * u2 * L, L=S * u2 * L**3, S=2 * (k**2 - A) * u2)
for j in range(NJ - 1):
    r.derivatives[f"w{j}"] = W[j + 1]
r.last_jets += [f"w{NJ-1}"]
r.k, r.ki, r.nu, r.ni = k, L, nu, ni
r.sigma = r.red(-S * L**2)
Y = r.red(W[0] * (A - L**2))
r.tau = r.red(Y + g["I2"] - nu * L**2)

zero_upper = {nm: 0 for nm in "e40 e31 e22 e13 e04 g50 g41 g32 g23 g14 g05 j4 I6 pp2 pp4".split()}
src = Sources(r, zero_upper)
geo = Geometry(r, src)
geo.first()
rows = {}
rows.update(geo.level(2))
print("level 2", round(time.time() - t0, 1), "s", {kk: len(v) for kk, v in rows.items()}, flush=True)
rows.update(geo.level(3))
print("level 3", round(time.time() - t0, 1), "s", {kk: len(v) for kk, v in rows.items()}, flush=True)

# parity in k: list the exponents of k and L that occur
for nm, f in rows.items():
    ik, iL = r.idx["k"], r.idx["L"]
    par = {(m[ik] - m[iL]) % 2 for m in f.to_dict()}
    used = [s for s in r.names if f.degrees()[r.idx[s]] > 0]
    print(nm, "terms", len(f), "parity of k-power:", par, "uses:", used, flush=True)

# proof.md (1.1):  (3/2) Q2_X162 = RHS
K, Ki = k**2, L**2
e2 = A * A - 1
B = 8 * g["b20"] - 4 * g["b02"] + 2 * g["pp"]
w, v, w2 = W[0], W[1], W[2]
n, I2 = nu, g["I2"]
rhs = (4 * e2 * (w * w2 + v * v) + e2 * S * Ki * v * (8 * w * w - 2 * n * w) - S * v
       - 2 * e2 * n * w**3 * (1 + A * Ki) + w * w * (e2 * n * n - 2 * A + 2 * Ki - 4 * e2 * n * I2 * Ki)
       + n * w * ((B - 2) * A + (5 - B) * Ki + 2 * I2**2 * (1 - A * Ki) - 3 * K)
       + 3 * n * n * K * (g["b20"] - g["b02"] - fmpq(1, 2)) + A * n * n * (2 - B / 2) - n * n * I2**2 + 2 * n * I2
       - g["pp"] + 3 * n * g["b11"] * S * (n + 2 * A * w * Ki))
rhs = r.red(rhs)
q2 = rows["Q2"]
# find the ratio: compare leading terms
for cand_name, cand in [("1", r.one), ("nu", nu), ("ni", ni), ("k^2", k**2), ("L^2", L**2)]:
    for c in [fmpq(1), fmpq(-1), fmpq(2, 3), fmpq(-2, 3), fmpq(3, 2), fmpq(-3, 2), fmpq(4, 3), fmpq(-4, 3),
              fmpq(1, 3), fmpq(-1, 3), fmpq(2), fmpq(-2), fmpq(1, 2), fmpq(-1, 2), fmpq(3), fmpq(-3), fmpq(4), fmpq(-4),
              fmpq(8, 3), fmpq(-8, 3), fmpq(3, 4), fmpq(-3, 4), fmpq(3, 8), fmpq(-3, 8), fmpq(6), fmpq(-6)]:
        if r.red(q2 - c * cand * rhs) == 0:
            print(f"(1.1) CHECK: Q2_X87 = {c} * {cand_name} * RHS(1.1)   [RHS(1.1) = (3/2) Q2_X162]", flush=True)
res = r.red(q2 * 1)
pickle.dump({nm: (r.names, f.to_dict()) for nm, f in rows.items()}, open("swarm/M299/review/x87_stratum.pkl", "wb"))
print("done", round(time.time() - t0, 1), "s")
