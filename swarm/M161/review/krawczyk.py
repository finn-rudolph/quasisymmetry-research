"""M161 referee, check 3: interval (Krawczyk) certificate of a zero of beta on the family of degenerate real level-4
helices, with the q-form engine qeng.py evaluated in mpmath interval arithmetic (iv, outward rounding) and forward
automatic differentiation over intervals for the Jacobian enclosure.

Square system F(u) = 0, u = (t0, qR, qI, omF, nu), (omG, lFG, lGG) fixed at the brief writer's decimals (exact
rationals, enclosed):
  F1, F2 = Re, Im det M(i nu) / Sd ;  F3, F4 = Re, Im (dR0 . v) / Sr,  v = cross(rows 0, 1 of M(i nu)) ;
  F5 = Re beta / Sb   (Sd, Sr, Sb fixed positive rationals).
Krawczyk: K = m - Y F(m) + (I - Y F'(X)) (X - m); K inside int X proves a unique zero in X, and the Jacobian enclosure
F'(X) is then nonsingular (the zero is regular: beta changes sign along the family through it).
Also encloses over X: hF, det M(0) (J invertible), |v|^2, g2 > 0, Im beta, and the other quantities quoted.
Usage: swarm/sw run M161 swarm/M161/review/krawczyk.py [radius]
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
from fractions import Fraction
from mpmath import mp, iv, mpf, nstr
import qeng as Q

mp.dps = 40
iv.dps = 40
HERE = os.path.dirname(__file__)
FIXS = ["-8.572711979", "1.2144280255", "-1.5558272885"]
SD, SR, SB = Fraction(1, 10 ** 0), Fraction(1), Fraction(1)


class NumIV(Q.Num):
    def __init__(self, n=None):
        self.kind = "iv"
        self.R = iv.mpf
        self.n = n

    def fr(self, x):
        x = Fraction(x)
        v = iv.mpf(x.numerator) / iv.mpf(x.denominator)
        if self.n is None:
            return v
        return Q.Dual(v, [iv.mpf(0)] * self.n)


def F(u, num, scales):
    t0, qR, qI, oF, nu = u
    fix = [num.fr(Fraction(s)) for s in FIXS]
    par = [t0, qR, qI, oF] + fix
    r = Q.analyse(par, nu, num)
    sd, sr, sb = [num.fr(s) for s in scales]
    out = [r["det"].re / sd, r["det"].im / sd, r["r0v"].re / sr, r["r0v"].im / sr, r["beta"].re / sb]
    return out, r


def val(x):
    return x.v if isinstance(x, Q.Dual) else x


def main():
    rad = mpf(sys.argv[1]) if len(sys.argv) > 1 else mpf(10) ** -20
    t00 = time.time()
    m = [mpf(x) for x in open(os.path.join(HERE, "zero2_point.txt")).read().split()]
    # scales from a float evaluation at m
    nmp = Q.Num("mp")
    r = Q.analyse(m[:4] + [mpf(s) for s in FIXS], m[4], nmp)
    absc = lambda z: abs(mp.mpc(z.re, z.im))
    sd = sum(absc(r["M"][0][j]) for j in range(3)) * sum(absc(r["M"][1][j]) for j in range(3)) * \
        sum(absc(r["M"][2][j]) for j in range(3))
    sr = sum(absc(x) * absc(y) for x, y in zip(r["rlin"], r["v"]))
    sb = r["g2"]
    scales = [Fraction(nstr(s, 6)) for s in (sd, sr, sb)]
    print(f"midpoint m = {[nstr(x, 25) for x in m]}\nscales (exact rationals) {[float(s) for s in scales]}, radius {nstr(rad, 3)}")
    # F at the midpoint, thin intervals
    ni = NumIV(None)
    mi = [iv.mpf(x) for x in m]          # exact binary values of m
    Fm, rm = F(mi, ni, scales)
    print("F(m) enclosures:", [nstr(x.delta, 3) + " wide, mid " + nstr(x.mid, 3) for x in Fm], f"[{time.time() - t00:.0f}s]",
          flush=True)
    # Jacobian enclosure over X = m + [-rad, rad]^5
    nd = NumIV(5)
    X = [iv.mpf([x - rad, x + rad]) for x in m]
    Xd = [Q.Dual(X[k], [iv.mpf(1 if j == k else 0) for j in range(5)]) for k in range(5)]
    FX, rX = F(Xd, nd, scales)
    JX = [[FX[i].g[j] for j in range(5)] for i in range(5)]
    print(f"Jacobian enclosure done [{time.time() - t00:.0f}s]", flush=True)
    Jmid = mp.matrix([[JX[i][j].mid for j in range(5)] for i in range(5)])
    Y = mp.inverse(Jmid)
    Yi = [[iv.mpf(Y[i, j]) for j in range(5)] for i in range(5)]
    K = []
    for i in range(5):
        s = mi[i] - sum((Yi[i][k] * Fm[k] for k in range(5)), iv.mpf(0))
        for j in range(5):
            cij = (iv.mpf(1) if i == j else iv.mpf(0)) - sum((Yi[i][k] * JX[k][j] for k in range(5)), iv.mpf(0))
            s = s + cij * (X[j] - mi[j])
        K.append(s)
    inside = all((K[i].a > X[i].a) and (K[i].b < X[i].b) for i in range(5))
    names = ["t0", "qR", "qI", "omF", "nu"]
    for i in range(5):
        print(f"   {names[i]}: K = [{nstr(K[i].a, 30)}, {nstr(K[i].b, 30)}]  (X half-width {nstr(rad, 2)}; "
              f"K width {nstr(K[i].delta, 3)})")
    print(f"KRAWCZYK: K inside int X: {inside}")
    U, Sv, V = mp.svd_r(Jmid)
    print(f"   singular values of mid F'(X): {[nstr(Sv[i], 4) for i in range(5)]}")
    # enclosures over X of the side quantities (values of the Dual evaluation)
    cs = rX["cs"]
    v = lambda z: val(z)
    print(f"   hF in {v(cs['hF'].re)};  hFF in {v(cs['hFF'].re)}")
    print(f"   lFF in {v(cs['lFF'].re)};  hFFF in {v(cs['hFFF'].re)}")
    print(f"   imaginary parts dropped (hF, hFF, lFF, hFFF): {[v(x) for x in rX['imag']]}")
    d0 = Q.det3(rX["M0"])
    print(f"   det M(0) in Re {v(d0.re)}, Im {v(d0.im)}   (J invertible iff det M(0) != 0)")
    print(f"   |v|^2 in {v(rX['vn'])};  g2 in {v(rX['g2'])}")
    print(f"   Im beta in {v(rX['beta'].im)};  Re beta in {v(rX['beta'].re)}")
    print(f"   t0 in {X[0]}, |q0|^2 in {X[1] ** 2 + X[2] ** 2}")
    print(f"[done in {time.time() - t00:.0f}s]")
    if not inside:
        sys.exit(3)


if __name__ == "__main__":
    main()
