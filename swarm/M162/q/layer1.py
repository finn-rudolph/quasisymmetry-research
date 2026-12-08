"""M162: the first h-layer of the residual algebra at q, all profiles symbolic, k free.
Weights (wz, wh) = (1, 40): the cut at weight N keeps exactly the h^0 terms through z^N.  Prints, for the h^0 parts
(= first velocity layer below the boundary, since rows are h (A + B x)) of At_i = A_i + B_i s1/2 (invariant under
x -> x + eps and x -> lambda x), of B_i and of s0, s1, disc: the profile parameters that occur and their z-powers.
Usage: swarm/sw run M162 swarm/M162/q/layer1.py [N] [C0 D0]
"""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89/review"))
import indep_face as IF  # noqa: E402
from indep_rows import rows as export  # noqa: E402

a = [int(x) for x in sys.argv[1:]]
N = a[0] if a else 14
C0, D0 = (a[1], a[2]) if len(a) >= 3 else (3, 5)
wz, wh = 1, 40
t0 = time.time()
R = export(None, log=lambda s: None)
rows = IF.line_rows_symbolic(R, C0, D0, False)
names = IF.CTX.names()
params = names[2:]
s = IF.Solver(rows, wz, wh, N + wh)
vals, AB = s.solve((0, 3, 6))
(v0, v1), (e0, e1), (s0, s1) = vals
print(f"line (1,{C0},{D0}); h^0 layer through z^{N} [{time.time()-t0:.0f}s]", flush=True)


def h0(p):
    return IF.CTX.from_dict({m: c for m, c in zip(p.monoms(), p.coeffs()) if m[1] == 0 and m[0] <= N})


def report(name, p):
    occ = {}
    for m in p.monoms():
        cs = "*".join(f"{nm}^{m[2 + j]}" if m[2 + j] > 1 else nm for j, nm in enumerate(params) if m[2 + j]) or "1"
        occ.setdefault(cs, []).append(int(m[0]))
    print(f"{name}: " + "; ".join(f"{c}: z^{sorted(set(v))}" for c, v in sorted(occ.items())), flush=True)
    return {c for c in occ if c != "1"}


for nm, p in (("s0", s0), ("s1", s1), ("disc", s1 * s1 + 4 * s0)):
    report(f"{nm}(z,0)", h0(s.cut(p, N)))
bad = set()
for i in sorted(AB):
    A, B = AB[i]
    At = h0(s.cut(A + B * s1 * IF.fmpq(1, 2), N))
    cs = report(f"At{i}(z,0)", At)
    bad |= {c for c in cs if not set(x.split("^")[0] for x in c.split("*")) <= {"g", "k"}}
    report(f"B{i}(z,0)", h0(s.cut(B, N)))
print("At_i(z,0) only g, k for all i through z^%d:" % N, not bad, sorted(bad), f"[{time.time()-t0:.0f}s]")
# at g = 0: is At_i(z,0) exactly c_i k z^5 ?
ig = params.index("g") + 2
ik = params.index("k") + 2
okg0 = True
for i in sorted(AB):
    A, B = AB[i]
    At = h0(s.cut(A + B * s1 * IF.fmpq(1, 2), N))
    at0 = {m: c for m, c in zip(At.monoms(), At.coeffs()) if m[ig] == 0}
    shape = sorted((int(m[0]), int(m[ik]), int(sum(m[2:]) - m[ik])) for m in at0)
    if at0 and shape != [(5, 1, 0)]:
        okg0 = False
        print(f"   At{i}(z,0) at g = 0 has terms (z-power, k-degree, other-degree) {shape}")
print(f"At_i(z,0) at g = 0 equals c_i k z^5 for every residual row i (c_i rational, possibly 0), through z^{N}:", okg0)
