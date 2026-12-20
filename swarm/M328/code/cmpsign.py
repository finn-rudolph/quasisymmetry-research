"""M328. Are the sign '-' residual curves (T = j tau, g = -tau^2) the sign '+' curves (g = T^2), up to a scalar?
usage: cmpsign.py plus_elim0.pkl minus_elim0.pkl  (labels matched in order)"""
import sys, pickle
from flint import fmpq_mpoly_ctx, fmpq


def to_g(path, sgn):
    d = pickle.load(open(path, "rb")); names = d["vars"]
    ti, ni, hi, bi, Ii = [names.index(v) for v in (names[0], "n", "h", "b02", "I4")]
    Rg = fmpq_mpoly_ctx.get(["g", "mu", "b", "J"])
    out = []
    for lab, qd in d["res"]:
        tmin = min(m[ti] for m in qd)
        dd = {}
        for m, c in qd.items():
            e = m[ni] - m[hi] - m[Ii]
            k = (m[ti] - tmin) // 2
            key = (k, e // 4, m[bi], m[Ii])
            dd[key] = dd.get(key, fmpq(0)) + fmpq(*c) * (sgn ** k)
        out.append((lab, Rg.from_dict({kk: v for kk, v in dd.items() if v})))
    return out


A, B = to_g(sys.argv[1], 1), to_g(sys.argv[2], -1)
for (la, fa), (lb, fb) in zip(A, B):
    m = max(fa.to_dict())
    r = fb.to_dict().get(m)
    same = r is not None and fa * r == fb * fa.to_dict()[m]
    print(la, lb, "equal up to scalar:", same, "ratio", (r / fa.to_dict()[m]) if r else None)
