"""M309 brief writer, first test. The M294 referee's engine (swarm/M294/review/x87_n0.py, X87 Geometry) carried to
shape degree m = 5 on the circle fibre with constant data: b through 5 (g50..g05), beta through 4 (d40..d04),
I6, j4, pp4.  Only the feasibility question: do the m = 5 rows build, how long, which data do they read,
and do they fix beta_4 (and I6) as the m = 4 rows fix beta_3?
Usage (repo root): swarm/sw run M309 swarm/M309/brief/m5_circle.py
"""
import json
import sys
import time
sys.path.insert(0, "swarm/X87")
import boozer as B  # noqa: E402
import sympy as sp  # noqa: E402

t0 = time.time()
LEV = 12
beta_names = ["B10", "B01", "a20", "a11", "a02", "a30", "a21", "a12", "a03", "d40", "d31", "d22", "d13", "d04"]
axis = ["k", "L", "s"]
fjets = [f"F{m}_{i}" for m in (2, 3, 4, 5) for i in range(LEV)]
r = B.AxisRing(axis + fjets + beta_names)
g = r.g
k, L, s = g["k"], g["L"], g["s"]
r.rules = [k*L - 1]
r.derivatives.update(s=2*g["I2"]*L**2)
r.tau = r.zero
for m in (2, 3, 4, 5):
    for i in range(LEV - 1):
        r.derivatives[f"F{m}_{i}"] = g[f"F{m}_{i+1}"]
    r.last_jets.append(f"F{m}_{LEV-1}")
r.k, r.ki, r.sigma = k, L, s
u, v, q, z = r.u, r.v, r.q, r.zero


class Sources0:
    def __init__(self):
        c = {nm: g[nm] for nm in B.PROFILES}
        Bs = {0: r.one, 1: u}
        for d in (2, 3, 4, 5):
            Bs[d] = sum((c[nm]*u**(d - j)*v**j for j, nm in enumerate(B.STRENGTH[d])), z)
        B2 = {d: B.series(r, Bs, Bs, d) for d in range(6)}
        inv = {0: r.one}
        for d in range(1, 6):
            inv[d] = r.red(-sum((B2[j]*inv[d - j] for j in range(1, d + 1)), z))
        self.io = {2: c["j2"]*q, 4: c["j4"]*q**2}
        I = {2: c["I2"]*q, 4: c["I4"]*q**2, 6: c["I6"]*q**3}
        Ip = {0: 2*c["I2"], 2: 4*c["I4"]*q, 4: 6*c["I6"]*q**2}
        pp = {2: c["pp2"]*q, 4: c["pp4"]*q**2}
        G = {0: r.one}
        S = {}
        for d in range(6):
            num = {i: G.get(i, z) + B.series(r, self.io, I, i) for i in range(d + 1)}
            S[d] = B.series(r, num, inv, d)
            if d % 2 == 0 and d <= 4:
                rhs = r.red(B.series(r, self.io, Ip, d) + B.series(r, pp, S, d))
                G[d + 2] = r.red(-r.mean(rhs, d)/(d + 2))*q**(d//2 + 1)
        self.S, self.G = S, G
        beta = {0: z, 1: g["B10"]*u + g["B01"]*v,
                2: g["a20"]*u*u + g["a11"]*u*v + g["a02"]*v*v,
                3: g["a30"]*u**3 + g["a21"]*u*u*v + g["a12"]*u*v*v + g["a03"]*v**3,
                4: sum((g[nm]*u**(4 - j)*v**j for j, nm in enumerate(beta_names[9:])), z)}
        self.beta = beta
        self.IS = {d: B.series(r, I, S, d) for d in range(7)}
        self.GS = {d: B.series(r, G, S, d) for d in range(6)}
        self.betaS = {d: B.series(r, beta, S, d) for d in range(5)}


src = Sources0()
geo = B.Geometry(r, src)
geo.first()
rows = {}
for m in range(2, 6):
    X, Y, Zt = geo.shape(m)
    geo.V[m] = (X, r.red(Y + g[f"F{m}_0"]*u**m), Zt)
    R = geo.projected(m + 1)
    for j in range(m):
        rows[f"c{m}{j}"] = r.coeff(R, m - 1 - j, j)
    print(f"m={m}: rows built ({time.time() - t0:.1f} s)", flush=True)
json.dump({"names": r.names, **{key: str(val) for key, val in rows.items()}},
          open("scratch/M309_brief/rows_circle_5.json", "w"), indent=0)
# which data do the m = 5 rows read?
for j in range(5):
    p = rows[f"c5{j}"]
    used = [nm for nm, e in zip(r.names, p.degrees()) if e > 0]
    print(f"c5{j}: {len(p)} terms; reads {used}")
print(f"done ({time.time() - t0:.1f} s)")
