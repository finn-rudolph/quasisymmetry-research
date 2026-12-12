"""Ball check of (4), (5) for E1 with H = -Z(tau | 1/2). See e1.md.

SW_MEM_GB=2 swarm/sw run X147 swarm/X147/e1.py > swarm/X147/e1.txt
"""
import sys
import flint
from flint import arb, acb, ctx

ctx.prec = 144
pi, j = arb.pi(), acb(0, 1)
m = arb(1) / 2
K = acb(m).elliptic_k().real
c = acb(m).elliptic_e().real / K
k = arb(9) / 4
R0, S0 = arb(9)/10, arb(1)/2
_, t20, t30, t40 = (v.real for v in acb(0).modular_theta(j))
count = 2048
width = arb(1)/50


def check(ok, why):
    if not ok:
        print("INCONCLUSIVE", why)
        raise SystemExit(3)


def jacobi(u):
    z = acb(u/(2*K))
    t1, t2, t3, t4 = (v.real for v in z.modular_theta(j))
    sn, cn, dn = t30*t1/(t20*t4), t40*t2/(t20*t4), t40*t3/(t30*t4)
    Z = z.modular_theta(j, 1)[3].real / (2*K*t4)
    return sn, cn, dn, Z


def phase(u, radial):
    """Primitive normalized at K and its derivative."""
    sn, cn, dn, Z = jacobi(u)
    G = (2*c-1)*(u-K) + Z
    if radial:
        return -G-cn*dn/sn, 1/sn**2 - c
    return G, c-m*sn**2


FR, f0 = phase(R0, True)
GS, g0 = phase(S0, False)


def weight(offset, radial):
    """Reciprocal derivative. Newton gives only a guess, certified by residual."""
    u = R0 if radial else S0
    target = (FR if radial else GS) + offset
    for _ in range(9):
        value, slope = phase(u, radial)
        u = (u - (value-target)/slope).mid()
    check(0 < u < K, "inverse guess out of bounds")
    error = 5*abs(phase(u, radial)[0] - target)
    check(error < arb("1e-29"), "inverse residual")
    return 1/phase(u + arb(0, error.upper()), radial)[1]


def mean(values, bound):
    """Add Fourier aliasing error to a real trapezoid average."""
    check(len(values) == count, "grid length")
    error = 2 * bound / ((count*width).exp() - 1)
    return sum(values)/count + arb(0, error.upper())


def q_at(level, cosh_sq, sines):
    psi = arb(level)
    check(0 <= psi <= arb(1)/2, "outside validated strip bounds")
    t = psi/4
    if level == "0":
        num = 1/f0 + 1/g0
    else:
        sample = []
        for v in sines:
            u = t.sqrt() * v
            x = u.asin()/k
            sample.append((weight(x, True)+weight(x, False))/(1-u*u).sqrt())
        num = mean(sample, 14)
    den = mean([1/(C-t).sqrt() for C in cosh_sq], 2)
    q = pi*num/(2*k*K*den)
    check(q.rad() < arb("1e-15"), "wide safety factor")
    print("psi", level, "q", q)
    return q


def main():
    print("python-flint", flint.__version__, "bits", ctx.prec, "nodes", count)
    print("K", K, "c", c)
    check(arb(".72") < c < arb(".73") and K < arb("1.86"), "strip constants")
    d, eplus, eminus = -FR, -GS, GS - phase(-K, False)[0]
    print("Delta_F", d, "Delta_G+", eplus, "Delta_G-", eminus)
    check(0 < d < eplus and d < eminus and k*d < pi/2, "focal boundary")
    edge = 4*(k*d).sin()**2
    print("psi_*", edge)
    check(arb("2.93618") < edge < arb("2.93619"), "edge")
    cosh_sq = [(k*jacobi(4*K*n/count)[3]).cosh()**2 for n in range(count)]
    sines = [(2*pi*n/count).sin() for n in range(count)]
    axis, wall, left, right = [q_at(x, cosh_sq, sines) for x in
                               ("0", "0.5", "0.1715", "0.1725")]
    check(arb("0.995") < axis < arb("0.996"), "axis bracket")
    check(arb("1.008") < wall < arb("1.011"), "wall bracket")
    check(left < 1 < right, "unit crossing")
    print("PASS")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("INCONCLUSIVE", repr(exc))
        sys.exit(3)
