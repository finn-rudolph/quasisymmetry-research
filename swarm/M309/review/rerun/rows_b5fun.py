"""M309, optional task 5 (M278 open question 3, literal form): b_5 = sum G5j(l) u^(5-j) v^j NON-QS (functions of l,
jets G5j_0.., G5j_i = i-th derivative), beta_4 = sum D4j(l) ... functions of l; everything else as rows.py, m = 2..5.
Writes scratch/M309_ref/rows_circle_5_b5fun.json.  Original docstring of rows.py:
Terminal rows c_mj, m = 2..6, on the circle at n = 0 (k, L = 1/k, sigma; tau = 0), from X87's Geometry
(own copy swarm/M309/boozer6.py with b_6), with sources at n = 0 written as in swarm/M294/review/x87_n0.py and
swarm/M309/brief/m5_circle.py, extended one order: b through 6, beta through 5 (beta_4 = d40..d04,
beta_5 = y50..y05), S through degree 6, G through G_6, IS through 7, betaS through 5.
The m = 6 rows read b_6 (via E3_6 -> GS_6 -> S_6) and beta_5 (via E1_7).
Usage (repo root): swarm/sw run M309 swarm/M309/rows.py   ->  scratch/M309_ref/rows_circle_5_b5fun.json
"""
import json
import os
import sys
import time
sys.path.insert(0, "swarm/M309/review/rerun")
import boozer6 as B  # noqa: E402

t0 = time.time()
LEV = 14
TOPM = 5
beta_names = ["B10", "B01", "a20", "a11", "a02", "a30", "a21", "a12", "a03"]
G5 = [f"G5{j}" for j in range(6)]
D4 = [f"D4{j}" for j in range(5)]
FUN = G5 + D4
axis = ["k", "L", "s"]
fjets = [f"F{m}_{i}" for m in range(2, TOPM + 1) for i in range(LEV)]
fjets += [f"{nm}_{i}" for nm in FUN for i in range(LEV)]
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
for nm in FUN:
    for i in range(LEV - 1):
        r.derivatives[f"{nm}_{i}"] = g[f"{nm}_{i+1}"]
    r.last_jets.append(f"{nm}_{LEV-1}")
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
        Bs[5] = sum((g[f"G5{j}_0"]*u**(5 - j)*v**j for j in range(6)), z)          # non-QS b_5
        B2 = {d: B.series(r, Bs, Bs, d) for d in range(TOPS + 1)}
        inv = {0: r.one}
        for d in range(1, TOPS + 1):
            inv[d] = r.red(-sum((B2[j]*inv[d - j] for j in range(1, d + 1)), z))
        self.io = {2: c["j2"]*q, 4: c["j4"]*q**2}
        I = {2: c["I2"]*q, 4: c["I4"]*q**2, 6: c["I6"]*q**3}
        Ip = {0: 2*c["I2"], 2: 4*c["I4"]*q, 4: 6*c["I6"]*q**2}
        pp = {2: c["pp2"]*q, 4: c["pp4"]*q**2}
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
                4: sum((g[f"D4{j}_0"]*u**(4 - j)*v**j for j in range(5)), z)}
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
          open("scratch/M309_ref/rows_circle_5_b5fun.json", "w"), indent=0)
for m in (5,):
    for j in range(m):
        p = rows[f"c{m}{j}"]
        used = [nm for nm, e in zip(r.names, p.degrees()) if e > 0 and not nm.startswith("F")]
        fu = [nm for nm, e in zip(r.names, p.degrees()) if e > 0 and nm.startswith("F")]
        print(f"c{m}{j}: {len(p)} terms; reads {used}; f-jets {fu}")
print(f"done ({time.time() - t0:.1f} s)")
