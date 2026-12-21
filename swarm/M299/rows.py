"""M299. X162's rows Q2, C32, Q3 on the rigid-ellipse stratum, as polynomials.

Stratum coordinates: K and S := -K sigma = e sin(phi), on the conic  S^2 = -K^2 + 2 A K - 1  (e does not appear).
  phi' = u = 2 (w + n),   D K = -S u,   D S = (K - A) u,
  p = w a, Y = w b,  a = -S/K, b = A - 1/K,  x = n S / K.
Ring: K Ki S A n ni w0..w5 wi(=1/w0) Ei(=1/(A^2-1)) + constants.
Canonical form: Laurent polynomial in K (K*Ki = 1) times {1, S}.
"""
import sys, time, pickle, os
sys.path.insert(0, "swarm/X162")
from flint import fmpq_mpoly_ctx, fmpq_mpoly, fmpq

CONST2 = ["b20", "b11", "b02", "pp"]
CONST3 = ["c30", "c21", "c12", "c03", "I4", "j2"]
NAMES = ["S", "K", "Ki", "A", "n", "ni", "wi", "Ei"] + [f"w{i}" for i in range(6)] + ["I2"] + CONST2 + CONST3
ring = fmpq_mpoly_ctx.get(NAMES, "lex")
G = dict(zip(NAMES, ring.gens()))
S, K, Ki, A, n, ni, wi, Ei = (G[x] for x in NAMES[:8])
W = [G[f"w{i}"] for i in range(6)]
zero, one = ring.constant(0), ring.constant(1)
RELS = [S * S + K * K - 2 * A * K + 1, K * Ki - 1, n * ni - 1, W[0] * wi - 1, (A * A - 1) * Ei - 1]


def red(f):
    for _ in range(100):
        prev = f
        for r in RELS:
            f = f % r
        if f == prev:
            return f
    raise RuntimeError("red did not stabilise")


u = 2 * (W[0] + n)
RATES = {"K": -S * u, "S": (K - A) * u, "Ki": Ki * Ki * S * u, "wi": -wi * wi * W[1]}
for i in range(5):
    RATES[f"w{i}"] = W[i + 1]


def D(f, rates=RATES):
    deg = dict(zip(NAMES, f.degrees()))
    return red(sum((f.derivative(v) * r for v, r in rates.items() if deg[v] > 0), zero))


def stratum_rows():
    import cartesian as C
    r = C.raw(top=4, plateau=False)
    p0 = red(-W[0] * S * Ki)
    t0 = red(W[0] * (A - Ki))
    Pj, Tj = [p0], [t0]
    for j in range(5):
        Pj.append(D(Pj[-1]))
        Tj.append(D(Tj[-1]))
    x = n * S * Ki
    cn = C.names
    out = {}
    for name in ("Q2", "C32", "Q3"):
        f = r[name]
        used = [v for v, dg in zip(cn, f.degrees()) if dg > 0]
        # k enters only through even powers?
        sub = {"nu": n, "ni": ni, "x": x}
        for j in range(6):
            sub[f"P{j}"] = Pj[j]
            sub[f"T{j}"] = Tj[j]
        for nm in ["I2"] + CONST2 + CONST3:
            sub[nm] = G[nm]
        cache = {}
        acc, chunk = zero, zero
        for i, (mon, cf) in enumerate(f.to_dict().items()):
            t = ring.constant(fmpq(int(cf.p), int(cf.q)))
            md = {v: int(ex) for v, ex in zip(cn, mon) if int(ex)}
            kpow = md.pop("k", 0) - md.pop("ki", 0)
            assert kpow % 2 == 0, "odd power of k"
            if kpow > 0:
                t = t * K ** (kpow // 2)
            elif kpow < 0:
                t = t * Ki ** (-kpow // 2)
            for v, ex in md.items():
                key = (v, ex)
                if key not in cache:
                    cache[key] = red(sub[v] ** ex)
                t = t * cache[key]
            chunk += t
            if i % 50 == 49:
                acc += red(chunk)
                chunk = zero
        out[name] = red(acc + red(chunk))
    return out, Pj, Tj


def load():
    path = "scratch/M299/rows.pkl"
    if not os.path.exists(path):
        rows, _, _ = stratum_rows()
        os.makedirs("scratch/M299", exist_ok=True)
        with open(path, "wb") as fh:
            pickle.dump({nm: str(f) for nm, f in rows.items()}, fh)
    with open(path, "rb") as fh:
        d = pickle.load(fh)
    return {nm: fmpq_mpoly(sx, ring) for nm, sx in d.items()}


def coeffs_in(f, var):
    """dict degree -> coefficient polynomial, for a single variable name."""
    i = NAMES.index(var)
    out = {}
    for mon, cf in f.to_dict().items():
        dg = int(mon[i])
        m2 = list(mon)
        m2[i] = 0
        out.setdefault(dg, {})[tuple(m2)] = cf
    return {dg: ring.from_dict(dd) for dg, dd in out.items()}


if __name__ == "__main__":
    t = time.time()
    rows, Pj, Tj = stratum_rows()
    print(f"built in {time.time()-t:.1f} s")
    os.makedirs("scratch/M299", exist_ok=True)
    with open("scratch/M299/rows.pkl", "wb") as fh:
        pickle.dump({nm: str(f) for nm, f in rows.items()}, fh)
    for nm, f in rows.items():
        deg = dict(zip(NAMES, f.degrees()))
        print(nm, "terms", len(f), {v: d for v, d in deg.items() if d})
    top = {"Q2": "w2", "C32": "w4", "Q3": "w5"}
    for nm, f in rows.items():
        cf = coeffs_in(f, top[nm])
        print(nm, "coefficient of", top[nm], ":", cf[1], "| degrees present", sorted(cf))
    print("\nQ2 on the stratum:\n", rows["Q2"])
    for nm in ("C32", "Q3"):
        print(f"\n{nm}: coefficients of the affine constants")
        for cst in CONST3:
            cf = coeffs_in(rows[nm], cst)
            assert set(cf) <= {0, 1}
            print("  ", cst, ":", cf.get(1, zero))
