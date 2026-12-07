"""M146 referee: own formal-series engine on the inflection stratum (result.md 6.2a), exact over Q at rational points.

Independent of the lane: the field and the eight rows come from the X88 referee's engine swarm/X88/review/own.py
(own derivation from the raw rows, numeric constants), the series algebra and the order-by-order solve are new code
here (python-flint fmpq, no Singular, no lane file except where a lane output is compared, said so in the output).

Curve through the stratum: zeta = 1/t is the local parameter, c = zeta x(zeta), d = y(zeta)/zeta, and
x, y, a, u, v, eta are power series with x0 y0 != 0. For q in (c, d, a, u, v, eta): q'(zeta) Dzeta = F_q, with
Dzeta = -zeta^2 F_t. Stage n solves x_n, y_n, a_n, u_n, v_n, eta_{n-1} from the residuals of the stage orders
c: n, d: n-2, a, u, v: n-1, eta: n-2 (all lower orders are checked to vanish); v0 is solved from the u-equation at
order -1. Exactness: every reported coefficient is recomputed with the unknown tail filled by random numbers and
must not change.
Modes:
  python series_own.py propE SEED            random constants, two points with the same (x0, y0, dl): rho_{l,q}, q<=4
  python series_own.py slice a|b NPTS        the slices of Prop. F: rho_{l,q}, 3<=q<=6, at random (a0,u0,eta0,m),
                                             compared with the lane's numerators N{q}_{l} (proof/inflection_slice*.txt)
"""
import random
import re
import sys
import time
from pathlib import Path

from flint import fmpq

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "swarm/X88/review"))
import own  # noqa: E402

PROF = own.PROF
ROWNAMES = ("R0", "R1", "R2", "R3", "R4", "R5", "R6", "R7")
I = {n: i for i, n in enumerate(own.NAMES)}
Z = fmpq(0)


def rq(rng, lo=-9, hi=9):
    while True:
        n = rng.randint(lo, hi)
        if n:
            return fmpq(n, rng.randint(1, 5))


# ---------- expressions: grouped by the series exponents, with a Laurent polynomial in zeta ----------
def grouped(f):
    """flint poly in own.NAMES (numeric constants) -> {(px, py, a, u, v, e): {shift: coeff}}."""
    out = {}
    for ex, co in zip(f.monoms(), f.coeffs()):
        for k in ("dl", "G", "P1", "P2", *PROF):
            assert ex[I[k]] == 0, ("symbolic constant left", k)
        s = -ex[I["t"]] + ex[I["ti"]] + ex[I["c"]] - ex[I["ci"]] - ex[I["d"]] + ex[I["di"]]
        key = (ex[I["c"]] - ex[I["ci"]], ex[I["d"]] - ex[I["di"]], ex[I["a"]], ex[I["u"]], ex[I["v"]], ex[I["e"]])
        dd = out.setdefault(key, {})
        dd[s] = dd.get(s, Z) + co
    return out


def mul(A, B, L):
    out = [Z] * L
    for i, x in enumerate(A[:L]):
        if x == 0:
            continue
        for j in range(min(len(B), L - i)):
            if B[j] != 0:
                out[i + j] += x * B[j]
    return out


def inv(A, L):
    out = [Z] * L
    out[0] = 1 / A[0]
    for k in range(1, L):
        s = Z
        for j in range(1, min(k, len(A) - 1) + 1):
            s += A[j] * out[k - j]
        out[k] = -s / A[0]
    return out


class Ev:
    """Evaluates grouped expressions at series X = dict name -> list (power series, length L)."""

    def __init__(self, X, L):
        self.X, self.L, self.cache = X, L, {}
        self.xi, self.yi = inv(X["x"], L), inv(X["y"], L)

    def pw(self, name, k):
        key = (name, k)
        if key not in self.cache:
            if k == 0:
                self.cache[key] = [fmpq(1)] + [Z] * (self.L - 1)
            elif k < 0:
                base = self.xi if name == "x" else self.yi
                self.cache[key] = mul(self.pw(name, k + 1), base, self.L)
            else:
                self.cache[key] = mul(self.pw(name, k - 1), self.X[name], self.L)
        return self.cache[key]

    def ev(self, G, omin, omax):
        res = {o: Z for o in range(omin, omax + 1)}
        names = ("x", "y", "a", "u", "v", "e")
        for key, lp in G.items():
            P = None
            for nm, k in zip(names, key):
                if k:
                    P = self.pw(nm, k) if P is None else mul(P, self.pw(nm, k), self.L)
            if P is None:
                P = [fmpq(1)] + [Z] * (self.L - 1)
            for s, co in lp.items():
                for o in range(omin, omax + 1):
                    j = o - s
                    if 0 <= j < self.L and P[j] != 0:
                        res[o] += co * P[j]
        return res


# ---------- the system ----------
def build(consts, dl):
    fld = own.Field({p: consts[p] for p in PROF}, dl)
    F = {k: grouped(fld.base_field[k]) for k in ("t", "c", "d", "a", "u", "v", "e")}
    fld.jets(6)
    env = fld.jenv()
    rows = []
    for name in own.ROWS:
        m, f = own.section_value(fld.rows[name], env, "_W" in name)
        if name == "L4_H03":
            f = own.norm(6 * f)
        rows.append(grouped(f))
    return F, rows


def residuals(F, X, L, orders):
    """residual coefficients {(q, o): value} of q' Dzeta - F_q at the given orders per q."""
    E = Ev(X, L)
    lo = min(min(v) for v in orders.values())
    hi = max(max(v) for v in orders.values())
    Ft = E.ev(F["t"], lo - 2, hi)                # Dzeta = -zeta^2 F_t
    Dz = {o: -Ft.get(o - 2, Z) for o in range(lo, hi + 3)}
    # chart series as Laurent dicts: c = zeta x, d = y / zeta
    lau = {"c": {k + 1: X["x"][k] for k in range(L)}, "d": {k - 1: X["y"][k] for k in range(L)}}
    for nm in ("a", "u", "v", "e"):
        lau[nm] = {k: X[nm][k] for k in range(L)}
    out = {}
    for q, ords in orders.items():
        der = {k - 1: k * v for k, v in lau[q].items() if k != 0}
        Fq = E.ev(F[q], min(ords), max(ords))
        for o in ords:
            lhs = Z
            for k, v in der.items():
                if (o - k) in Dz and v != 0:
                    lhs += v * Dz[o - k]
            out[q, o] = lhs - Fq[o]
    return out


def solve_lin(rows, n):
    """least squares free: Gaussian elimination over Q; rows: list of (coeff list, rhs). Returns solution or raises."""
    M = [list(r) + [b] for r, b in rows]
    m = len(M)
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, m) if M[i][c] != 0), None)
        if p is None:
            raise ValueError("singular stage system")
        M[r], M[p] = M[p], M[r]
        iv = 1 / M[r][c]
        M[r] = [x * iv for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    for i in range(r, m):
        assert M[i][n] == 0, "inconsistent stage system"
    return [M[i][n] for i in range(n)]


def series(F, P0, NS, rng):
    """P0: dict x,y,a,u,eta values; returns (X, v0, log)."""
    L = NS + 4
    X = {k: [Z] * L for k in ("x", "y", "a", "u", "v", "e")}
    X["x"][0], X["y"][0], X["a"][0], X["u"][0], X["e"][0] = P0["x"], P0["y"], P0["a"], P0["u"], P0["e"]
    # v0 from the u-equation at order -1 (affine in v0)
    r0 = residuals(F, X, L, {"u": [-1]})[("u", -1)]
    X["v"][0] = fmpq(1)
    r1 = residuals(F, X, L, {"u": [-1]})[("u", -1)]
    v0 = -r0 / (r1 - r0)
    X["v"][0] = v0
    chk = residuals(F, X, L, {"u": [-1], "v": [-1], "e": [-2], "d": [-2], "c": [0]})
    assert all(v == 0 for v in chk.values()), ("leading order", chk)
    dets = []
    for n in range(1, NS + 1):
        unk = [("x", n), ("y", n), ("a", n), ("u", n), ("v", n)] + ([("e", n - 1)] if n >= 2 else [])
        orders = {"c": list(range(0, n + 1)), "d": list(range(-2, n - 1)), "a": list(range(-1, n)),
                  "u": list(range(-1, n)), "v": list(range(-1, n)), "e": list(range(-2, n - 1))}
        base = residuals(F, X, L, orders)
        cols = []
        for nm, k in unk:
            X[nm][k] = fmpq(1)
            r = residuals(F, X, L, orders)
            X[nm][k] = Z
            cols.append({key: r[key] - base[key] for key in base})
        eqs = [([col[key] for col in cols], -base[key]) for key in base]
        sol = solve_lin(eqs, len(unk))
        for (nm, k), val in zip(unk, sol):
            X[nm][k] = val
        res = residuals(F, X, L, orders)
        assert all(v == 0 for v in res.values()), ("stage", n)
    return X, v0, L


def rho(rows, X, L, Q, rng):
    """rho_{l,q} = coefficient of zeta^q in zeta^{N_l} R_l, q <= Q; N_l = pole order found. Exactness by random tail."""
    NS = L - 4
    def evrows(XX):
        E = Ev(XX, L)
        return [E.ev(G, -10, Q) for G in rows]
    A = evrows(X)
    XX = {k: list(v) for k, v in X.items()}
    for k in XX:
        top = NS if k != "e" else NS - 1
        for j in range(top + 1, L):
            XX[k][j] = rq(rng)
    B = evrows(XX)
    out = []
    for l in range(8):
        N = -min((o for o in range(-10, Q + 1) if A[l][o] != 0 or B[l][o] != 0), default=0)
        out.append((N, A[l], B[l]))
    return out


TABLE_N = (5, 5, 4, 8, 7, 6, 5, 4)


def report(out, Q):
    lines = []
    for l, (N, A, B) in enumerate(out):
        NN = TABLE_N[l]
        vals = []
        for q in range(0, Q + 1):
            o = q - NN
            vals.append((A[o], A[o] == B[o]))
        lines.append((l, NN, vals, -min((o for o in A if A[o] != 0), default=99)))
    return lines


def propE(seed):
    rng = random.Random(seed)
    t0 = time.time()
    dl = rq(rng)
    x0, y0 = rq(rng), rq(rng)
    phi = dl - 2 * y0
    print("seed", seed, ": dl =", dl, " x0 =", x0, " y0 =", y0, " phi =", phi)
    results = []
    for trial in range(3):
        consts = {p: rq(rng) for p in PROF}
        if trial == 2:      # same constants as trial 1 except lFF + 1: the lFF-derivative of rho_{0,3}
            consts = dict(results[1][0]); consts["lFF"] = consts["lFF"] + 1
        F, rows = build(consts, dl)
        P0 = {"x": x0, "y": y0, "a": rq(rng), "u": rq(rng), "e": rq(rng)}
        if trial == 2:
            P0 = dict(results[1][1])
        X, v0, L = series(F, P0, 6, rng)
        lam = 4 * y0 + dl * (4 * (consts["omF"] + P0["a"] * consts["omG"]) - 17) - 8 * x0 * (dl + 4 * y0) * P0["u"] \
            - 32 * x0 * y0 * v0 + 16 * x0 * y0 * P0["a"]
        out = report(rho(rows, X, L, 4, rng), 4)
        results.append((consts, P0, out, v0))
        print(" point %d: a0=%s u0=%s eta0=%s; v0 solved = %s; lane's Lambda~ at it = %s (%.1fs)"
              % (trial, P0["a"], P0["u"], P0["e"], v0, lam, time.time() - t0), flush=True)
        for l, NN, vals, Nfound in out:
            zero = [q for q, (v, ex) in enumerate(vals) if v == 0]
            print("   R%d: pole order (table %d, found %d); rho_q = 0 for q in %s; rho_3 = %s; rho_4 = %s; exact: %s"
                  % (l, NN, Nfound, zero, vals[3][0], vals[4][0], all(ex for _, ex in vals)))
    ok = True
    for consts, P0, out, v0 in results:
        for l, NN, vals, Nf in out:
            ok &= Nf <= NN and all(vals[q][0] == 0 for q in range(3)) and all(ex for _, ex in vals)
        ok &= out[7][2][3][0] == 0
    print("rho_{l,q} = 0 for q <= 2 (all rows), rho_{7,3} = 0, pole orders <= table, all exact:", ok)
    r0 = [res[2][0][2][3][0] for res in results]
    rat = [[res[2][l][2][3][0] / res[2][0][2][3][0] for l in range(1, 7)] for res in results]
    print("ratios rho_{l,3}/rho_{0,3}, l=1..6, at the three points (same dl, x0, y0):")
    for r in rat:
        print("   ", [str(v) for v in r])
    print("ratios independent of the point and of the other constants:", rat[0] == rat[1] == rat[2])
    g = [5 * dl - 4 * y0, 1, 5 * dl - 16 * y0, 5 * dl - 16 * y0, 1, 1]
    print("ratio / gamma_l (gamma_1 = 5dl-4y0, gamma_3 = gamma_4 = 5dl-16y0, else 1):", [str(r / gg) for r, gg in zip(rat[0], g)])
    dlFF = r0[2] - r0[1]
    pred = -dl * (20 * y0 + dl) / 8
    print("d rho_{0,3} / d lFF =", dlFF, "; lane's coefficient of lFF in Theta3 times c_0 = -dl(20y0+dl)/8 =", pred,
          ":", dlFF == pred)
    # compare with the lane's Theta3 (proof/inflection_theta3.txt): rho_{0,3} * 2^18 * 5 * x0^3 y0^2 phi^2 = Theta3(P0)
    th = theta3_lane()
    for consts, P0, out, v0 in results:
        val = th(consts, dl, P0)
        lhs = out[0][2][3][0] * 2 ** 18 * 5 * x0 ** 3 * y0 ** 2 * phi ** 2
        print("   lane's Theta3 at the point:", val, "; own rho_{0,3}*2^18*5*x0^3*y0^2*phi^2:", lhs, ":", val == lhs)
    # order 4: how many independent conditions? (rank of the rho_{.,4} vectors is not computed here)
    print("done %.1fs" % (time.time() - t0))


def theta3_lane():
    txt = (ROOT / "swarm/M146/lane/proof/inflection_theta3.txt").read_text()
    body = "".join(txt[txt.index("=") + 1:txt.index(";")].split())
    terms = re.findall(r"([+-]?)([^+-]+)", body)
    names = {"px": "x", "py": "y", "pa": "a", "pu": "u", "pe": "e"}
    def f(consts, dl, P0):
        env = dict(consts, dl=dl)
        env.update({k: P0[v] for k, v in names.items()})
        tot = Z
        for sg, b in terms:
            co = fmpq(1)
            for fac in b.split("*"):
                fac = fac.strip()
                if fac[0].isdigit():
                    co *= fmpq(int(fac.split("/")[0]), int(fac.split("/")[1]) if "/" in fac else 1)
                else:
                    k, _, e = fac.partition("^")
                    co *= env[k] ** (int(e) if e else 1)
            tot += -co if sg == "-" else co
        return tot
    return f


SLICES = {"a": ((3, 5, 7, 2, 11, 13, 17, 19), (2, 5), "inflection_slice.txt"),
          "b": ((2, -3, 4, 7, -5, 1, 6, -9), (3, -4), "inflection_slice_b.txt")}


def slice_check(which, npts):
    vals8, (x0, y0), fname = SLICES[which]
    names8 = ("dl", "hF", "hFF", "omF", "omG", "lFF", "lFG", "lGG")
    fixed = {k: fmpq(v) for k, v in zip(names8, vals8)}
    txt = (ROOT / "swarm/M146/lane/proof" / fname).read_text()
    lane = {}
    for m in re.finditer(r"poly\s+(N\d+_\d+)\s*=\s*([^;]*);", txt):
        lane[m.group(1)] = m.group(2)
    print("slice", which, ": lane numerators read:", len(lane))
    rng = random.Random(7 + ord(which))
    t0 = time.time()
    ratios = {}
    for k in range(npts):
        consts = {p: fixed.get(p, Z) for p in PROF}
        for p in ("mFFF", "mFFG", "hFFF", "mFGG", "mGGG", "hFFFF"):
            consts[p] = rq(rng)
        F, rows = build(consts, fixed["dl"])
        rows = [clear(G, 8) for G in rows]     # the lane's rows are multiplied by the series x^-px y^-py
        P0 = {"x": fmpq(x0), "y": fmpq(y0), "a": rq(rng), "u": rq(rng), "e": rq(rng)}
        X, v0, L = series(F, P0, 8, rng)
        out = rho(rows, X, L, 6, rng)
        env = {"mFFF": consts["mFFF"], "mFFG": consts["mFFG"], "hFFF": consts["hFFF"], "mFGG": consts["mFGG"],
               "mGGG": consts["mGGG"], "pa": P0["a"], "pu": P0["u"], "pe": P0["e"]}
        for q in range(3, 7):
            for l in range(8):
                N, A, B = out[l]
                mine = A[q - TABLE_N[l]]
                assert mine == B[q - TABLE_N[l]], "not exact"
                key = "N%d_%d" % (q, l)
                theirs = evpoly(lane[key], env) if key in lane else None
                r = None if theirs in (None, 0) else mine / theirs
                ratios.setdefault((q, l), []).append((r, mine == 0, theirs == 0))
        print("  point %d done (%.1fs)" % (k, time.time() - t0), flush=True)
    good = True
    for (q, l), lst in sorted(ratios.items()):
        rs = [r for r, _, _ in lst]
        zeros = all(m == t for _, m, t in lst)
        same = len(set(str(r) for r in rs)) == 1 and rs[0] not in (None,)
        good &= (same or all(m and t for _, m, t in lst)) and zeros
        print("  rho_{%d,%d}: own / lane numerator = %s  %s" % (l, q, rs[0], "constant" if same else str(rs)))
    print("slice %s: own rho_{l,q} (3<=q<=6) = constant * lane's N{q}_{l} at %d random points: %s" % (which, npts, good))


def clear(G, NL):
    """multiply a grouped row by x^-px y^-py, px, py = least exponents of x, y in the top NL pole layers (as the lane's
    inflection_layers.py does with NL = 8 for the slices); x, y are the series, so this changes the coefficients of
    order q by multiples of those of lower orders."""
    m = max(-s for lp in G.values() for s in lp)
    keep = [k for k, lp in G.items() if any(-s > m - NL for s in lp)]
    px, py = min(k[0] for k in keep), min(k[1] for k in keep)
    print("    row cleared by x^%d y^%d" % (-px, -py))
    return {(k[0] - px, k[1] - py) + k[2:]: lp for k, lp in G.items()}


def evpoly(s, env):
    tot = Z
    s = s.replace(" ", "").replace("\n", "")
    for sg, b in re.findall(r"([+-]?)([^+-]+)", s):
        co = fmpq(1)
        for fac in b.split("*"):
            if fac[0].isdigit():
                co *= fmpq(int(fac.split("/")[0]), int(fac.split("/")[1]) if "/" in fac else 1)
            else:
                k, _, e = fac.partition("^")
                co *= env[k] ** (int(e) if e else 1)
        tot += -co if sg == "-" else co
    return tot


if __name__ == "__main__":
    if sys.argv[1] == "propE":
        propE(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    else:
        slice_check(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 3)
