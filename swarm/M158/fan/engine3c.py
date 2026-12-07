"""M158 engine 3: the quadrupole charts c, d, c0, d0 from ENGINE 1's exact raw rows (rows_exact_raw.pkl: X78's face
engine, polynomials in x, l_k = D^k l, Z_j = D^j Z with Z = T z), by substitution, as a second engine for engine2c.py
(which evaluates the frame rows of M157's section K = 1).  Nothing is shared with engine2c.py or engine2.py.

Chart q (q = c or d): primary x = T^-m xi (no jets; D x from the field h - x^2 + b t z), l = T^-d lam0 and q = T^-g kap0
(Euler jets lam_j, kap_j: D v_j = -(1/2) T^-d lam0 v_(j+1)); the derived z = s (4 q - 2 x + l) - b t, s = +1 for c,
-1 for d (from c + d = x - l/2, z = 2(c - d) - b t); x == 0 in the charts c0, d0.  Then Z_0 = T z, Z_(j+1) = D Z_j,
l_(k+1) = D l_k, and D(T^-o P) = (o/2) T^-d lam0 T^-o P + T^-o D(P) (D T = -(l/2) T).  Every row monomial
T^k x^a prod l_i^b_i prod Z_j^c_j is expanded exactly (jets kept), grouped by key (c0, cm, cd, cg) (pole order
c0 + cm m + cd d + cg g), and the limit is taken per key at the end (xi -> X, lam0 -> L, kap0 -> Z, jets -> 0).
Comparison: for each raw row, engine2c.py's groups (raw) must equal these up to one offset of c0, factor 1.
Usage: swarm/sw run M158 swarm/M158/fan/engine3c.py [charts] [rows]
"""
import sys
import time

from flint import fmpq, fmpq_mpoly_ctx

sys.path.insert(0, "swarm/M158/fan")
import fanlib as FL

T0 = time.time()
NJ = 9
PROF = FL.PROF
V3 = ["xi"] + [f"lam{j}" for j in range(NJ + 1)] + [f"kap{j}" for j in range(NJ + 1)] + ["m", "d", "w", "b", "h"] + PROF
R3 = fmpq_mpoly_ctx.get(tuple(V3), "lex")
G3 = dict(zip(V3, R3.gens()))
ZERO = R3.constant(0)
IX = {n: i for i, n in enumerate(V3)}


def add(A, B, s=1):
    out = dict(A)
    for k, v in B.items():
        out[k] = out.get(k, ZERO) + v * s
    return {k: v for k, v in out.items() if v != 0}


def mul(A, B):
    out = {}
    for k1, v1 in A.items():
        for k2, v2 in B.items():
            k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2], k1[3] + k2[3])
            out[k] = out.get(k, ZERO) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def setup(chart):
    s = 1 if chart in ("c", "c0") else -1
    xzero = chart.endswith("0")
    lam0, kap0, xi, b, h = G3["lam0"], G3["kap0"], G3["xi"], G3["b"], G3["h"]
    x = {} if xzero else {(0, 1, 0, 0): xi}
    ell = {(0, 0, 1, 0): lam0}
    q = {(0, 0, 0, 1): kap0}
    # z = s (4 q - 2 x + l) - b t
    z = add(add({k: 4 * s * v for k, v in q.items()}, {k: -2 * s * v for k, v in x.items()}),
            {k: s * v for k, v in ell.items()})
    z = add(z, {(-2, 0, 0, 0): -b})
    Dx = add(add({(0, 0, 0, 0): h}, mul(x, x), -1), mul({(-2, 0, 0, 0): b}, z))
    # D xi = T^m D x - (m/2) T^-d lam0 xi
    DXI = add({(k[0], k[1] - 1, k[2], k[3]): v for k, v in Dx.items()},
              {(0, 0, 1, 0): -G3["m"] * lam0 * xi * fmpq(1, 2)})

    def D(A):
        out = {}

        def put(k, v):
            out[k] = out.get(k, ZERO) + v
        for k, P in A.items():
            o = R3.constant(k[0]) + k[1] * G3["m"] + k[2] * G3["d"] + k[3] * G3["w"]
            kd = (k[0], k[1], k[2] + 1, k[3])
            put(kd, o * lam0 * P * fmpq(1, 2))
            degs = P.degrees()
            for st in ("lam", "kap"):
                for j in range(NJ + 1):
                    if degs[IX[f"{st}{j}"]] > 0:
                        assert j < NJ, "jet order exceeded"
                        put(kd, -P.derivative(f"{st}{j}") * lam0 * G3[f"{st}{j+1}"] * fmpq(1, 2))
            if degs[IX["xi"]] > 0:
                dP = P.derivative("xi")
                for kk, vv in DXI.items():
                    put((k[0] + kk[0], k[1] + kk[1], k[2] + kk[2], k[3] + kk[3]), dP * vv)
        return {k: v for k, v in out.items() if v != 0}

    Z0 = mul({(-1, 0, 0, 0): R3.constant(1)}, z)
    ZJ, LJ = [Z0], [ell]
    for j in range(1, 7):
        ZJ.append(D(ZJ[-1]))
        LJ.append(D(LJ[-1]))
    return x, LJ, ZJ


def limsub():
    out = []
    for n in V3:
        if n == "xi":
            out.append(FL.G["X"])
        elif n == "lam0":
            out.append(FL.G["L"])
        elif n == "kap0":
            out.append(FL.G["Z"])
        elif n[:3] in ("lam", "kap"):
            out.append(FL.CTX.constant(0))
        else:
            out.append(FL.G[n])
    return out


def groups(chart, rows, names, raw):
    x, LJ, ZJ = setup(chart)
    ix = names.index("x")
    lidx = {i: names.index(f"l{i}") for i in range(9)}
    zidx = {j: names.index(f"Z{j}") for j in range(9)}
    other = [(names.index(n), G3[n]) for n in ["b", "h"] + PROF]
    cache = {(): {(0, 0, 0, 0): R3.constant(1)}}
    base = {"x": x}
    for i, Li in enumerate(LJ):
        base[f"l{i}"] = Li
    for j, Zj in enumerate(ZJ):
        base[f"Z{j}"] = Zj

    def prod(keys):
        keys = tuple(sorted(keys))
        if keys not in cache:
            cache[keys] = mul(prod(keys[:-1]), base[keys[-1]])
        return cache[keys]
    sub = limsub()
    out = {}
    for r in rows:
        tot = {}
        for (k, ex), co in raw[r].items():
            fac = []
            if ex[ix]:
                fac += ["x"] * ex[ix]
            for i in range(9):
                fac += [f"l{i}"] * ex[lidx[i]]
            for j in range(9):
                fac += [f"Z{j}"] * ex[zidx[j]]
            if "x" in fac and not x:
                continue
            cst = R3.constant(fmpq(co.numerator, co.denominator))
            for idx, gen in other:
                if ex[idx]:
                    cst = cst * gen ** ex[idx]
            for kk, P in prod(fac).items():
                key = (kk[0] - k, kk[1], kk[2], kk[3])
                tot[key] = tot.get(key, ZERO) + P * cst
        lim = {}
        for key, P in tot.items():
            if P == 0:
                continue
            L_ = P.compose(*sub, ctx=FL.CTX)
            if L_ != 0:
                lim[key] = L_
        out[r] = lim
        if len(cache) > 4000:
            cache.clear()
            cache[()] = {(0, 0, 0, 0): R3.constant(1)}
    return out


if __name__ == "__main__":
    charts = sys.argv[1].split(",") if len(sys.argv) > 1 else ["c", "d", "c0", "d0"]
    rows = sys.argv[2].split(",") if len(sys.argv) > 2 else ["C3", "L4_W11", "L5_W12", "L5_W21"]
    names, raw = FL.load_rows("scratch/M158/rows_exact_raw.pkl")
    import engine2c as E2C
    allok = True
    for ch in charts:
        G3e = groups(ch, rows, names, raw)
        for r in rows:
            E2C.POL[r] = [(r, 1)]
        G2e = E2C.groups(ch, rows, log=lambda s_: None)
        for r in rows:
            a = G3e[r]
            b_ = {k: v for k, v in G2e[r].items() if v != 0}
            found = None
            for o in range(-8, 9):
                if {(k[0] + o,) + tuple(k[1:]): v for k, v in a.items()} == b_:
                    found = o
                    break
            allok &= found is not None
            print(f"[{ch}] {r:7s} engine 3: {len(a)} nonzero groups; engine2c: {len(b_)}; "
                  f"equal: {found is not None} (offset {found})  [{time.time()-T0:.0f} s]", flush=True)
    print("ENGINE 3 = ENGINE 2c ON ALL RAW ROWS" if allok else "DISAGREEMENT")
