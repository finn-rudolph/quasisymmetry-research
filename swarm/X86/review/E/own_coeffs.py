"""Fork E: the lower.md / equal.md coefficient claims, recomputed on the own PHYSICAL chart (own_phys.py).

The physical J = 3 E H30reg + W31 differs from the lane's frozen J by 24 (T(c+d) - A) H30reg (H30 has weight 4),
so on solutions J_phys/A = 3 E(S)/A = 3 S (-7 + 4B(c+d) + 3B^2 h) instead of 3 S (1 - 4B(c+d) + 3B^2 h).
Invariant checks are stated below in both forms.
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
ROWS = {k: ctx.from_dict({e: fmpq(*c) for e, c in v}) for k, v in data["rows"].items()}
SM = ["n", "z", "A", "T"]
IDX = [NAMES.index(k) for k in SM]
SYM = {k: sp.Symbol(k) for k in NAMES}
c, d, U, V, n, z, A, T = (SYM[k] for k in ("c", "d", "U", "V", "n", "z", "A", "T"))
r_, h_ = sp.symbols("r h")


def to_sym(p):
    e = sp.sympify(str(p).replace("^", "**"), locals=SYM)
    return e.subs({SYM["ic"]: 1 / c, SYM["id"]: 1 / d})


def coef(key, mon):
    """coefficient of n^a z^b A^c T^d (as sympy expr in the remaining symbols)"""
    p = ROWS[key]
    out = {}
    for e, co in p.terms():
        if tuple(e[i] for i in IDX) == mon:
            m = list(e)
            for i in IDX:
                m[i] = 0
            out[tuple(m)] = co
    return to_sym(ctx.from_dict(out)) if out else sp.Integer(0)


RATES = {U: (1 + r_) / 16, V: (1 + h_) / 16}
EQ = {r_: 1, h_: 1}


def cf(key, mon, equal=False):
    v = sp.factor(coef(key, mon).subs(RATES))
    return sp.factor(v.subs(EQ)) if equal else v


def M(i, j, k, l):
    return (i, j, k, l)


N1, Z1, A1, T1 = M(1, 0, 0, 0), M(0, 1, 0, 0), M(0, 0, 1, 0), M(0, 0, 0, 1)


def main():
    out = []
    p = lambda *a: (print(*a, flush=True), out.append(" ".join(map(str, a))))
    # all rows vanish on the affine base (all small = 0) for all rates
    for k in ("W30", "W31", "H30", "H41", "H42", "J"):
        assert coef(k, (0, 0, 0, 0)) == 0, k
    p("all six rows vanish at n=z=A=T=0 for all rates (affine base)")
    Mx = sp.Matrix([[cf("W30", N1), cf("W31", N1)], [cf("W30", Z1), cf("W31", Z1)]])
    det = sp.factor(Mx.det())
    p("W30/W31 (n,z) determinant:", det)
    # H covector
    uH = [sp.factor(x) for x in Mx.inv() * sp.Matrix([cf("H30", N1), cf("H30", Z1)])]
    p("H30 covector denominators:", [sp.factor(x.as_numer_denom()[1]) for x in uH])
    firstH = sp.factor(cf("H30", A1) - uH[0] * cf("W30", A1) - uH[1] * cf("W31", A1))
    p("corrected H30, A coefficient (identically in rates):", firstH)
    # J: static part (pure n,z) must vanish to degree 3
    static_J = [mon for mon in [(a, b, 0, 0) for a in range(4) for b in range(4) if 0 < a + b <= 3]
                if coef("J", mon) != 0]
    p("J pure (n,z) monomials with nonzero coefficient (degree<=3):", static_J)
    JA = lambda mon: cf("J", (mon[0], mon[1], mon[2] + 1, mon[3]))
    uJ = [sp.factor(x) for x in Mx.inv() * sp.Matrix([JA(N1), JA(Z1)])]
    p("J_A covector denominators:", [sp.factor(x.as_numer_denom()[1]) for x in uJ])
    p("J_A constant (all rates):", cf("J", A1))
    firstJ = sp.factor(cf("J", M(0, 0, 2, 0)) - uJ[0] * cf("W30", A1) - uJ[1] * cf("W31", A1))
    p("corrected J/A, A coefficient (identically in rates):", firstJ)
    p("J_T constant (all rates):", cf("J", T1))
    # W30 graph at equal rate: n = n_z z + n_A A + n_T T + ...
    nz = -cf("W30", Z1, True) / cf("W30", N1, True)
    nA = -cf("W30", A1, True) / cf("W30", N1, True)
    p("W30 n pivot at equal rate:", cf("W30", N1, True), " n_z:", sp.factor(nz), " n_A:", sp.factor(nA))

    def quad(key, shiftA=0):
        g = lambda a, b: cf(key, (a, b, shiftA, 0), True)
        return sp.factor(g(2, 0) * nz ** 2 + g(1, 1) * nz + g(0, 2))
    ue = [sp.factor(x.subs(EQ)) for x in uH]
    uje = [sp.factor(x.subs(EQ)) for x in uJ]
    hzz = sp.factor(quad("H30") - ue[0] * quad("W30") - ue[1] * quad("W31"))
    ht = sp.factor(cf("H30", T1, True) - ue[0] * cf("W30", T1, True) - ue[1] * cf("W31", T1, True))
    jzz = sp.factor(quad("J", 1) - uje[0] * quad("W30") - uje[1] * quad("W31"))
    p("corrected H on W30 graph at equal rate: z^2 coefficient", hzz, " T coefficient", ht, " (lane: 0, -1/6)")
    p("corrected J/A on W30 graph at equal rate: z^2 coefficient", jzz, " (lane frozen: -64)")
    # linear coefficients of W31 and H30 on the W30 graph at equal rate (A, T, z)
    for k in ("W31", "H30"):
        lin = {nm: sp.factor(cf(k, mon, True) + cf(k, N1, True) * (-cf("W30", mon, True) / cf("W30", N1, True)))
               for nm, mon in (("z", Z1), ("A", A1), ("T", T1))}
        p(k, "on W30 graph at equal rate, linear coefficients:", lin)
    # J_T linear z on the graph, and its rate derivative along (r,h) ~ (1,-1)
    Lz = sp.factor(cf("J", M(1, 0, 0, 1)) * (-cf("W30", Z1) / cf("W30", N1)) + cf("J", M(0, 1, 0, 1)))
    p("J_T z-coefficient on W30 graph at equal rate:", sp.factor(Lz.subs(EQ)), " (lane frozen: 0)")
    vz = sp.factor((sp.diff(Lz, r_) - sp.diff(Lz, h_)).subs(EQ))
    const = sp.factor(cf("J", M(0, 0, 1, 1), True) + cf("J", M(1, 0, 0, 1), True) * nA
                      - uje[0] * cf("W30", T1, True) - uje[1] * cf("W31", T1, True))
    rhs_phys = sp.Rational(-7) * 3 * sp.Rational(-1, 6)
    p("short symbols (physical J): z^2/T", jzz, " v z/A", vz, " T-constant", const, " rhs 3*(-7)*S/T =", rhs_phys)
    p("  => z^2/T =", sp.factor((rhs_phys - const) / jzz), " (lane: -5/64; frozen const -11/2, rhs -1/2)")
    (HERE / "own_coeffs.txt").write_text("\n".join(out) + "\ncomplete\n")
    print("complete")


if __name__ == "__main__":
    main()
