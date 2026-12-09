"""M173: export the inputs of M153's route A (M152 alt. 2, branch W0 != 0, q != 0) for pilot P3.

Reads M152's intermediate `scratch/M152/nz_resV.pkl` exactly as `swarm/M153/modchain.py` does (the same parse, W0-power
and q-power stripping, primitive integer part), and writes scratch/M173/sylv/inputs.json with
  B[k] (k = 3P, 34, 45): dense integer coefficients, B[k][i][e] = coefficient of U^i W0^e;
  R[a_b] (exact Res_U over Z, flint): dense integer coefficients in W0 (index = power), for (3P,34) and (3P,45);
  the Sylvester order and the row-max W0-degree bound of each pair.
Run: SW_TIMEOUT=900 swarm/sw run M173 swarm/M173/pilot/export_sylv.py
"""
import json
import math
import pickle
import re
import sys
import time
from pathlib import Path

import flint

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "scratch/M173/sylv"
OUT.mkdir(parents=True, exist_ok=True)
T0 = time.time()
d = pickle.load(open(ROOT / "scratch/M152/nz_resV.pkl", "rb"))
qctx = flint.fmpq_mpoly_ctx.get(("U", "W0"), ordering="lex")
zctx = flint.fmpz_mpoly_ctx.get(("U", "W0"), ordering="lex")


def parse(s):  # as swarm/M153/modchain.py
    s = s.replace(" ", "").replace("**", "^")
    out = {}
    for tm in re.findall(r"[+-]?[^+-]+", s):
        m = re.fullmatch(r"([+-]?)(\d+(?:/\d+)?)?\*?(.*)", tm)
        c = flint.fmpq(m.group(2)) if m.group(2) else flint.fmpq(1)
        if m.group(1) == "-":
            c = -c
        e = [0, 0]
        if m.group(3):
            for f in m.group(3).split("*"):
                v, _, k = f.partition("^")
                e[{"U": 0, "W0": 1}[v]] += int(k) if k else 1
        out[tuple(e)] = out.get(tuple(e), flint.fmpq(0)) + c
    return qctx.from_dict(out)


def to_z(f):  # as swarm/M153/modchain.py
    dd = f.to_dict()
    den = 1
    for c in dd.values():
        den = den * int(c.q) // math.gcd(den, int(c.q))
    zi = {e: int(c.p) * (den // int(c.q)) for e, c in dd.items()}
    g = 0
    for v in zi.values():
        g = math.gcd(g, v)
    return zctx.from_dict({e: v // g for e, v in zi.items()})


U, W0 = qctx.gens()
q = 160 * U ** 2 - 1262 * U + 2491
B, dense = {}, {}
for k in ("3P", "34", "45"):
    f = parse(d[k])
    m = min(e[1] for e in f.to_dict())
    f = qctx.from_dict({(e[0], e[1] - m): c for e, c in f.to_dict().items()})
    while True:
        a, r = divmod(f, q)
        if r != 0:
            break
        f = a
    B[k] = to_z(f)
    du, dw = B[k].degrees()
    arr = [[0] * (dw + 1) for _ in range(du + 1)]
    for (i, e), c in B[k].to_dict().items():
        arr[i][e] = int(c)
    dense[k] = arr
    print(f"B_{k}: {len(B[k])} terms, degrees (U, W0) = {(du, dw)}", flush=True)

out = {"B": dense, "R": {}, "order": {}, "rowmax": {}}
for a, b in (("3P", "34"), ("3P", "45")):
    t0 = time.time()
    r = B[a].resultant(B[b], "U")
    dd = {e[1]: int(c) for e, c in r.to_dict().items()}
    hi = max(dd)
    out["R"][f"{a}_{b}"] = [dd.get(i, 0) for i in range(hi + 1)]
    m, n = len(dense[a]) - 1, len(dense[b]) - 1
    # row-max bound: n rows carry B_a's coefficients (max W0-degree over i), m rows carry B_b's
    rmax = n * (len(dense[a][0]) - 1) + m * (len(dense[b][0]) - 1)
    out["order"][f"{a}_{b}"] = m + n
    out["rowmax"][f"{a}_{b}"] = rmax
    bits = max(abs(c).bit_length() for c in dd.values())
    print(f"Res_U(B_{a}, B_{b}): order {m + n}, degree {hi}, order at 0 {min(dd)}, row-max bound {rmax}, "
          f"max coefficient {bits} bits, {time.time() - t0:.1f} s", flush=True)
(OUT / "inputs.json").write_text(json.dumps(out))
print(f"DONE {time.time() - T0:.1f} s", flush=True)
