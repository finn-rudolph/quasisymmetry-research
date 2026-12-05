"""Fork E (X86 referee): own PHYSICAL multivariate chart at p = 1 (no lane chart code, no frozen speed).

Rows: X84 referee engine review/eng.py through review/c2/own_lib.raw_table; truncated ring TR from own_lib.
Everything else is written here.

Physical derivation E = t D with D from eng.py (D t = 2t(c+d-x), D x = hF - x^2 + 2bt(c-d) - b^2 t^2).
Coordinates: positions c, d (units); rates U = t Dc, V = t Dd (symbols); small n, z, A, T (weight 1 each) with
  T = t, A = t x, z = t^2 D^2 c, F = (4 - omF) A^2 / T = n + U + V - 16 U V   (n as in the lane).
E-jets C_k = t^k D^k c satisfy C_{k+1} = E C_k - 2 k lam C_k, lam = T(c+d) - A (since E t = 2 t lam).
D_2 = t^2 D^2 d is solved from C3 = 0, C_3 from W11 = 0.
A raw monomial t^i x^a (jet order j) becomes T^(i-a-j) A^a; each row is shifted so that its pure-jet part has T^0.
T^(-1) (Laurent) parts are returned separately.
"""
import pickle
import sys
import time
from collections import defaultdict
from pathlib import Path
from flint import fmpq

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(REPO / "swarm/X84/review/c2"))
from own_lib import TR, raw_table, PROFILES, solve_linear  # noqa: E402

ORD = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 3


def build(order=ORD, verbose=True):
    params = ["U", "V", "D2s", "C3s"] + PROFILES
    r = TR(["c", "d"], {"n": 1, "z": 1, "A": 1, "T": 1}, params, order)
    g = r.g
    c, d, U, V, n, z, A, T = (g[k] for k in ("c", "d", "U", "V", "n", "z", "A", "T"))
    b, hF, omF = g["b"], g["hF"], g["omF"]
    s = c + d
    lam = r.red(T * s - A)
    hh = r.red(hF + 2 * b * T * (c - d) - b * b * T * T)
    F = r.red(n + U + V - 16 * U * V)
    field = {}

    def E(f):
        out = r.zero
        for k, v in field.items():
            if v != 0:
                df = f.derivative(k)
                if df != 0:
                    out += r.red(df * v)
        return r.red(out)

    def set_field(D2, C3):
        field.clear()
        field["c"] = U
        field["d"] = V
        field["ic"] = r.red(-g["ic"] ** 2 * U)
        field["id"] = r.red(-g["id"] ** 2 * V)
        EU = r.red(z + 2 * lam * U)
        EV = r.red(D2 + 2 * lam * V)
        field["U"] = EU
        field["V"] = EV
        field["z"] = r.red(C3 + 4 * lam * z)
        field["A"] = r.red(-3 * A * A + 2 * A * T * s + T * T * hh)
        field["T"] = r.red(2 * T * lam)
        EF = r.red(F * (-4 * A + 2 * T * s) + 2 * (4 - omF) * A * T * hh)
        field["n"] = r.red(EF - EU - EV + 16 * (EU * V + U * EV))

    def jets(kmax, D2, C3):
        Cj, Dj = [c, U, z], [d, V, D2]
        if kmax >= 3:
            Cj.append(C3)
        while len(Cj) <= kmax:
            k = len(Cj) - 1
            Cj.append(r.red(E(Cj[k]) - 2 * k * lam * Cj[k]))
        while len(Dj) <= kmax:
            k = len(Dj) - 1
            Dj.append(r.red(E(Dj[k]) - 2 * k * lam * Dj[k]))
        return Cj, Dj

    def row(name, Cj, Dj):
        tab = raw_table(name)
        p0 = min(i - a - j for i, a, j, jm, pm, co in tab if a == 0)
        groups = defaultdict(lambda: [defaultdict(lambda: fmpq(0)), defaultdict(lambda: fmpq(0))])
        names = r.names
        for i, a, j, jm, pm, co in tab:
            h = i - a - j - p0
            assert h >= -1, (name, h)
            if h + a > order + (1 if h < 0 else 0):
                continue
            ex = [0] * len(names)
            if h > 0:
                ex[names.index("T")] = h
            ex[names.index("A")] = a
            for v, e in pm:
                ex[names.index(v)] += e
            groups[jm][1 if h < 0 else 0][tuple(ex)] += co
        reg, lau = r.zero, r.zero
        cache = {}

        def jetprod(jm):
            if jm not in cache:
                p = r.one
                for v, e in jm:
                    base = Cj[int(v[1:])] if v[0] == "c" else Dj[int(v[1:])]
                    for _ in range(e):
                        p = r.red(p * base)
                cache[jm] = p
            return cache[jm]
        for jm, (dr, dl) in groups.items():
            jp = jetprod(jm)
            if dr:
                reg += r.red(r.ctx.from_dict(dict(dr)) * jp)
            if dl:
                # Laurent part P / T: keep P (one extra weight allowed before division)
                lau += r.red(r.ctx.from_dict(dict(dl)) * jp, order + 1)
        return r.red(reg), lau, p0

    t0 = time.time()
    # Step 1: C3 = 0 for D2
    set_field(g["D2s"], g["C3s"])
    Cj, Dj = jets(2, g["D2s"], g["C3s"])
    C3reg, C3lau, p0 = row("C3", Cj, Dj)
    if verbose:
        print("C3 Laurent part P (row = reg + P/T):", C3lau, flush=True)
    target = r.red((4 - omF) * A * A)
    assert C3lau == target, "C3 Laurent part is not (4 - omF) A^2"
    D2, a0 = solve_linear(r, r.red(C3reg + F), "D2s")
    if verbose:
        print("C3 pivot in D2:", a0, " D2 at base:", r.subs(D2, {k: r.zero for k in ("n", "z", "A", "T")}), flush=True)
    # Step 2: W11 = 0 for C3
    set_field(D2, g["C3s"])
    Cj, Dj = jets(3, D2, g["C3s"])
    W11reg, W11lau, _ = row("W11", Cj, Dj)
    assert W11lau == 0, ("W11 Laurent", W11lau)
    C3, a1 = solve_linear(r, W11reg, "C3s")
    if verbose:
        print("W11 pivot in C3:", a1, flush=True)
    set_field(D2, C3)
    Cj, Dj = jets(6, D2, C3)
    # consistency: C3 and W11 vanish
    assert r.red(row("C3", Cj, Dj)[0] + F) == 0
    assert row("W11", Cj, Dj)[0] == 0
    rows, laur = {}, {}
    for k in ("W30", "W31", "H30", "H41", "H42"):
        rows[k], laur[k], _ = row(k, Cj, Dj)
        if verbose:
            print(k, "terms", len(rows[k]), "Laurent part P:", laur[k] if len(laur[k]) < 30 else f"{len(laur[k])} terms",
                  flush=True)
    if verbose:
        print("built in", round(time.time() - t0, 1), "s", flush=True)
    return r, rows, laur, E


if __name__ == "__main__":
    r, rows, laur, E = build()
    out = HERE / "own_rows.pkl"
    ser = {"names": r.names, "order": r.order,
           "rows": {k: [(tuple(e), (int(c.p), int(c.q))) for e, c in v.terms()] for k, v in rows.items()},
           "laur": {k: [(tuple(e), (int(c.p), int(c.q))) for e, c in v.terms()] for k, v in laur.items()}}
    J = r.red(3 * E(rows["H30"]) + rows["W31"])
    ser["rows"]["J"] = [(tuple(e), (int(c.p), int(c.q))) for e, c in J.terms()]
    out.write_bytes(pickle.dumps(ser))
    print("saved", out.name, "J terms", len(J))
    print("complete")
