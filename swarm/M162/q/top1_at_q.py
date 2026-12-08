"""M162: the top-1 velocity layer of the chart field and rows at the point q (a = 1, u = v = eta = 0), and its first
derivatives in u, v, eta there: which profile constants occur (after lFG = (k - omF omG)/2, omF = 4 + g)?
Chart files: swarm/M146/attach/rows/{field.txt, rows_chart.txt}.
Usage: swarm/sw run M162 swarm/M162/q/top1_at_q.py
"""
import re
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
DIR = ROOT / "swarm/M146/attach/rows"
CONST = ["hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
VN = ["t", "c", "d", "a", "u", "v", "e", "ti", "ci", "di", "dl"] + CONST + ["k", "g"]
cx = fmpq_mpoly_ctx.get(tuple(VN))
GX = dict(zip(VN, cx.gens()))
VW = dict(a=1, u=1, v=1, e=2)
iv = {n: VN.index(n) for n in VW}


def polys(path):
    out = {}
    for line in path.read_text().splitlines():
        mm = re.match(r"poly (\w+) = (.*);\s*$", line)
        if mm:
            out[mm.group(1)] = mm.group(2)
    return out


def parse(body):
    out = cx.constant(0)
    for tm in re.findall(r"[+-]?[^+-]+", body.replace(" ", "")):
        m = cx.constant(-1 if tm.startswith("-") else 1)
        for fac in tm.lstrip("+-").split("*"):
            if re.fullmatch(r"\d+(/\d+)?", fac):
                nd = fac.split("/")
                m *= fmpq(int(nd[0]), int(nd[1]) if len(nd) > 1 else 1)
            else:
                v_, _, e_ = fac.partition("^")
                m *= GX[v_] ** (int(e_) if e_ else 1)
        out += m
    return out


SUB = [GX["g"] + 4 if n == "omF" else (GX["k"] - (GX["g"] + 4) * GX["omG"]) * fmpq(1, 2) if n == "lFG" else GX[n]
       for n in VN]
P = dict(polys(DIR / "field.txt"))
P.update(polys(DIR / "rows_chart.txt"))
for name, body in P.items():
    if name == "A":
        continue
    p = parse(body).compose(*SUB)
    vd = lambda m: sum(VW[n] * m[j] for n, j in iv.items())
    top = max(vd(m) for m in p.monoms())
    lay = {}
    for m, c in zip(p.monoms(), p.coeffs()):
        if vd(m) == top - 1:
            # order in (u, v, e) at the point a = 1: 0 = value at q, 1 = first derivatives
            o = m[iv["u"]] + m[iv["v"]] + m[iv["e"]]
            cs = "*".join(f"{n}^{m[VN.index(n)]}" if m[VN.index(n)] > 1 else n
                          for n in CONST + ["k", "g"] if m[VN.index(n)]) or "1"
            lay.setdefault(min(o, 2), set()).add(cs)
    print(f"{name}: top-1 at q: {sorted(lay.get(0, []))}; first order in (u,v,e): {sorted(lay.get(1, []))}",
          flush=True)
