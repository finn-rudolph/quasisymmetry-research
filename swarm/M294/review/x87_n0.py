"""M294 referee. Second engine for the n = 0 free-axis rows: X87's exporter geometry (swarm/X87/boozer.py,
class Geometry: E1 Euler, E2 angular, E3 longitudinal with X_l, E4 determinant with X_l in the LAST slot,
shape() pivots) with referee-written sources at n = 0 and a referee-written axis ring.  Nothing of M294's code.

Axis ring: k, L = 1/k, s = sigma, x_i = (log k)^(i+1), t_i = tau^(i), free functions F2_i, F3_i, F4_i = f_m^(i).
D k = k x0, D s = 2 (I2 - t0) L^2 (degree-1 pairing at n = 0, checked by Geometry.first()).
Sources at n = 0: omega = j2 q + j4 q^2, I = I2 q + I4 q^2, p_psi = pp2 q + pp4 q^2 (pp = 0),
G from G_psi = -<omega I_psi + p_psi S>_theta (X87 Sources logic, rewritten), S = (G + omega I)/b^2,
beta_1 = B10 u + B01 v, beta_2 = a20 u^2 + a11 u v + a02 v^2, beta_3 = a30 u^3 + ... (all constants,
or functions of l with argument 'betafun').  b through 4 constants, b_1 = u.

Usage: x87_n0.py [top] [betafun] [circle]   (top = highest shape degree m, default 3)
Writes scratch/M294_ref/x87_rows[_tags].json.
"""
import json
import sys
import time
sys.path.insert(0, "swarm/X87")
import boozer as B  # noqa: E402
from flint import fmpq, Ordering, fmpq_mpoly_ctx  # noqa: E402

args = sys.argv[1:]
TOP = int(args[0]) if args and args[0].isdigit() else 3
BETAFUN = "betafun" in args
CIRCLE = "circle" in args
TAG = f"_{TOP}" + ("_betafun" if BETAFUN else "") + ("_circle" if CIRCLE else "")
LEV = 12
t0 = time.time()

beta_names = ["B10", "B01", "a20", "a11", "a02", "a30", "a21", "a12", "a03"]
if CIRCLE:
    axis = ["k", "L", "s"]
else:
    axis = ["k", "L", "s"] + [f"x{i}" for i in range(LEV)] + [f"t{i}" for i in range(LEV)]
fjets = [f"F{m}_{i}" for m in (2, 3, 4) for i in range(LEV)]
bjets = [f"{b}_{i}" for b in beta_names for i in range(LEV)] if BETAFUN else beta_names
r = B.AxisRing(axis + fjets + bjets)
g = r.g
k, L, s = g["k"], g["L"], g["s"]
r.rules = [k*L - 1]
if CIRCLE:
    # k constant, tau = 0; D sigma = 2 I2 / k^2 (pairing); I2 kept symbolic (periodicity sets it to 0 later)
    r.derivatives.update(s=2*g["I2"]*L**2)
    r.tau = r.zero
else:
    r.derivatives.update(k=k*g["x0"], L=-L*g["x0"], s=2*(g["I2"] - g["t0"])*L**2)
    for a in "xt":
        for i in range(LEV - 1):
            r.derivatives[f"{a}{i}"] = g[f"{a}{i+1}"]
    r.last_jets += [f"x{LEV-1}", f"t{LEV-1}"]
    r.tau = g["t0"]
for m in (2, 3, 4):
    for i in range(LEV - 1):
        r.derivatives[f"F{m}_{i}"] = g[f"F{m}_{i+1}"]
    r.last_jets.append(f"F{m}_{LEV-1}")
if BETAFUN:
    for b in beta_names:
        for i in range(LEV - 1):
            r.derivatives[f"{b}_{i}"] = g[f"{b}_{i+1}"]
        r.last_jets.append(f"{b}_{LEV-1}")
r.k, r.ki, r.sigma = k, L, s
u, v, q, z = r.u, r.v, r.q, r.zero


def bn(name):
    return g[name + "_0"] if BETAFUN else g[name]


class Sources0:
    """Referee sources at n = 0, pp = 0 (pp = 0 is forced by the degree-1 radial equation)."""
    def __init__(self):
        c = {nm: g[nm] for nm in B.PROFILES}
        Bs = {0: r.one, 1: u}
        for d in (2, 3, 4):
            Bs[d] = sum((c[nm]*u**(d - j)*v**j for j, nm in enumerate(B.STRENGTH[d])), z)
        B2 = {d: B.series(r, Bs, Bs, d) for d in range(6)}
        inv = {0: r.one}
        for d in range(1, 6):
            inv[d] = r.red(-sum((B2[j]*inv[d - j] for j in range(1, d + 1)), z))
        self.io = {2: c["j2"]*q, 4: c["j4"]*q**2}             # omega, n = 0
        I = {2: c["I2"]*q, 4: c["I4"]*q**2}
        Ip = {0: 2*c["I2"], 2: 4*c["I4"]*q}                    # I_psi (psi = q/2)
        pp = {2: c["pp2"]*q, 4: c["pp4"]*q**2}                 # p_psi, pp = 0
        G = {0: r.one}
        S = {}
        for d in range(5):
            num = {i: G.get(i, z) + B.series(r, self.io, I, i) for i in range(d + 1)}
            S[d] = B.series(r, num, inv, d)
            rhs = r.red(B.series(r, self.io, Ip, d) + B.series(r, pp, S, d))
            if d % 2 == 0:
                gd = r.red(-r.mean(rhs, d)/(d + 2))
                G[d + 2] = gd*q**(d//2 + 1)
        self.S = S
        self.G = G
        beta = {0: z, 1: bn("B10")*u + bn("B01")*v,
                2: bn("a20")*u*u + bn("a11")*u*v + bn("a02")*v*v,
                3: bn("a30")*u**3 + bn("a21")*u*u*v + bn("a12")*u*v*v + bn("a03")*v**3}
        self.beta = beta
        self.IS = {d: B.series(r, I, S, d) for d in range(6)}
        self.GS = {d: B.series(r, G, S, d) for d in range(6)}
        self.betaS = {d: B.series(r, beta, S, d) for d in range(4)}


src = Sources0()
print("G_4 =", src.G[4])
geo = B.Geometry(r, src)
geo.first()
print("Geometry.first() passed: E1(1)=E2(1)=E3(0)=E3(1)=E4(0)=projected(2)=0 with D sigma = 2(I2-tau)/k^2")
rows = {}
for m in range(2, TOP + 1):
    X, Y, Zt = geo.shape(m)
    geo.V[m] = (X, r.red(Y + g[f"F{m}_0"]*u**m), Zt)
    R = geo.projected(m + 1)
    for j in range(m):
        rows[f"c{m}{j}"] = r.coeff(R, m - 1 - j, j)
    print(f"m={m}: terminal coefficients", {f"c{m}{j}": len(rows[f"c{m}{j}"]) for j in range(m)},
          f"({time.time() - t0:.1f} s)")
json.dump({"names": r.names, **{key: str(val) for key, val in rows.items()}},
          open(f"scratch/M294_ref/x87_rows{TAG}.json", "w"), indent=0)
print("written", f"scratch/M294_ref/x87_rows{TAG}.json", f"({time.time() - t0:.1f} s)")
