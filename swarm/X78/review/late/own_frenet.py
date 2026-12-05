"""Late X78 referee: own normalized Frenet rows C, W, W30, W31 as differential polynomials in t, x, s, y, b and jets.

Frenet section of own_core (K = Kb = 1/T, T^2 = t). s = c + d, y = c - d, b = beta. Each raw row is multiplied by T^top
(top = its highest power of 1/T) and written in t = T^2. W30 = L5_W12 + L5_W21, W31 = L5_W21 - L5_W12 (polarization),
W = L4_W11, all divided by i. The derivation on the t-ring: Dt = 2t(s - x), Dx = hF - x^2 + 2 b t y - b^2 t^2,
D s_j = s_{j+1}, D y_j = y_{j+1}.
"""
from flint import fmpq_mpoly_ctx
from own_core import PARAMS, PR, laurent_terms, raw_rows, evaluate_row

MAXJET = 10
TNAMES = ["t", "x", "s", "y", "b"] + [f"s{j}" for j in range(1, MAXJET + 1)] + [f"y{j}" for j in range(1, MAXJET + 1)] \
    + PARAMS


def build(names=("C3", "L4_W11", "W30", "W31")):
    R = PR(["T", "x", "s", "y", "b"] + [f"s{j}" for j in range(1, MAXJET + 1)] + [f"y{j}" for j in range(1, MAXJET + 1)]
           + PARAMS, inverses=("T",))
    T, Ti, x, s, y, b = R["T"], R.inv_of("T"), R["x"], R["s"], R["y"], R["b"]
    t = T**2
    R.set_log("T", s - x)
    R.field["x"] = R["hF"] - x**2 + 2*b*t*y - b**2*t**2
    for k in ("s", "y"):
        R.field[k] = R[f"{k}1"]
        for j in range(1, MAXJET):
            R.field[f"{k}{j}"] = R[f"{k}{j+1}"]
    sp_ = b*t - y
    env = {"K0": Ti, "Kb0": Ti, "u0": T, "ub0": T, "g0": R.reduce((x + b*t)*Ti), "gb0": R.reduce((x - b*t)*Ti)}
    for p in PARAMS:
        env[p] = R[p]
    P, Pb = (s + y)*R.c("1/2"), (s - y)*R.c("1/2")
    for j in range(7):
        env[f"Q{j}"], env[f"Qb{j}"] = P, Pb
        P, Pb = R.reduce(R.D(P) + 2*sp_*P), R.reduce(R.D(Pb) - 2*sp_*Pb)
    raw = raw_rows()
    combos = {"C3": [(1, "C3")], "L4_W11": [(1, "L4_W11")], "W30": [(1, "L5_W12"), (1, "L5_W21")],
              "W31": [(-1, "L5_W12"), (1, "L5_W21")]}
    Rt = fmpq_mpoly_ctx.get(tuple(TNAMES))
    iT = R.names.index("T")
    out = []
    for nm in names:
        f = R.zero
        for k, rn in combos[nm]:
            f += k*evaluate_row(R, raw[rn], env)
        terms = laurent_terms(R, R.reduce(f))
        low = min(e[iT] for e in terms)
        d = {}
        for e, co in terms.items():
            k = e[iT] - low
            assert k % 2 == 0, (nm, k)
            ee = [k//2] + list(e[1:len(TNAMES)])
            d[tuple(ee)] = co
        out.append((nm, Rt.from_dict(d), -low))
    return Rt, out


def tfield(Rt):
    G = dict(zip(TNAMES, Rt.gens()))
    t, x, s, y, b = (G[k] for k in ("t", "x", "s", "y", "b"))
    fld = {"t": 2*t*(s - x), "x": G["hF"] - x**2 + 2*b*t*y - b**2*t**2}
    for k in ("s", "y"):
        fld[k] = G[f"{k}1"]
        for j in range(1, MAXJET):
            fld[f"{k}{j}"] = G[f"{k}{j+1}"]
    return G, fld


def Dt_ring(Rt, fld, f):
    out = Rt.constant(0)
    for k, v in fld.items():
        df = f.derivative(TNAMES.index(k))
        if df != 0:
            out += df*v
    return out


if __name__ == "__main__":
    import sys
    from pathlib import Path
    Rt, rows = build()
    for nm, f, top in rows:
        print(nm, "normalized by kappa^%d" % top, "terms", len(f))
    if "--compare-lane" in sys.argv:
        # comparison only: the lane's generator (X75 alt1_faces via X78 irregular_jets)
        sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
        import irregular_jets as IJ
        _, lane = IJ.exact_rows(("C3", "L4_W11", "W30", "W31"))
        perm = [list(IJ.NAMES).index(n) for n in TNAMES]
        for (nm, f, top), lf in zip(rows, lane):
            mine = f.to_dict()
            theirs = {tuple(int(e[i]) for i in perm): c for e, c in lf.to_dict().items()}
            mine = {tuple(int(v) for v in e): c for e, c in mine.items()}
            print(nm, "own == lane:", mine == theirs, "| own terms", len(mine), "lane terms", len(theirs))
