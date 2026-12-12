"""Independent interval transfer for the two limiting Robin crossings.

No special-function ODE solver. Start at r=d/4 with the real regular
series, then use disks about successive positive radii. See REVIEW.md.
"""
from flint import arb, ctx, fmpq


ctx.prec = 440


def demand(test, message):
    if not test:
        raise SystemExit("Inconclusive: " + message)


def transfer(p, gamma, d):
    # (H, D H/p), H/r**p -> 1. Expand in z = (r-r0)/r0 on each step.
    c = p * (p + 2)
    count = 240
    coeff = arb(1)
    h = v = arb(1)
    for k in range(1, 100):
        coeff *= -(4*(k-1)*(p+k-1)+gamma*(p+2*k-2+c))/(64*k*(p+k))
        h += coeff
        v += coeff*(p+2*k)/p
    start_err = arb(0, arb(404) / 16**100)
    r = d/4
    h, v = (h + start_err) * r**p, (v + start_err) * r**p
    tail = 2**26 * (arb(3)/8)**count
    while True:
        q = r*r/(d*d+r*r)
        last = r*9/8 >= 1
        z = 1/r-1 if last else arb(1)/8
        demand(z > 0 and z < arb(126)/1000, "step")
        if last:
            demand(z < arb(1)/8, "last disk")
        err = arb(0, tail*(abs(h)+abs(v)))
        # Multiply the ODE by (1+z)(1+2qz+qz^2) before taking coefficients.
        h1 = h2 = v1 = v2 = arb(0)
        H, V = h, v
        power = arb(1)
        for k in range(count-1):
            rh = q*(2*h1 + h2)
            rv = q*(2*v1 + v2)
            dh = k*h + q*(2*k*h+3*(k-1)*h1+(k-2)*h2)
            dv = k*v + q*(2*k*v+3*(k-1)*v1+(k-2)*v2)
            hnew = (p*(v+rv)-dh)/(k+1)
            vnew = (p*(h+rh)-gamma*((p+2)*(q*h+rh)+q*v+rv)-dv)/(k+1)
            h2, h1, h = h1, h, hnew
            v2, v1, v = v1, v, vnew
            power *= z
            H += power*h
            V += power*v
        h, v = H+err, V+err
        if last:
            return h, p*v+c*h
        r *= arb(9)/8


def crossing(p, d, lo, hi):
    c = p*(p+2)
    g = arb(lo).union(arb(hi))
    demand(g > 0 and g < arb(63)/100, "range")
    for bound, sign in [(lo, 1), (hi, -1)]:
        H, W = transfer(p, arb(bound), d)
        print(p, bound, "H", H.str(12), "W", W.str(12))
        demand(H > 0 and sign*W > 0, "bracket")
    for j in range(1, p):
        H, W = transfer(j, g, d)
        print("lower mode", j, "W", W.str(12))
        demand(W > 0, "coincidence")
    # First zero test with the conjugated equation in log radius.
    k = (c*g-p*p-g*g/4).sqrt()
    demand(p*p-c*g/2 > 0 and k > 0, "inner potential")
    demand(arb.pi()/2-k*d.log() < 2*arb.pi()-(k/(c-g/2)).atan(), "angle")
    d2 = d*d
    normalized_area = (1+d2-d2*(d2/(1+d2))**(g/2))/(2+g)
    print("gamma", g.str(20), "amplitude",
          (normalized_area*(2 if p == 1 else arb(1)/4)).str(18))


if __name__ == "__main__":
    crossing(3, arb(1)/1024, fmpq(2810705626073198037,4503599627370496000),
             fmpq(11242822504292792159,18014398509481984000))
    crossing(1, arb(-40).exp(), fmpq(345263400,10**9), fmpq(345263402,10**9))
    print("Both Robin brackets and lower-mode separations verified.")
