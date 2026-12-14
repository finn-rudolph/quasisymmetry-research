"""Internal replay of RankOneSources and RankOneRows against X157/disk.py.
Use SW_CORES=0-3 SW_THREADS=1 swarm/sw run X177 /absolute/path/to/compare.py.

A polynomial here is a list of homogeneous parts. Truncate products only
above their last use. X157 supplies the coefficient ring, the arclength
derivation modulo Riccati and earlier Df solves, and the reference outputs.
No Lean computation or independent proof is claimed.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X157"))
from disk import Disk


class Slice(Disk):
    def make_H(self):
        super().make_H()
        self.H[3] += self.g["j"]*(self.z-self.s*self.x)**3/6


def compare(case):
    V = case == "V"
    if case == "slice":
        r = Slice("L", 2)
    else:
        r = Disk(case, 4, bc=1)
    r.run()
    n = r.top
    K, inv, x, z, s = r.K, r.r, r.x, r.z, r.s
    red, D, zero, one = r.red, r.D, r.zero, r.one
    I, P, P1, A1, a, d, e, j, p, T = r.get("I P P1 A1 a d e j p0 t0")
    if V:
        a = zero
    elif case != "slice":
        j = zero
    y = z-s*x
    H = [zero, zero, red((r.h*x*x+r.b*y*y)/2),
         red((a*x**3+3*d*x*x*y+3*e*x*y*y+j*y**3)/6)]
    for m in range(4, n+2):
        H.append(red(sum(r.g[f"H{m-i}{i}"]*x**(m-i)*y**i for i in range(m+1))))
    for i in range(2, n+2):
        assert H[i] == r.H[i]

    def conv(A, B, m):
        return red(sum((A[i]*B[m-i] for i in range(m+1)
                        if i < len(A) and m-i < len(B)), zero))

    def mul(A, B):
        return [conv(A, B, i) for i in range(n+1)]

    def add(*args):
        return [red(sum(col, zero)) for col in zip(*args)]

    def scale(c, A):
        return [red(c*t) for t in A]

    def deriv(A, name):
        return [r.diff(v, name) for v in A[1:]] + [zero]

    invF = [(-1)**i*(i+1)*x**i for i in range(n+1)]
    tail = add(scale(-2*I-P, H), scale(A1/2, mul(H, H)))
    eu = [red(x*r.diff(t, "x")+z*r.diff(t, "z")) for t in H]
    pH, aH = scale(P1, H), scale(A1, H)
    pH[0], aH[0] = P, -2*I-P
    q, lam = [one], [I]
    for m in range(1, n+1):
        q.append(red(-conv(tail, q, m)-conv(lam, eu, m)))
        if m < n:
            lam.append(red(-conv(invF, pH, m)-conv(q, aH, m))/(m+2))
    assert q == [r.q[i] for i in range(n+1)]
    assert lam == [r.Lam[i] for i in range(n)]
    Hx, Hz = deriv(H, "x"), deriv(H, "z")
    shear = [zero] + scale(x*D(s), q)
    radial = mul(lam, invF)

    def adv(A):
        return add(mul(q, list(map(D, A))), mul(scale(-one, Hz), deriv(A, "x")),
                   mul(add(Hx, shear), deriv(A, "z")))

    def velocity(U):
        a, b, c = U
        L, tau = p-r.X, T+I-r.b*inv
        return (add(adv(a), mul(q, add(scale(-L, a), scale(-K*tau, b), scale(K, c)))),
                add(adv(b), mul(q, add(scale(L, b), scale(inv*tau, a)))),
                add(adv(c), q, scale(-one, mul(q, a))))

    def metric(A, B):
        return add(scale(inv, mul(A[0], B[0])), scale(K, mul(A[1], B[1])), mul(A[2], B[2]))

    def column(U, name):
        return [deriv(a, name) for a in U]

    def pair(U):
        W = velocity(U)
        return (add(metric(W, column(U, "x")), [zero]+scale(z, radial)),
                add(metric(W, column(U, "z")), [zero]+scale(-x, radial)))

    def det(A, B, C):
        terms = []
        for i in range(3):
            j, k = (i+1) % 3, (i+2) % 3
            terms.append(mul(add(mul(A[j], B[k]), scale(-one, mul(A[k], B[j]))), C[i]))
        return add(*terms)

    def curl(U, m):
        E1, E2 = pair(U)
        return red(r.diff(E2[m], "x")-r.diff(E1[m], "z"))

    U = [[zero, a]+[zero]*(n-1) for a in (x, z, zero)]
    for m in range(2, n+1):
        E1, E2 = pair(U)
        U[2][m] = -red(x*E1[m-1]+z*E2[m-1])/m
        W = velocity(U)
        U[0][m] = red(metric(W, W)[m]-invF[m])/2
        jac = det(column(U, "x"), column(U, "z"), velocity(U))
        U[1][m] = -red(jac[m-1]-mul(q, invF)[m-1]).integral(r.idx["z"])
        before = curl(U, m)

        # A trial with an independent value and first derivative.
        trial, trialD = r.get("P2 A2")
        r.der["P2"] = trialD
        U[1][m] += trial*x**m
        inc = m*K*((trialD-(m+1)*r.X*trial)*x**(m-1)-(m-1)*r.b*trial*x**(m-2)*z)
        assert not red(curl(U, m)-before-inc)
        U[1][m] -= trial*x**m
        if V:
            f = red(inv*r.coeff(before, x=m-2, z=1))/(m*(m-1))
        else:
            f = r.g[f"f{m}"]
            assert D(f) == -red(inv*r.coeff(before, x=m-1, z=0))/m
        U[1][m] += f*x**m
        assert all(not red(U[i][m]-r.vec[m][i]) for i in range(3))
        R = curl(U, m)
        for i in range(m):
            assert r.coeff(R, x=m-1-i, z=i) == r.rows.get((m, i), zero)
        if m == 2 and not V:
            energy = p*p+T*T+K/4
            assert not red(r.rows[2, 1]-4*D(energy)-K*(d-2*s*e+s*s*j)-inv*j)
        if m == 2 and V:
            # X157/algebraic (4), already in corrected variables.
            G, X, coeff, B = p*p+T*T, r.X, 2-e, j/3
            first = (4*D(D(G))-(8*p+2*X)*D(G)-4*X*p*(G-I*I)+8*G*inv**2
                     + inv*(coeff-12*T*G-8*I*G+4*(T*I**2+T*D(p)-p*D(T))-12*B*p)
                     + K*(coeff*X**2-6*X*p+2*D(p))-4*T*(1+coeff)+4*I+12*X*T*B-2*P)
            assert not red(r.rows[2, 0]-first)
        print(case, m, "shape, free increment, pivot and all curl columns agree")


if __name__ == "__main__":
    for name in ["slice", "L", "V"]:
        compare(name)
