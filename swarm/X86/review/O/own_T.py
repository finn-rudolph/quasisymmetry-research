"""Fork O (X86 referee): own check of the fourth-order transport T = R1 f_r + S1 f_h + (U d_c + V d_d) g.

Own chart as in own_f.py (eng.py rows, actual derivation, V and X fixed, U = U0 + n solved). On this graph
r moves: g_own = g_lane + 16 n1 f_r. Hence T = 16(z1 - 2U) f_r + 16(w1 - 2V) f_h + d(g_own) - 16 d(n1) f_r,
with z1, w1, n1 the q-coefficients of t^2D^2c, t^2D^2d, U - U0 on the own graph (A = q at X = 1).
f_r, f_h come from the lane's rational f (checked against the own chart in own_f.py).
Prints T_own (top homogeneous position degree at c,d = 2,3) minus the lane's T at (2,3).
Usage: own_T.py r0 h0
"""
import sys
from pathlib import Path
from flint import fmpq
import sympy as sp

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[2]))
X84 = HERE.parents[3] / "X84"
sys.path.insert(0, str(X84 / "review" / "c2"))
sys.path.insert(0, str(X84 / "review" / "c3"))
from own_lib import TR, PROFILES, solve_linear, solve_normals  # noqa: E402
from A_own import Chart1  # noqa: E402
from ordinary_transport import calc  # noqa: E402  (lane: f and T only, for comparison)
from lane_f import expr  # noqa: E402


def build(r0, h0, order):
    U0, V0 = (1 + r0) / 16, (1 + h0) / 16
    F0 = U0 + V0 - 16 * U0 * V0
    o = 4 - F0
    N, M = 2, 1
    params = [p for p in PROFILES if p not in ("omF", "lFG")] + ["Y", "Y3"]
    r = TR(["c", "d", "X", "V"], {"q": 1, "n": 1, "z": 1}, params, order)
    g = r.g
    q, c, d, X, V, n, z = (g[s] for s in ("q", "c", "d", "X", "V", "n", "z"))
    prof = {p: g[p] for p in PROFILES if p not in ("omF", "lFG")}
    prof["omF"] = r.ctx.constant(o)
    prof["lFG"] = r.red(-o * g["omG"] / 2)
    ch = Chart1(r, N, M, N, prof)
    ch.extra, ch.shifts = 0, {}
    lam = r.red(fmpq(2, N) * (q**N * (c + d) - q**(N - M) * X))
    b, hF = prof["b"], prof["hF"]
    ch.put("q", q * lam); ch.put("c", U0 + n); ch.put("d", V)
    ch.put("n", z + N * lam * (U0 + n)); ch.put("V", g["Y"] + N * lam * V)
    ch.put("z", g["Y3"] + 2 * N * lam * z)
    ch.put("X", M * lam * X + q**(M + N) * hF - q**(N - M) * X**2 + 2 * b * q**(M + 2 * N) * (c - d)
           - b**2 * q**(M + 3 * N))
    ch.build_jets(c, d, lam, kmax=3)
    Y, _ = solve_linear(r, ch.row("C3"), "Y")
    ch.put("V", r.subs(ch.field["V"], {"Y": Y}))
    ch.build_jets(c, d, lam, kmax=3)
    Y3, _ = solve_linear(r, ch.row("W11"), "Y3")
    ch.put("z", r.subs(ch.field["z"], {"Y3": Y3}))
    ch.build_jets(c, d, lam, kmax=6)
    assert ch.row("C3") == 0 and ch.row("W11") == 0
    return r, ch, Y, U0, V0, o


def tosym(r, f):
    loc = {k: sp.Symbol(k) for k in r.names}
    e = sp.sympify(str(f).replace("^", "**"), locals=loc) if f != 0 else sp.Integer(0)
    c, d, ic, id_ = (sp.Symbol(k) for k in ("c", "d", "ic", "id"))
    return sp.expand(e.subs({ic: 1 / c, id_: 1 / d}))


def top_at(e, val):
    """top homogeneous part in (c, d) of a Laurent polynomial, evaluated at val"""
    c, d, s = sp.symbols("c d s")
    sc = sp.expand(e.subs({c: s * c, d: s * d}, simultaneous=True))
    num, den = sp.fraction(sp.together(sc))
    # den is a monomial s^k c^i d^j
    P = sp.Poly(num, s)
    kd = sp.Poly(den, s).degree()
    top = P.coeffs()[0] / den.subs(s, 1)
    return P.degree() - kd, sp.expand(top.subs(val))


def main():
    r0, h0 = sp.Rational(sys.argv[1]), sp.Rational(sys.argv[2])
    fr0, fh0 = fmpq(int(r0.p), int(r0.q)), fmpq(int(h0.p), int(h0.q))
    r, ch, Y, U0, V0, o = build(fr0, fh0, 4)
    one = r.one
    fix = {"V": r.ctx.constant(V0), "iV": r.ctx.constant(1 / V0), "X": one, "iX": one}
    rows = {k: r.subs(ch.row(k), fix) for k in ("W30", "W31", "H30", "H41", "H42")}
    sol, det = solve_normals(r, [rows["W30"], rows["W31"]], ["n", "z"])
    Yg = r.subs(r.subs(Y, fix), sol)
    z1, n1, w1 = (tosym(r, r.coeff(x, "q", 1)) for x in (sol["z"], sol["n"], Yg))
    print("own z1", z1, "w1", w1, "n1", n1, flush=True)
    rs, hs, os_, eta, chi = sp.symbols("r h o eta chi")
    zl = lambda a, b: -(b*a**2 - 16*b*a + 7*b - 3*a**2 - 8*a + 19)/(32*(3*b*a - b - a - 1))
    print("lane z1(r,h)", zl(r0, h0), "lane w1 = z1(h,r)", zl(h0, r0), flush=True)
    on = {k: r.subs(rows[k], sol) for k in ("H30", "H41", "H42")}
    c, d = r.g["c"], r.g["d"]
    exprs = {"H": (on["H30"], 2), "c_sum": (r.red(c * (on["H41"] + on["H42"])), 3),
             "d_difference": (r.red(d * (on["H41"] - on["H42"])), 3)}
    p, ans = calc("review", (2, 3))
    cs, ds = sp.symbols("c d")
    prof = {eta: sp.Symbol("lFF") + sp.Symbol("hF") * (sp.Symbol("omG")**2 + sp.Symbol("lGG")),
            chi: sp.Symbol("b") * (sp.Symbol("omG")**3 + 3 * sp.Symbol("omG") * sp.Symbol("lGG") + sp.Symbol("mGGG"))}
    U0s, V0s = sp.Rational(int(U0.p), int(U0.q)), sp.Rational(int(V0.p), int(V0.q))
    pt = {rs: r0, hs: h0, os_: sp.Rational(int(o.p), int(o.q))}
    for k, (f, k0) in exprs.items():
        fo, go = tosym(r, r.coeff(f, "q", k0)), tosym(r, r.coeff(f, "q", k0 + 1))
        fl = expr(ans[k])
        fr, fh = sp.diff(fl, rs).subs(pt).subs(prof), sp.diff(fl, hs).subs(pt).subs(prof)
        assert sp.expand(fo - fl.subs(pt).subs(prof)) == 0, ("f mismatch", k)
        dg = U0s * sp.diff(go, cs) + V0s * sp.diff(go, ds)
        dn1 = U0s * sp.diff(n1, cs) + V0s * sp.diff(n1, ds)
        T = 16 * (z1 - 2 * U0s) * fr + 16 * (w1 - 2 * V0s) * fh + dg - 16 * dn1 * fr
        deg, Ttop = top_at(sp.expand(T), {cs: 2, ds: 3})
        Tl = sp.expand(expr(ans["T_" + k]).subs(pt).subs(prof))
        print(k, "top position degree", deg, "own T - lane T:", sp.simplify(Ttop - Tl),
              "| lane T has", len(sp.Add.make_args(Tl)), "terms", flush=True)
    print("complete")


if __name__ == "__main__":
    main()
