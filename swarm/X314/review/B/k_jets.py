"""Sub-referee B, independent check of Theorem K section 4 (closed-resonance.md).

Independent of normal_check.py: works in the UNSCALED variables of Lemma 9 / Theorem K (3), magnetic time s,
does not use the lane's rescaling, the lane's equations (4)-(6), or its elimination order.

Relations used (all from Lemma 9 (1),(3) and K (3)), with K=(x,y) in the parallel frame, x(0)=sqrt(N), y(0)=0:
  x' = a x - b y,  y' = d x - a y                         (Lemma 9 (1), a(s) unknown)
  Nn = x^2+y^2,  H*sqrt(Nn) = Nn/(g + dl*x*y)              (K (3): sqrt(Nn)/H = gamma + delta x y)
  zdot = (x y' - y x') + H sqrt(Nn)                        (Lemma 9 (3): W = zdot - H sqrt(N))
  zddot = H (sqrt Nn)' = Nn'/(2 (g + dl x y))              (Lemma 9 (3), Newton z-component)
  Nn'^2/4 + (1+Nn) zdot^2 = Nn                             (Lemma 9 (3), unit speed)
Scale x = sqrt(N) X, y = sqrt(N) Y, so only N appears.
E2_0 fixes a_0; E1_k (k>=1) fixes a_k (coefficient 2 N^2 a_0); the remaining E1_0, E2_1..E2_K are polynomial
constraints on (N, g, dl, b, d).  Singular then saturates by g*dl*N*d and tests for the unit ideal.
"""
import sys
import traceback
import sympy as sp

K = 5  # highest order of E2 used


def mul(p, q, L):
    return [sp.expand(sum(p[i] * q[k - i] for i in range(k + 1))) for k in range(L)]


def inv(p, L):
    # p[0] nonzero
    z = [sp.Integer(0)] * L
    z[0] = 1 / p[0]
    for k in range(1, L):
        z[k] = sp.together(-sum(p[i] * z[k - i] for i in range(1, k + 1)) / p[0])
    return z


def main():
    N, g, dl, b, d = sp.symbols("N g dl b d")
    L = K + 3
    asym = sp.symbols(f"a0:{L}")
    sol = {}

    def build(avals):
        a = list(avals)
        X = [sp.Integer(1)] + [sp.Integer(0)] * (L - 1)
        Y = [sp.Integer(0)] * L
        for k in range(L - 1):
            aX = mul(a, X, k + 1)[k]
            aY = mul(a, Y, k + 1)[k]
            X[k + 1] = sp.together((aX - b * Y[k]) / (k + 1))
            Y[k + 1] = sp.together((d * X[k] - aY) / (k + 1))
        XX = mul(X, X, L); YY = mul(Y, Y, L); XY = mul(X, Y, L)
        Nn = [N * (XX[k] + YY[k]) for k in range(L)]
        den = [g + dl * N * XY[0]] + [dl * N * XY[k] for k in range(1, L)]
        iden = inv(den, L)
        aXY = mul(a, XY, L)
        zd = [N * (d * XX[k] - 2 * aXY[k] + b * YY[k]) for k in range(L)]
        q = mul(Nn, iden, L)
        zd = [zd[k] + q[k] for k in range(L)]
        Nd = [(k + 1) * Nn[k + 1] for k in range(L - 1)] + [None]
        zdd = [(k + 1) * zd[k + 1] for k in range(L - 1)] + [None]
        M = L - 1
        Nd2 = mul(Nd[:M], Nd[:M], M)
        zd2 = mul(zd[:M], zd[:M], M)
        onepN = [1 + Nn[0]] + Nn[1:M]
        E1 = [sp.together(Nd2[k] / 4 + mul(onepN, zd2, M)[k] - Nn[k]) for k in range(M)]
        r = mul(Nd[:M], iden[:M], M)
        E2 = [sp.together(zdd[k] - r[k] / 2) for k in range(M)]
        return E1, E2

    # Solve order by order.  Unknown a_k are symbols until fixed.
    avals = list(asym)
    E1, E2 = build(avals)
    a0 = sp.solve(sp.numer(sp.together(E2[0])), asym[0])
    assert len(a0) == 1, a0
    a0 = sp.factor(a0[0])
    print("a0 =", a0)
    avals[0] = a0
    for k in range(1, K + 1):
        E1, E2 = build(avals)
        e = sp.numer(sp.together(E1[k]))
        cf = sp.Poly(e, asym[k])
        assert cf.degree() == 1, (k, cf.degree())
        ak = sp.factor(sp.solve(e, asym[k])[0])
        avals[k] = ak
        print(f"a{k} solved; coefficient of a{k} in E1_{k}:", sp.factor(cf.coeffs()[0]))
    E1, E2 = build(avals)
    cons = [sp.factor(sp.numer(sp.together(E1[0])))]
    for k in range(1, K + 1):
        cons.append(sp.factor(sp.numer(sp.together(E2[k]))))
    for i, c in enumerate(cons):
        print(f"constraint {i}: total degree", sp.Poly(c, N, g, dl, b, d).total_degree(),
              "terms", len(sp.Poly(c, N, g, dl, b, d).terms()))
    # Write the polynomials for Singular.
    with open("swarm/X314/review/B/k_jets_polys.txt", "w") as fh:
        for c in cons:
            fh.write(str(sp.expand(c)).replace("**", "^") + "\n")
    print("wrote", len(cons), "polynomials")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
