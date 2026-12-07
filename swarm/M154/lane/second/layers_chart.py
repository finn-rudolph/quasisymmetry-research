"""M154 second derivation, step 1b: layers k0, k0+1, k0+2 of each chart equation (times c^Nc d^Nd) at h_F = argv[1] (default 0), in
residue variables.  Substitution (residue derivation d, dX = h_F - X^2):
  x -> X, l_k -> d^k L (L, u, du, ddu, ...), Z_k -> d^k A with dA = A (P - L/2), dP = v, dv = dv, ...
A is the residue of Z = T z (B = A^2).  b = beta is kept.  Output lines: name|layer index|T-exponent|polynomial (sympy syntax).
The lowest layer is the wall face of the equation; higher layers are needed for combinations whose lowest layers cancel.
"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path("swarm/M154/lane/second").resolve()))
from flint import fmpq, fmpq_mpoly_ctx
from chart_engine import build, evaluate, equations, NAMES, RING, PROF

N = 5
HV = int(sys.argv[1]) if len(sys.argv) > 1 else 0   # h_F (0 or 1)
t0 = time.time()
eng, val = build(N)
RN = ["X", "L", "u", "du", "ddu", "dddu", "ddddu", "A", "P", "v", "dv", "ddv", "dddv", "ddddv", "b"] + PROF
R2 = fmpq_mpoly_ctx.get(tuple(RN))
H = dict(zip(RN, R2.gens()))
chain = {"X": HV - H["X"] * H["X"], "L": H["u"], "u": H["du"], "du": H["ddu"], "ddu": H["dddu"], "dddu": H["ddddu"],
         "A": H["A"] * (H["P"] - fmpq(1, 2) * H["L"]), "P": H["v"], "v": H["dv"], "dv": H["ddv"], "ddv": H["dddv"],
         "dddv": H["ddddv"]}


def dres(p):
    out = R2.constant(0)
    for k, w in chain.items():
        dp = p.derivative(RN.index(k))
        if dp:
            out = out + dp * w
    return out


img = {"x": H["X"], "b": H["b"], "h": R2.constant(HV)}
lj = [H["L"], H["u"], H["du"], H["ddu"], H["dddu"], H["ddddu"]]
for k in range(6):
    img[f"l{k}"] = lj[k]
zj = [H["A"]]
for k in range(5):
    zj.append(dres(zj[-1]))
for k in range(6):
    img[f"Z{k}"] = zj[k]
for p in PROF:
    img[p] = H[p]


def conv(p):
    out = R2.constant(0)
    for ex, co in p.to_dict().items():
        t = R2.constant(co)
        for n, e in zip(NAMES, ex):
            if e:
                if n not in img:
                    raise ValueError(("jet too high", n))
                t = t * img[n] ** e
        out = out + t
    return out


def pstr(p):
    terms = []
    for ex, co in p.to_dict().items():
        t = [f"({co.p}/{co.q})" if co.q != 1 else f"({co.p})"]
        for n, e in zip(RN, ex):
            if e:
                t.append(n if e == 1 else f"{n}**{e}")
        terms.append("*".join(t))
    return " + ".join(terms) if terms else "0"


out = []
for name, monos in equations().items():
    s, Nc, Nd = evaluate(eng, val, monos)
    k0 = next(i for i, p in enumerate(s.c) if conv(p))
    for k in range(k0, min(k0 + 3, N + 1)):
        q = conv(s.c[k])
        used = sorted(n for n, e in zip(RN, [max(col) for col in zip(*q.to_dict().keys())]) if e) if q else []
        print(f"{name} layer {k} T^{s.m + k} Nc {Nc} Nd {Nd}: {len(q)} terms, variables {used} [{time.time()-t0:.1f} s]", flush=True)
        out.append(f"{name}|{k - k0}|{s.m + k}|{pstr(q)}")
Path(f"swarm/M154/lane/second/chartlayers_h{HV}.txt").write_text("\n".join(out) + "\n")
print("time %.1f s" % (time.time() - t0))
