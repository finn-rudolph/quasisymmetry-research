"""M276. The six P5 rows on the complex null conic with a one-sided first pair.

Run from the repository root:  swarm/sw run M276 swarm/M276/nullconic.py
Rows: X162/cartesian.py (plateau, all pairs).  Ansatz (complexified; j^2 = -1):
    K = k^2 = 1 + xi,  D xi = j n xi            (clock)
    x = j n (1 - 1/K),  p = (3/2) x,  Y = j p   (so G = p^2 + Y^2 = 0 and F = n tr M = 2 n)
    first pair  (a,b)   = al  * xi   * (1,-j)
    second pair (c,d)   = ga  * xi^2 * (1,-j)
    cubic pairs (a3,b3) = al3 * xi   * (1,-j),  (c3,d3) = ga3 * xi^3 * (1,-j)
It is the member A = 1 of the complexification of X165's first-pair P4 conic (ratio -1/2).
Each row becomes a Laurent polynomial in k; its coefficients are printed as equations in the constants.
Nothing is written to disk.
"""
import sys

from flint import fmpq_mpoly_ctx

sys.path.insert(0, "swarm/X162")
import cartesian as C  # noqa: E402

profiles = "b20 b11 b02 c30 c21 c12 e40 e31 e22 e13 e04 I2 I4 pp pp2".split()
amps = "al al3 ga ga3".split()
tnames = "k ki j n ni".split() + profiles + amps
T = fmpq_mpoly_ctx.get(tnames)
tg = dict(zip(tnames, T.gens()))
k, ki, j, n, ni = (tg[s] for s in "k ki j n ni".split())
tzero, tone = T.constant(0), T.constant(1)


def tred(f):
    return ((f % (k*ki - 1)) % (n*ni - 1)) % (j*j + 1)


def TD(f):
    """d/dl on the target ring: Dk = (1/2) j n (k - ki), Dki = -(1/2) j n (ki - ki^3)."""
    half = T.constant(1)/2
    return tred(f.derivative("k")*half*j*n*(k - ki) - f.derivative("ki")*half*j*n*(ki - ki**3))


xi = k*k - 1
xval = tred(j*n*(1 - ki*ki))
P = [tred(T.constant(3)/2*xval)]
for i in range(12):
    P.append(TD(P[-1]))
# consistency of the ansatz with the two axis equations of 19
assert TD(k) == tred(k*(P[0] - xval))
Y0 = tred(j*P[0])
assert TD(xval) == tred(xval*xval + n*n*(1 - ki**4) + 2*n*Y0*ki*ki)
assert tred(P[0]*P[0] + Y0*Y0) == 0
assert TD(xi) == tred(j*n*xi)

images = []
for s in C.names:
    if s in ("u", "v"):
        images.append(tzero)
    elif s in ("k", "ki", "ni"):
        images.append(tg[s])
    elif s == "nu":
        images.append(n)
    elif s == "x":
        images.append(xval)
    elif s[0] == "P" and s[1:].isdigit():
        images.append(P[int(s[1:])])
    elif s[0] == "T" and s[1:].isdigit():
        images.append(tred(j*P[int(s[1:])]))
    elif s in profiles:
        images.append(tg[s])
    elif s == "a":
        images.append(tg["al"]*xi)
    elif s == "b":
        images.append(tred(-j*tg["al"]*xi))
    elif s == "c":
        images.append(tg["ga"]*xi**2)
    elif s == "d":
        images.append(tred(-j*tg["ga"]*xi**2))
    elif s == "a3":
        images.append(tg["al3"]*xi)
    elif s == "b3":
        images.append(tred(-j*tg["al3"]*xi))
    elif s == "c3":
        images.append(tg["ga3"]*xi**3)
    elif s == "d3":
        images.append(tred(-j*tg["ga3"]*xi**3))
    else:
        images.append(tzero)      # higher profiles and pairs, c03: absent from the six rows

rows = C.raw(top=4, plateau=True)
ik, iki = tnames.index("k"), tnames.index("ki")


def by_power(f):
    out = {}
    for mon, co in zip(f.monoms(), f.coeffs()):
        e = mon[ik] - mon[iki]
        m2 = list(mon)
        m2[ik] = 0
        m2[iki] = 0
        out.setdefault(e, {})[tuple(m2)] = co
    return {e: T.from_dict(d) for e, d in sorted(out.items())}


if __name__ == "__main__":
    for s in ("Q2", "C32", "Q3", "C43", "C42", "Q4"):
        f = tred(rows[s].compose(*images))
        parts = by_power(f)
        print("ROW", s, "terms", len(f), "powers of k:", list(parts))
        for e, g in parts.items():
            print("EQ", s, e, "::", g)
