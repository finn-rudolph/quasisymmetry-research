#!/usr/bin/env python3
"""M157 brief writer, first test: the raw W11 row (division-free) at a type-(iii) pole, against M155's De.

Question (M155 REVIEW, Important 2): at a type-(iii) pole the lowest coefficient of M155's cleared residual De
carries the factor (2X0-W0)(2X0+W0), i.e. S = 4, where one Frenet quadrupole c or d has no pole.  Is that factor
in the row W11 itself, or only in De?

X88's raw.py (ACCEPTED) sections the raw row L4_W11 (swarm/X73/brief/res_L45.json) at K = 1 and solves it for
D(eta) by the pivot 32cd (`check_pivots(W, "r3", (cd, 16))`, `deta = -ci*di*W/32`).  So De (cleared by c^2 d^2 t^2)
should be c d t^g * W11 / 32 up to the C3 residual, and the factor c0 d0 would be the pivot, not a branch.

Here: the raw W11 in twisted jets (Q_j = t*c_[j], Qb_j = d_[j]/t, no division by c or d), evaluated in the M155
referee's own engine (swarm/M155/review/engine.py) at the type-(iii) chart t = p^2, x = X/p, l = M/p, w = W/p;
its lowest coefficients are compared with De's and factored.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X88"))
sys.path.insert(0, str(ROOT / "swarm/M155/review"))
import raw                                   # noqa: E402  X88's sectioning (ACCEPTED)
from engine import Eng, CONSTS, load_twisted  # noqa: E402  M155 referee's series engine
from flint import fmpq_mpoly_ctx, fmpq        # noqa: E402

NAMEMAP = {"delta": "dl"}


def twisted(rowname):
    """raw row -> polynomial string in t,c,d,a,C_j,E_j and constants (t cleared); returns (string, t-shift g)"""
    charge, terms = raw.row(rowname)
    out = []
    tmin = 0
    for mon, co in terms:
        p = dict(mon)
        cj, ej = {}, {}
        for k in list(p):
            if k == "u":
                cj[1] = cj.get(1, 0) + p.pop(k)
            elif k == "v":
                ej[1] = ej.get(1, 0) + p.pop(k)
            elif k[0] == "r" and k[1:].isdigit():
                cj[int(k[1:])] = cj.get(int(k[1:]), 0) + p.pop(k)
            elif k[0] == "s" and k[1:].isdigit():
                ej[int(k[1:])] = ej.get(int(k[1:]), 0) + p.pop(k)
        nc, nd = sum(cj.values()), sum(ej.values())
        assert p.get("c", 0) >= nc and p.get("d", 0) >= nd, (rowname, mon)   # each jet comes with its c (d)
        p["c"] = p.get("c", 0) - nc
        p["d"] = p.get("d", 0) - nd
        for j, e in cj.items():
            p[f"C{j}"] = e
        for j, e in ej.items():
            p[f"E{j}"] = e
        tmin = min(tmin, p.get("t", 0))
        out.append((p, co))
    s = []
    for p, co in out:
        p["t"] = p.get("t", 0) - tmin
        fac = [f"{NAMEMAP.get(k, k)}^{e}" if e != 1 else NAMEMAP.get(k, k) for k, e in sorted(p.items()) if e]
        num = f"{int(co.p)}/{int(co.q)}" if co.q != 1 else f"{int(co.p)}"
        s.append(num + ("*" + "*".join(fac) if fac else ""))
    return " + ".join(s).replace("+ -", "- "), -tmin, charge


def chart(M, nsym=4):
    """type-(iii) chart of M155: e = 2, x, l, w with shift 1, symbolic coefficients x0..x{nsym-1} etc."""
    syms = [f"{k}{i}" for k in "xlw" for i in range(nsym)]
    eng = Eng(syms + CONSTS, M, 2, None, -1, None)
    g = eng.g
    ser = {k: eng.series([g[f"{k}{i}"] for i in range(nsym)] + [eng.zero] * (M - nsym), 1) for k in "xlw"}
    eng.setup(ser["x"], ser["l"], ser["w"])
    return eng


def low_coeffs(eng, poly, n):
    Q = eng.evaluate(poly)
    F, s = Q
    first = next(i for i, x in enumerate(F) if x != 0)
    return [(i - s, F[i]) for i in range(first, min(first + n, len(F)))], s


def main():
    w11, gw, ch = twisted("L4_W11")
    c3, gc, ch3 = twisted("C3")
    print(f"raw W11: charge {ch}, cleared by t^{gw}; {len(raw.row('L4_W11')[1])} terms")
    print(f"raw C3: charge {ch3}, cleared by t^{gc}")
    tw = load_twisted()
    eng = chart(8)
    ctx = eng.ctx
    g = eng.g
    sub = {"l0": -2 * g["x0"], "omF": 10 * g["w0"] ** 2 - 40 * g["x0"] ** 2}

    def at(f):
        return f.compose(*[sub.get(v, g[v]) for v in eng.names])

    rows = {"W11 (raw)": w11, "C3 (raw)": c3, "De (M155 cleared)": tw["De"]["poly"], "Du (M155 cleared)": tw["Du"]["poly"]}
    res = {}
    for nm, poly in rows.items():
        co, s = low_coeffs(eng, poly, 2)
        res[nm] = co
        for m, f in co[:1]:
            c, facs = f.factor()
            print(f"{nm}: lowest order p^{m}: factors {c} * " + " * ".join(f"({h})^{e}" for h, e in facs))
            fa = at(f)
            if fa != 0:
                c, facs = fa.factor()
                print(f"   at l0 = -2 x0, omF = 10 w0^2 - 40 x0^2: {c} * " + " * ".join(f"({h})^{e}" for h, e in facs))
            else:
                print("   at l0 = -2 x0, omF = 10 w0^2 - 40 x0^2: 0")
    # S = 4: w0 = 2 x0 (d0 = 0) and w0 = -2 x0 (c0 = 0), with omF = 0 and l0 = -2 x0
    for sgn in (1, -1):
        s4 = dict(sub)
        s4["w0"] = sgn * 2 * g["x0"]
        s4["omF"] = ctx.constant(0)
        m, f = res["W11 (raw)"][0]
        v = f.compose(*[s4.get(k, g[k]) for k in eng.names])
        print(f"W11 lowest coefficient at w0 = {sgn}*2 x0, l0 = -2 x0, omF = 0: {v}")
    # De versus c d W11 / 32 at the lowest order: c0 = (x0 - l0/2 + w0)/2, d0 = (x0 - l0/2 - w0)/2
    c0 = (g["x0"] - g["l0"] / 2 + g["w0"]) / 2
    d0 = (g["x0"] - g["l0"] / 2 - g["w0"]) / 2
    mW, fW = res["W11 (raw)"][0]
    mD, fD = res["De (M155 cleared)"][0]
    print(f"orders: W11 p^{mW}, De p^{mD}")
    for lam in (fmpq(1, 32), fmpq(-1, 32)):
        diff = fD - lam * c0 * d0 * fW
        print(f"De_low - ({lam}) c0 d0 W11_low = {'0' if diff == 0 else diff}")
        diff2 = at(diff)
        print(f"   ... at the C3/Da leading relations: {'0' if diff2 == 0 else diff2}")


if __name__ == "__main__":
    main()
