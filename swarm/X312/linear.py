"""Check the real linear pole branch in X157 linear.md after the accepted lift.

SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/linear.py
"""
from swarm.X157.disk import Disk
import sympy as sp
import traceback


def run():
    r = Disk("V", 2, bc=1)
    Q = r.run()[2, 0]
    z, d, I, P, H = sp.symbols("z d I P H")
    y = sp.Rational(5, 583)
    q = 1/(1+z**2)
    X = z*(1+d*q)
    L = z*(1+(3*d-1)*q)
    p = X+L
    T = (5-4*d)/2+(4*d-1)*q

    def D(f):
        return sp.factor((z**2+3*d)*sp.diff(f, z))

    assert not sp.factor(D(X)-X**2-2*d*q*T+d**2*q*q)
    assert not sp.factor(D(q)+2*L*q)
    env = dict(K=1/(H*d*q), r=H*d*q, X=H*X, I=H*I, P=H*P, e=-6-80*y, j=0)
    for i in range(3):
        env[f"p{i}"] = H**(i+1)*p
        env[f"t{i}"] = H**(i+1)*T
        p, T = D(p), D(T)
    expr = 0
    for m, c in Q.to_dict().items():
        val = sp.Rational(int(c.p), int(c.q))
        for n, i in zip(r.names, m):
            if i:
                val *= env[n]**i
        if not val:
            continue
        a, b = val.as_coeff_exponent(H)
        assert b in (1, 4)
        expr += a*(y/d)**((b-1)//3)
    expr = sp.cancel(1166*d*(1+z**2)*expr)
    a, o1, b, o2, c = sp.Poly(expr, z).all_coeffs()
    assert not o1 and not o2
    for ratio in [1, sp.Rational(9943617, 973973)]:
        f, h = (sp.Poly(v.subs({I: -ratio*(5-4*d)/2}), d, domain=sp.QQ)
                for v in (a, b-c))
        s, t, g = sp.gcdex(f, h)
        assert g == s*f+t*h and g == 1
        print("  ratio", ratio, "primitive tests", f.primitive()[1].as_expr(),
              h.primitive()[1].as_expr(), "checked gcd", g.as_expr())
    print("PASS. Neither possible lift at y=5/583 satisfies R20.")


if __name__ == "__main__":
    try:
        if not __debug__:
            raise RuntimeError("Run with assertions enabled")
        run()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

