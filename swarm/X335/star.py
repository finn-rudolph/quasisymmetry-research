"""Rigorous ball integration for the explicit star used in series.md.
SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/star.py
"""
import sys

from flint import acb, arb, ctx


def verify(predicate, name):
    if not predicate:
        print("FAIL or undecided", name)
        sys.exit(3)


def geometry(u):
    s, c = u.sin_cos()
    t, d = (20*u).sin_cos()
    r = 1+(1-c)*d/3
    r1 = (s*d-20*(1-c)*t)/3
    r2 = ((c-400*(1-c))*d-40*s*t)/3
    speed2 = r*r+r1*r1
    turn = (r*r+2*r1*r1-r*r2)/speed2
    return r*c, turn, speed2


def mean(fun, bits=88):
    # All the integrands are even. Pass the analytic flag to each square root.
    # Meromorphic operations give nonfinite balls if a denominator contains 0.
    def integrand(u, analytic):
        return fun(*geometry(u), analytic)

    tol = arb(2)**(-bits)
    p = arb.pi()
    value = sum(acb.integral(integrand, p*j/40, p*(j+1)/40,
                             abs_tol=tol, rel_tol=tol, eval_limit=100000)
                for j in range(40))/p
    verify(value.imag.contains(0) and value.real.is_finite(), "real integral")
    return value.real


def run():
    ctx.prec = 144
    R = -mean(lambda x, turn, h2, a: x*turn, bits=116)
    verify(R > 3 and R < 4, "star in right half-plane")
    print("R", R)
    F = {}
    for j in (-3, 0, 1, 3, 5):
        F[j] = mean(lambda x, turn, h2, a: (R+x)**j*turn)
        print(f"F[{j}]", F[j])
    verify(F[-3] > 0 and F[3] < 0 and F[5] > 0, "curvature signs")
    verify(F[0].contains(1) and F[1].contains(0), "turn and translation")
    J1 = mean(lambda x, turn, h2, a: (R+x)*turn**2/h2.sqrt(analytic=a))
    J3 = mean(lambda x, turn, h2, a: (R+x)**3*turn**2/h2.sqrt(analytic=a))
    b = 1/mean(lambda x, turn, h2, a: (R+x)*h2.sqrt(analytic=a))
    P = -J1/F[3]
    C0 = 4*J3+2*P*F[5]
    print("J1", J1)
    print("J3", J3)
    print("b", b)
    print("P", P)
    print("C0", C0)
    print("dW(G)", -2*b*b*F[-3])
    print("omega0", -b*b*P*C0)
    verify(P > 0 and C0 > 0 and b > 0, "nonzero zero-mode rate")
    print("PASS rigorous ball enclosures for the star")


if __name__ == "__main__":
    run()
