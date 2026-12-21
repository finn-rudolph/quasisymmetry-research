"""M328. The 21 two-end system as ONE end with complex jets and real profiles (Weil restriction), over Q.

The two-end system of M297 (jets at P, free jets at Pbar, j -> -j, T' = sT) is, after the invertible
linear change x = a + j b, x' = a - j b (a = (x+x')/2, b = (x-x')/(2j)), exactly
   Re F := (F(P)+F(Pbar))/2 = Re_j F(a + j b),   Im F := (F(P)-F(Pbar))/(2j) = Im_j F(a + j b)
for real T (sign +, g>0).  For sign - (g<0) we put T = j*tau, T' = -T = conj(T); same identity.
build(N, rows, sign) -> ring Q[T or tau, n, h, profiles, Xr_i, Xi_i, Ur_i, ...] and dict label -> poly.
"""
import sys, time
sys.path.insert(0, "swarm/M297/code")
sys.path.insert(0, ".")
from local import expand, PROF
from flint import fmpq_mpoly_ctx


def build(N, ROWS="QCMN", sign="+", verbose=False):
    unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"]
    vars_ = ["j", "T", "n", "h"] + PROF + unk
    R = fmpq_mpoly_ctx.get(vars_)
    G = dict(zip(vars_, R.gens()))
    t0 = time.time()
    S, eqs = expand(R, G, N, rows=ROWS, pairs={}, verbose=verbose)
    if verbose:
        print("expanded %.1fs" % (time.time() - t0), flush=True)
    real = [f"{u}{p}" for u in unk for p in "ri"]
    tv = "T" if sign == "+" else "tau"
    vr = ["j", tv, "n", "h"] + PROF + real
    Rc = fmpq_mpoly_ctx.get(vr)
    Gc = dict(zip(vr, Rc.gens()))
    jj = Gc["j"]
    sub = []
    for v in vars_:
        if v in unk:
            sub.append(Gc[v + "r"] + jj * Gc[v + "i"])
        elif v == "T":
            sub.append(Gc["T"] if sign == "+" else jj * Gc["tau"])
        else:
            sub.append(Gc[v])
    Rf = fmpq_mpoly_ctx.get(vr[1:])
    names = vr
    rel = [jj * jj + 1, Gc["n"] * Gc["h"] - 1]

    def red(f):
        for p in rel:
            f = f % p
        return f

    def split(f):
        g = red(f.compose(*sub))
        re_, im_ = {}, {}
        for mono, c in g.to_dict().items():
            key = tuple(mono[1:])
            (im_ if mono[0] == 1 else re_)[key] = c
        return Rf.from_dict(re_), Rf.from_dict(im_)

    out = {}
    for s in ["R"] + list(ROWS):
        for m, f in enumerate(eqs[s]):
            if not f:
                continue
            a, b = split(f)
            if a:
                out[f"{s}{m}r"] = a
            if b:
                out[f"{s}{m}i"] = b
    return Rf, out


def todict(f):
    return {tuple(map(int, m)): (int(c.p), int(c.q)) for m, c in f.to_dict().items()}


def fromdict(R, d):
    from flint import fmpq
    return R.from_dict({m: fmpq(p, q) for m, (p, q) in d.items()})


def load(path):
    import pickle
    d = pickle.load(open(path, "rb"))
    R = fmpq_mpoly_ctx.get(d["vars"])
    return R, {k: fromdict(R, v) for k, v in d["eqs"].items()}


if __name__ == "__main__":
    import pickle
    N, rows, sign = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    t0 = time.time()
    Rf, out = build(N, rows, sign, verbose=True)
    print("built %.1fs" % (time.time() - t0))
    for k, f in out.items():
        print(k, len(f), [v for v, d in zip(Rf.names(), f.degrees()) if d][:40])
    pickle.dump({"vars": list(Rf.names()), "eqs": {k: todict(f) for k, f in out.items()}},
                open(f"scratch/M328R_weil_N{N}_{rows}_{sign}.pkl", "wb"))
