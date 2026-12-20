"""M309 (P8 extension of rows.py: m = 2..7, b through 7 (k70..k07), beta_6 = z60..z06, omega through j6 q^3,
I through I8 q^4, p_psi through pp6 q^3; STRENGTH[7] and the profile names are added at run time to the copy
boozer6.py, nothing else changes).  Original docstring of rows.py:
Terminal rows c_mj, m = 2..6, on the circle at n = 0 (k, L = 1/k, sigma; tau = 0), from X87's Geometry
(own copy swarm/M309/boozer6.py with b_6), with sources at n = 0 written as in swarm/M294/review/x87_n0.py and
swarm/M309/brief/m5_circle.py, extended one order: b through 6, beta through 5 (beta_4 = d40..d04,
beta_5 = y50..y05), S through degree 6, G through G_6, IS through 7, betaS through 5.
The m = 6 rows read b_6 (via E3_6 -> GS_6 -> S_6) and beta_5 (via E1_7).
Usage (repo root): swarm/sw run M309 swarm/M309/rows8.py   ->  scratch/M309_ref/rows_circle_7.json
"""
import json
import os
import sys
import time
sys.path.insert(0, "swarm/M309/review/rerun")
import boozer6 as B  # noqa: E402
B.STRENGTH[7] = "k70 k61 k52 k43 k34 k25 k16 k07".split()
B.PROFILES = sum(B.STRENGTH.values(), []) + "j2 j4 j6 I2 I4 I6 I8 pp pp2 pp4 pp6".split()

t0 = time.time()
LEV = 14
TOPM = 7
beta_names = ["B10", "B01", "a20", "a11", "a02", "a30", "a21", "a12", "a03", "d40", "d31", "d22", "d13", "d04",
              "y50", "y41", "y32", "y23", "y14", "y05", "z60", "z51", "z42", "z33", "z24", "z15", "z06"]
axis = ["k", "L", "s"]
fjets = [f"F{m}_{i}" for m in range(2, TOPM + 1) for i in range(LEV)]
r = B.AxisRing(axis + fjets + beta_names)
g = r.g
k, L, s = g["k"], g["L"], g["s"]
r.rules = [k*L - 1]
r.derivatives.update(s=2*g["I2"]*L**2)
r.tau = r.zero
for m in range(2, TOPM + 1):
    for i in range(LEV - 1):
        r.derivatives[f"F{m}_{i}"] = g[f"F{m}_{i+1}"]
    r.last_jets.append(f"F{m}_{LEV-1}")
r.k, r.ki, r.sigma = k, L, s
u, v, q, z = r.u, r.v, r.q, r.zero
TOPS = TOPM          # S through degree TOPM


def form(names, d):
    return sum((g[nm]*u**(d - j)*v**j for j, nm in enumerate(names)), z)


class Sources0:
    def __init__(self):
        c = {nm: g[nm] for nm in B.PROFILES}
        Bs = {0: r.one, 1: u}
        for d in range(2, TOPS + 1):
            Bs[d] = sum((c[nm]*u**(d - j)*v**j for j, nm in enumerate(B.STRENGTH[d])), z)
        B2 = {d: B.series(r, Bs, Bs, d) for d in range(TOPS + 1)}
        inv = {0: r.one}
        for d in range(1, TOPS + 1):
            inv[d] = r.red(-sum((B2[j]*inv[d - j] for j in range(1, d + 1)), z))
        self.io = {2: c["j2"]*q, 4: c["j4"]*q**2, 6: c["j6"]*q**3}
        I = {2: c["I2"]*q, 4: c["I4"]*q**2, 6: c["I6"]*q**3, 8: c["I8"]*q**4}
        Ip = {0: 2*c["I2"], 2: 4*c["I4"]*q, 4: 6*c["I6"]*q**2, 6: 8*c["I8"]*q**3}
        pp = {2: c["pp2"]*q, 4: c["pp4"]*q**2, 6: c["pp6"]*q**3}
        G = {0: r.one}
        S = {}
        for d in range(TOPS + 1):
            num = {i: G.get(i, z) + B.series(r, self.io, I, i) for i in range(d + 1)}
            S[d] = B.series(r, num, inv, d)
            if d % 2 == 0 and d + 2 <= TOPS:
                rhs = r.red(B.series(r, self.io, Ip, d) + B.series(r, pp, S, d))
                G[d + 2] = r.red(-r.mean(rhs, d)/(d + 2))*q**(d//2 + 1)
        self.S, self.G = S, G
        beta = {0: z, 1: form(beta_names[0:2], 1), 2: form(beta_names[2:5], 2), 3: form(beta_names[5:9], 3),
                4: form(beta_names[9:14], 4), 5: form(beta_names[14:20], 5), 6: form(beta_names[20:27], 6)}
        self.beta = beta
        self.IS = {d: B.series(r, I, S, d) for d in range(TOPS + 2)}
        self.GS = {d: B.series(r, G, S, d) for d in range(TOPS + 1)}
        self.betaS = {d: B.series(r, beta, S, d) for d in range(TOPS)}


src = Sources0()
geo = B.Geometry(r, src)
geo.first()
rows = {}
for m in range(2, TOPM + 1):
    X, Y, Zt = geo.shape(m)
    geo.V[m] = (X, r.red(Y + g[f"F{m}_0"]*u**m), Zt)
    R = geo.projected(m + 1)
    for j in range(m):
        rows[f"c{m}{j}"] = r.coeff(R, m - 1 - j, j)
    print(f"m={m}: rows built ({time.time() - t0:.1f} s)", flush=True)
os.makedirs("scratch/M309_ref", exist_ok=True)
json.dump({"names": r.names, **{key: str(val) for key, val in rows.items()}},
          open("scratch/M309_ref/rows_circle_7.json", "w"), indent=0)
for m in (6, 7):
    for j in range(m):
        p = rows[f"c{m}{j}"]
        used = [nm for nm, e in zip(r.names, p.degrees()) if e > 0 and not nm.startswith("F")]
        fu = [nm for nm, e in zip(r.names, p.degrees()) if e > 0 and nm.startswith("F")]
        print(f"c{m}{j}: {len(p)} terms; reads {used}; f-jets {fu}")
print(f"done ({time.time() - t0:.1f} s)")
