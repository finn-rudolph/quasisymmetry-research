"""Fork O: the lane's angular constants f (graded field, positions (2,3)) at given rates and omega_F."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from ordinary_transport import calc
import sympy as sp


def expr(v):
    def e(p):
        return sp.sympify(str(p).replace("^", "**"), locals={k: sp.Symbol(k) for k in p.context().names()})
    return e(v.n) / e(v.d)


def main(engine, *pts):
    p, ans = calc(engine, (2, 3), angular_only=True)
    r, h, o = sp.symbols("r h o")
    for pt in pts:
        r0, h0 = (sp.Rational(x) for x in pt.split(","))
        F0 = (1 - r0 * h0) / 16
        sub = {r: r0, h: h0, o: 4 - F0}
        print("r,h =", r0, h0, "o =", 4 - F0)
        for k in ("H", "c_sum", "d_difference"):
            print(" ", k, sp.expand(sp.cancel(expr(ans[k]).subs(sub))))
    print("complete")


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
