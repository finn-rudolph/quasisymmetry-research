"""M162: where each profile constant first enters the local algebra at q (X89 sections 4-5), symbolic profiles.

Uses the X89 referee's own implementation (swarm/X89/review/indep_face.py: rows from X88's raw.py, chart a = 1,
radial line (1,C0,D0)/z, quadratic algebra x^2 = s0 + s1 x over Q[params][[z,h]], weighted Newton steps).
For each quantity and each profile parameter p, prints the lowest (wz,wh)-weight of a monomial containing p.
Quantities: the algebra coordinates v0,v1,e0,e1,s0,s1; disc = s1^2 + 4 s0; A_i, B_i (row_i/h = A_i + B_i x);
the norms N_i = A_i^2 + s1 A_i B_i - s0 B_i^2 (F = N_1) and the minors D_1j.
Translation x -> x + eps changes v0,e0,s0,s1,A_i only; B_i, v1, e1, disc, N_i, D_ij are invariant.
Usage: swarm/sw run M162 swarm/M162/q/enter.py [kzero] [C0 D0]
"""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89/review"))
import indep_face as IF  # noqa: E402
from indep_rows import rows as export  # noqa: E402

args = sys.argv[1:]
kzero = "kzero" in args
nums = [int(a) for a in args if a.lstrip("-").isdigit()]
C0, D0 = nums if nums else (3, 5)
wz, wh, fw, dw = (2, 3, 24, 21) if kzero else (4, 5, 40, 35)
TOP = fw + wh
t0 = time.time()
R = export(None, log=lambda s: None)
rows = IF.line_rows_symbolic(R, C0, D0, kzero)
names = IF.CTX.names()
print(f"line (1,{C0},{D0}), weights ({wz},{wh}), {'k = 0' if kzero else 'k free'}; ring {names}; top {TOP} "
      f"[{time.time()-t0:.0f}s]", flush=True)
s = IF.Solver(rows, wz, wh, TOP)
vals, AB = s.solve((0, 3, 6))
print(f"solved [{time.time()-t0:.0f}s]", flush=True)
(v0, v1), (e0, e1), (s0, s1) = vals
cut = lambda p, n=TOP - wh: s.cut(p, n)
Q = {"v0": v0, "v1": v1, "e0": e0, "e1": e1, "s0": s0, "s1": s1, "disc": cut(s1 * s1 + 4 * s0, TOP)}
for i in sorted(AB):
    Q[f"A{i}"], Q[f"B{i}"] = AB[i]
for i in (1, 2, 4, 7):
    A, B = AB[i]
    Q[f"N{i}"] = cut(A * A + s1 * A * B - s0 * B * B)
A1, B1 = AB[1]
for j in sorted(AB):
    if j != 1:
        A, B = AB[j]
        Q[f"D1{j}"] = cut(A1 * B - A * B1)
params = names[2:]


def lowest(p):
    """lowest weight overall and, per parameter, lowest weight of a monomial containing it"""
    if p == 0:
        return None, {}
    w_all = min(wz * m[0] + wh * m[1] for m in p.monoms())
    out = {}
    for m in p.monoms():
        w = wz * m[0] + wh * m[1]
        for j, nm in enumerate(params):
            if m[2 + j] and (nm not in out or w < out[nm]):
                out[nm] = w
    return w_all, out


for name, p in Q.items():
    w_all, d = lowest(p)
    print(f"{name:5s} lowest {w_all}: " + ", ".join(f"{k}:{v}" for k, v in sorted(d.items(), key=lambda kv: kv[1])),
          flush=True)
print(f"done [{time.time()-t0:.0f}s]")
