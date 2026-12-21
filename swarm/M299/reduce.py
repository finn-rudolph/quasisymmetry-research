"""M299. Reduction of C32 and Q3 by the Q2 flow on the stratum, and the top-weight parts.

Phase space (K, S | conic; w = w0, v = w1).  Q2 gives w2 = F(K,S,w,v).  Vector field
    X = u d/dphi + v d/dw + F d/dv,   u = 2 (w + n),  d/dphi K = -S, d/dphi S = K - A.
g1 := C32 | w2 = F, w3 = XF, w4 = X^2 F          (function on phase space, affine in the six c-constants)
g2 := Q3  | ..., w5 = X^3 F
Weights:  w -> 1, v -> 2 (w_j -> j+1), everything else 0.  "top" = part of highest weight.

usage: reduce.py [full]     (without 'full' only the top-weight parts are computed)
"""
import sys, time, pickle, os
sys.path.insert(0, "swarm/M299")
import rows as R
from flint import fmpq

ring, G = R.ring, R.G
S, K, Ki, A, n, ni, wi, Ei = R.S, R.K, R.Ki, R.A, R.n, R.ni, R.wi, R.Ei
W = R.W
zero = R.zero
NM = R.NAMES
IDX = {s: i for i, s in enumerate(NM)}
WEIGHT = {f"w{j}": j + 1 for j in range(6)}
WEIGHT["wi"] = -1


def weight(mon):
    return sum(WEIGHT.get(NM[i], 0) * int(e) for i, e in enumerate(mon) if e)


def by_weight(f):
    out = {}
    for mon, cf in f.to_dict().items():
        out.setdefault(weight(mon), {})[mon] = cf
    return {wt: ring.from_dict(d) for wt, d in out.items()}


def top(f):
    bw = by_weight(f)
    wt = max(bw)
    return wt, bw[wt]


def subs_jets(f, repl):
    """Replace w2.. by the polynomials in repl (dict name -> poly)."""
    out = zero
    cache = {}
    for mon, cf in f.to_dict().items():
        t = None
        m2 = list(mon)
        for nm, val in repl.items():
            ex = int(mon[IDX[nm]])
            if ex:
                m2[IDX[nm]] = 0
                key = (nm, ex)
                if key not in cache:
                    cache[key] = R.red(val ** ex)
                t = cache[key] if t is None else t * cache[key]
        base = ring.from_dict({tuple(m2): cf})
        out += base if t is None else base * t
    return R.red(out)


def flow(Fpoly, u):
    rates = {"K": -S * u, "S": (K - A) * u, "Ki": Ki * Ki * S * u, "w0": W[1], "wi": -wi * wi * W[1], "w1": Fpoly}

    def X(f):
        return R.D(f, rates)
    return X


def reduce_rows(rows, toponly):
    q2 = rows["Q2"]
    if toponly:
        wt, q2 = top(q2)
        assert wt == 4
    cf = R.coeffs_in(q2, "w2")
    assert set(cf) == {0, 1} and cf[1] == fmpq(8, 3) * (A * A - 1) * W[0]
    F = R.red(-cf[0] * fmpq(3, 8) * Ei * wi)
    u = 2 * W[0] if toponly else 2 * (W[0] + n)
    X = flow(F, u)
    XF = X(F)
    X2F = X(XF)
    X3F = X(X2F)
    repl = {"w2": F, "w3": XF, "w4": X2F, "w5": X3F}
    c32, q3 = rows["C32"], rows["Q3"]
    if toponly:
        w1_, c32 = top(c32)
        w2_, q3 = top(q3)
        print("top weights of C32, Q3:", w1_, w2_)
    g1 = subs_jets(c32, repl)
    g2 = subs_jets(q3, repl)
    return F, X, g1, g2


def describe(name, f):
    dg = dict(zip(NM, f.degrees()))
    bw = by_weight(f)
    print(f"{name}: terms {len(f)}, deg v {dg['w1']}, deg w {dg['w0']}, deg 1/w {dg['wi']}, weights {sorted(bw)}",
          flush=True)


if __name__ == "__main__":
    rows = R.load()
    t = time.time()
    for nm in ("Q2", "C32", "Q3"):
        bw = by_weight(rows[nm])
        wt = max(bw)
        used = [v for v, d in zip(NM, bw[wt].degrees()) if d]
        print(f"{nm}: weights {sorted(bw)}; top part ({len(bw[wt])} terms) involves {used}")
    Ft, Xt, g1t, g2t = reduce_rows(rows, True)
    describe("top g1", g1t)
    describe("top g2", g2t)
    Xg1t = Xt(g1t)
    describe("top X g1", Xg1t)
    os.makedirs("scratch/M299", exist_ok=True)
    with open("scratch/M299/top.pkl", "wb") as fh:
        pickle.dump({"F": str(Ft), "g1": str(g1t), "g2": str(g2t), "Xg1": str(Xg1t)}, fh)
    print("top F =", Ft)
    print("top g1 =", g1t)
    if "full" in sys.argv[1:]:
        F, X, g1, g2 = reduce_rows(rows, False)
        print(f"full reduction: {time.time()-t:.1f} s")
        describe("g1", g1)
        describe("g2", g2)
        wt1, tp1 = top(g1)
        wt2, tp2 = top(g2)
        print("top of full g1 equals top-only g1:", tp1 == g1t, "| g2:", tp2 == g2t)
        Xg1 = X(g1)
        describe("X g1", Xg1)
        print("top of full X g1 equals top-only:", top(Xg1)[1] == Xg1t)
        # constants in the top parts
        for nm_, f in (("g1", tp1), ("g2", tp2)):
            used = [v for v, d in zip(NM, f.degrees()) if d]
            print(f"variables in top part of {nm_}:", used)
        with open("scratch/M299/reduced.pkl", "wb") as fh:
            pickle.dump({"F": str(F), "g1": str(g1), "g2": str(g2)}, fh)
