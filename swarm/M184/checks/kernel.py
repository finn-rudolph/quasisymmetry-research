"""Exact rank check of the frozen trace system X154 continuation (10)-(11) at a circular core point.

Run from the repository root:
    SW_THREADS=1 SW_MEM_GB=2 SW_CORES=0-3 swarm/sw run M184 swarm/M184/checks/kernel.py

Unknowns: two vector cubics W, Z in (x, y, t) (Cartesian components in the frame N=e_x, L=e_y, T=e_t),
60 coefficients.  Equations, with all coefficients frozen at the core point:
  B.W = 0, B.Z + (1/2) W.gradF = 0, (B.grad)W = 0, (B.grad)Z = 0, div W = 0, div Z = 0,
  c.W = 0, grad(DH).W + c.Z = 0,
  G.Lap W + P.Lap Z + 2 (c.grad) tr(M grad Z) = 0.
Frozen data at a core point of a circle (from X154 section 3): B = b T, c = c0 N, gradF = 2 c0 N (dp = 0
on the axis), P tangent, L(DH) = c0*beta with beta = N.M L, M_ij = d_j B_i trace free with
M T = (c0/b) N and M^T T = (c0/b) N (from D B = c and grad F = 2 M^T B).  Other entries free.
The X154 claim: the kernel is zero iff beta != 0 (given c0 != 0).
We check: (i) symbolic kernel dimension over Q(b, c0, beta, free entries) is 0;
(ii) at beta = 0 the kernel is nonzero (sanity: the hypothesis is used);
(iii) the same at random rational points (exact).
Exit status 3 on an unexpected outcome.
"""
import random
import sys

import sympy as sp

x, y, t = V3 = sp.symbols("x y t")
rng = random.Random(1841)


def cubics():
    return [x**a * y**b * t**(3 - a - b) for a in range(4) for b in range(4 - a)]


def setup(vals):
    b, c0, beta, mNN, mLN, g1, g2, g3, pT, h1, h3 = vals
    B = sp.Matrix([0, 0, b])
    c = sp.Matrix([c0, 0, 0])
    gradF = 2 * c
    # M_ij = d_j B_i, rows/cols in order (N, L, T)
    M = sp.Matrix([[mNN, beta, c0 / b],
                   [mLN, -mNN, 0],
                   [c0 / b, 0, 0]])
    G = sp.Matrix([g1, g2, g3])
    P = sp.Matrix([0, 0, pT])
    gDH = sp.Matrix([h1, c0 * beta, h3])
    mons = cubics()
    coeffs = sp.symbols("w0:60")
    W = sp.Matrix([sum(coeffs[10 * i + k] * mons[k] for k in range(10)) for i in range(3)])
    Z = sp.Matrix([sum(coeffs[30 + 10 * i + k] * mons[k] for k in range(10)) for i in range(3)])

    def grad_vec(F):  # (grad F)_ij = d_j F_i
        return sp.Matrix(3, 3, lambda i, j: sp.diff(F[i], V3[j]))

    lap = lambda f: sum(sp.diff(f, v, 2) for v in V3)
    div = lambda F: sum(sp.diff(F[i], V3[i]) for i in range(3))
    Dd = lambda F: F.applyfunc(lambda f: sum(B[i] * sp.diff(f, V3[i]) for i in range(3)))
    eqs = []
    eqs.append(B.dot(W))
    eqs.append(B.dot(Z) + W.dot(gradF) / 2)
    eqs += list(Dd(W)) + list(Dd(Z))
    eqs.append(div(W))
    eqs.append(div(Z))
    eqs.append(c.dot(W))
    eqs.append(gDH.dot(W) + c.dot(Z))
    trMZ = (M * grad_vec(Z)).trace()
    eqs.append(G.dot(W.applyfunc(lap)) + P.dot(Z.applyfunc(lap))
               + 2 * sum(c[i] * sp.diff(trMZ, V3[i]) for i in range(3)))
    rows = []
    for e in eqs:
        e = sp.expand(e)
        if e == 0:
            continue
        poly = sp.Poly(e, *V3)
        for coeff in poly.coeffs():
            rows.append([sp.diff(coeff, w) for w in coeffs])
    return sp.Matrix(rows), coeffs


syms = sp.symbols("b c0 beta mNN mLN g1 g2 g3 pT h1 h3", nonzero=True)
A, _ = setup(syms)
r = A.rank(simplify=True)
print("symbolic rank (generic parameters):", r, "of 60")
ok = (r == 60)

A0, _ = setup([syms[0], syms[1], 0] + list(syms[3:]))
r0 = A0.rank(simplify=True)
print("symbolic rank at beta = 0:", r0, "of 60 (kernel dimension", 60 - r0, ")")
ok = ok and r0 < 60

for trial in range(5):
    vals = [sp.Rational(rng.choice([-1, 1]) * rng.randint(1, 9), rng.randint(1, 5)) for _ in range(11)]
    Ar, _ = setup(vals)
    rr = Ar.rank()
    print(f"random point {trial}: rank {rr}")
    ok = ok and rr == 60

if not ok:
    print("UNEXPECTED OUTCOME")
    sys.exit(3)
print("kernel of (10)-(11) is zero for beta != 0, c0 != 0; nonzero at beta = 0")
