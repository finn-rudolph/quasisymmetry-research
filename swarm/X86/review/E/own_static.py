"""Fork E: equal.md checks on the own physical chart (own_rows.pkl from own_phys.py).

(b) static W31, H30 on the W30 graph in (k, b0) at F = 0: U = 1/8 + k c, z = k U + b0, V = 1/8 - k d + ne, ne solved;
    cubic terms versus the lane's -96 c^2 b0^2 (8 b0 + k)/((c-d)(c+d)) and -128 c^2 b0^2 (8 b0 + k)/(3(c-d)).
(c) the weighted expansion of the physical J = 3 E H30reg + W31 after the W30 solve at omF = 4, F = 0,
    weights (v, z, A, T) = (1, 1, 2, 4), v = 16U - 2, V = 1/8 + w with w solved from W30.
    Lane/X84: everything below weight 4 vanishes and the weight-4 part is -64 A z^2 (for 3 E H + W31).
"""
import pickle
import sys
from pathlib import Path
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq

HERE = Path(__file__).resolve().parent
data = pickle.loads((HERE / "own_rows.pkl").read_bytes())
NAMES = data["names"]
ctx = fmpq_mpoly_ctx.get(tuple(NAMES))
SYM = {k: sp.Symbol(k) for k in NAMES}
c, d, U, V, n, z, A, T = (SYM[k] for k in ("c", "d", "U", "V", "n", "z", "A", "T"))
eps, k, b0, ne, v, w = sp.symbols("eps k b0 ne v w")


def row(key, static=False, extra=None):
    p = ctx.from_dict({e: fmpq(*cc) for e, cc in data["rows"][key]})
    if static:
        ia, it = NAMES.index("A"), NAMES.index("T")
        p = ctx.from_dict({e: cc for e, cc in p.terms() if e[ia] == 0 and e[it] == 0})
    e = sp.sympify(str(p).replace("^", "**"), locals=SYM)
    e = e.subs({SYM["ic"]: 1 / c, SYM["id"]: 1 / d})
    if extra:
        e = e.subs(extra)
    return e


def trunc(expr, N):
    expr = sp.expand(expr)
    return sum(expr.coeff(eps, j) * eps ** j for j in range(N + 1))


def series_solve(f, unknown, N):
    """solve f(unknown) = 0 for unknown = sum_{j>=1} u_j eps^j"""
    sol = 0
    lin = sp.factor(sp.diff(f, unknown).subs(unknown, 0).subs(eps, 0))
    for j in range(1, N + 1):
        res = trunc(f.subs(unknown, sol), j)
        cj = sp.factor(res.coeff(eps, j))
        sol = sol - sp.factor(cj / lin) * eps ** j
    assert trunc(f.subs(unknown, sol), N) == 0 or sp.simplify(trunc(f.subs(unknown, sol), N)) == 0
    return sol, lin


def part_b():
    Uv = sp.Rational(1, 8) + eps * k * c
    Vv = sp.Rational(1, 8) - eps * k * d + ne
    zv = sp.expand(eps * k * Uv + eps * b0)
    nv = sp.expand(16 * Uv * Vv - Uv - Vv)          # F = 0
    sub = {U: Uv, V: Vv, n: nv, z: zv}
    rows = {key: sp.expand(row(key, static=True).subs(sub)) for key in ("W30", "W31", "H30")}
    sol, piv = series_solve(rows["W30"], ne, 3)
    print("(b) W30 pivot in ne:", piv, flush=True)
    for key in ("W31", "H30"):
        f = trunc(rows[key].subs(ne, sol), 3)
        lo = [sp.factor(f.coeff(eps, j)) for j in range(4)]
        print(f"(b) {key} static on W30 graph, eps^0..3:", lo, flush=True)
    W3 = sp.factor(trunc(rows["W31"].subs(ne, sol), 3).coeff(eps, 3))
    H3 = sp.factor(trunc(rows["H30"].subs(ne, sol), 3).coeff(eps, 3))
    assert sp.simplify(W3 + 96 * c**2 * b0**2 * (8 * b0 + k) / ((c - d) * (c + d))) == 0
    assert sp.simplify(H3 + 128 * c**2 * b0**2 * (8 * b0 + k) / (3 * (c - d))) == 0
    print("(b) both cubics equal the lane's", flush=True)


def part_c():
    Uv = sp.Rational(1, 8) + eps * v / 16
    Vv = sp.Rational(1, 8) + w
    nv = sp.expand(16 * Uv * Vv - Uv - Vv)          # F = 0 (omF = 4)
    sub = {U: Uv, V: Vv, n: nv, z: eps * z, A: eps**2 * A, T: eps**4 * T}
    prof = {SYM["omF"]: 4}
    W30 = trunc(row("W30", extra=prof).subs(sub, simultaneous=True), 4)
    sol, piv = series_solve(trunc(W30, 4), w, 4)
    print("(c) W30 pivot in w:", piv, flush=True)
    for key in ("J", "W31", "H30"):
        f = trunc(trunc(row(key, extra=prof).subs(sub, simultaneous=True), 4).subs(w, sol), 4)
        parts = [sp.factor(f.coeff(eps, j)) for j in range(5)]
        print(f"(c) {key} on W30 graph, weights 0..4:", parts, flush=True)


if __name__ == "__main__":
    part_b()
    part_c()
    print("complete")
