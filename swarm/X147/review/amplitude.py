"""Independent E1 check in real Jacobi amplitude. See REVIEW.md for the bounds.

SW_MEM_GB=2 SW_CORES=8-11 SW_THREADS=1 swarm/sw run X147 swarm/X147/review/amplitude.py
"""
import sys
import flint
from flint import arb, ctx

ctx.prec = 160
pi = arb.pi()
k = arb(9) / 4
terms, grid = 112, 1536
inc = []
coef = arb(1)
for n in range(1, terms+1):
    coef = coef * (2*n-1) / (4*n)
    inc.append((arb(2*n-1)/(2*n), arb(1)/(2*n), coef, coef/(2*n-1)))
tail = arb(0, arb(2)**(1-terms))


def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def integrals(v):
    """F(v | 1/2), E(v | 1/2) and dF/dv, by real sine moments."""
    require(abs(v) < 2, "amplitude outside tail estimate")
    sn, cn = v.sin_cos()
    square = sn*sn
    prod = sn*cn
    I = U = V = v
    for ratio, inv, a, b in inc:
        I = ratio*I - inv*prod
        U = U + a*I
        V = V - b*I
        prod = prod*square
    return U+tail, V+tail, 1/(1-square/2).sqrt()


def phase(v, kind):
    U, V, jac = integrals(v)
    if kind == "u":
        return U, jac
    val = (c-1)*(U-K) + V-E
    if kind == "s":
        return val, (c-v.sin()**2/2)*jac
    if kind == "r":
        return -val - v.cos()/(v.sin()*jac), (1/v.sin()**2-c)*jac
    raise ValueError(kind)


def solve(target, guess, kind):
    """Use Newton only for the midpoint. Validate a bracket by strict signs."""
    v = guess.mid()
    for _ in range(8):
        y, slope = phase(v, kind)
        v = (v+(target-y)/slope).mid()
        if abs(y-target) < arb("1e-24"):
            break
    rad = arb("1e-25") if kind == "u" else arb("1e-20")
    require(0 < v-rad and v+rad < pi/2, "outside principal amplitude")
    require(phase(v-rad,kind)[0] < target < phase(v+rad,kind)[0],
            "sign bracket failed for " + kind)
    return v+arb(0, rad.upper())


def radius(bound):
    return arb(0, (2*bound/((arb(grid)/40).exp()-1)).upper())


def main():
    global K, E, c
    print("python-flint", flint.__version__, "bits", ctx.prec,
          "sine moments", terms, "midpoints", grid)
    K, E, _ = integrals(pi/2)
    c = E/K
    print("K", K, "c", c)
    require(arb(".72") < c < arb(".73"), "c outside bounds")
    R = solve(arb(9)/10, arb(".85"), "u")
    S = solve(arb(1)/2, arb(".49"), "u")
    fr, gs = phase(R, "r")[0], phase(S, "s")[0]
    d = -fr
    require(0 < d < -gs and d < gs+2*((c-1)*K+E) and k*d < pi/2, "edge")
    edge = 4*(k*d).sin()**2
    print("edge", edge)
    require(arb("2.93618") < edge < arb("2.93619"), "edge enclosure")
    # Fold both midpoint sums into (0, pi/2) by the reflection symmetries.
    nodes = []
    for j in range(grid//4):
        v = (2*j+1)*pi/grid
        U, V, jac = integrals(v)
        nodes.append((v.sin(), jac, (k*(V-c*U)).cosh()**2))

    def weight(x):
        r, s = solve(fr+x, R, "r"), solve(gs+x, S, "s")
        return 1/(1/r.sin()**2-c) + 1/(c-s.sin()**2/2)

    for level, lo, hi in [("0",".995",".996"), (".5","1.008","1.011"),
                          (".1715",".99999","1"), (".1725","1","1.00003")]:
        t = arb(level)/4
        den = sum(jac/(ch-t).sqrt() for _,jac,ch in nodes)/len(nodes) + radius(4)
        num = arb(0)
        if level == "0":
            num = weight(arb(0))
        else:
            for sine, _, _ in nodes:
                u = t.sqrt()*sine
                x = u.asin()/k
                num += (weight(x)+weight(-x))/(1-u*u).sqrt()
            num = num/(2*len(nodes)) + radius(14)
        q = num/(k*den)
        print("psi", level, "q", q, flush=True)
        require(arb(lo) < q < arb(hi), "q not enclosed")
    print("PASS")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("INCONCLUSIVE", repr(exc))
        sys.exit(3)
