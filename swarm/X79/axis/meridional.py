"""Finite V(B) jets by cylindrical evolution on a meridional section.

Coordinates x=R-R0, y=z, theta=phi. The unknown initial components are
(A,Z,e) where v=A e_R + R e e_phi + Z e_z. See reduction.md for C,H.
This modular implementation uses the GS recursion only from axis_seed.
"""

import argparse
import json
import sys
from math import comb
from pathlib import Path

import numpy as np
from flint import nmod_mat

BRIEF = Path(__file__).resolve().parents[1] / "brief"
sys.path.insert(0, str(BRIEF))
from axis_seed import gs_axis_series, scalar


class Bivariate:
    def __init__(self, n, p):
        self.n, self.p = n, p
        self.mons = [(d-j, j) for d in range(n+1) for j in range(d+1)]
        self.index = {m: i for i, m in enumerate(self.mons)}
        self.size = len(self.mons)
        self.one = self.coefficients({(0, 0): 1})
        self.x = self.coefficients({(1, 0): 1})
        self.y = self.coefficients({(0, 1): 1})
        self.products = [(i, j, self.index[a+c, b+d])
                         for i, (a, b) in enumerate(self.mons)
                         for j, (c, d) in enumerate(self.mons)
                         if a+b+c+d <= n]
        self.dx, self.dy = [self.derivative(k) for k in range(2)]

    def coefficients(self, terms):
        return np.array([terms.get(m, 0) % self.p for m in self.mons], dtype=np.int64)

    def operator(self, coeff):
        out = np.zeros((self.size, self.size), dtype=np.int64)
        for i, j, k in self.products:
            out[k, j] = coeff[i]
        return out

    def mul(self, a, b):
        return (self.operator(a) @ b) % self.p

    def inverse(self, a):
        c = pow(int(a[0]), -1, self.p)
        h = (self.one - c*a) % self.p
        v = self.one
        for _ in range(self.n):
            v = (self.one + self.mul(h, v)) % self.p
        return c*v % self.p

    def derivative(self, k):
        out = np.zeros((self.size, self.size), dtype=np.int64)
        for j, (a, b) in enumerate(self.mons):
            if k == 0 and a:
                out[self.index[a-1, b], j] = a
            elif k == 1 and b:
                out[self.index[a, b-1], j] = b
        return out


def field_ratios(T, R0, F, G, I, P):
    """Return s=psi_z/I, t=-psi_R/I, R in the meridional ring."""
    n, p = T.n, T.p
    rho = scalar(R0, p)
    coeff = gs_axis_series(n+1, p, R0, list(F), list(G), list(I), list(P))
    # Substitute Q=(rho+x)^2-rho^2 exactly, differentiating BEFORE truncation.
    terms = [{}, {}, {}]
    for j in range(n+2):
        for k in range(n+2-j):
            c = int(coeff[j, k])
            for m in range(j+1):
                deg = j+m
                a = c*comb(j, m)*pow(2*rho, j-m, p) % p
                for dest, xdeg, ydeg, mult in [(0, deg, k, 1), (1, deg, k-1, k),
                                              (2, deg-1, k, deg)]:
                    if min(xdeg, ydeg) >= 0 and xdeg+ydeg <= n:
                        dst = terms[dest]
                        dst[xdeg, ydeg] = (dst.get((xdeg, ydeg), 0)+mult*a) % p
    psi, dy, dx = [T.coefficients(v) for v in terms]
    Ifield = np.zeros_like(psi)
    for v in reversed(I):
        Ifield = (T.mul(Ifield, psi) + scalar(v, p)*T.one) % p
    rec = T.inverse(Ifield)
    return T.mul(rec, dy), -T.mul(rec, dx) % p, (rho*T.one + T.x) % p


def evolution(T, s, t, R):
    p, op, mul = T.p, T.operator, T.mul
    dx, dy = T.dx, T.dy
    r2 = op(mul(R, R))
    rs, rt = [op(mul(R, v)) for v in (s, t)]
    ss, st, tt = [op(mul(a, b)) for a, b in ((s, s), (s, t), (t, t))]
    ident = np.eye(T.size, dtype=np.int64)
    zero = np.zeros((T.size, T.size), dtype=np.int64)
    H = np.block([
        [-2*rs@dx - rt@dy, -rt@dx, -r2@dx],
        [-rs@dy, -rs@dx - 2*rt@dy, -r2@dy],
        [ss@dx + st@dy - op(T.inverse(R)), st@dx + tt@dy, zero],
    ]) % p
    C = np.hstack(((ident+ss)@dx+st@dy, st@dx+(ident+tt)@dy, zero)) % p
    return C, H


def meridional_matrix(L, p, R0, F, G, I, P):
    T = Bivariate(L-1, p)
    s, t, R = field_ratios(T, R0, F, G, I, P)
    C, H = evolution(T, s, t, R)
    blocks = []
    row_labels = []
    for j in range(L-1):
        keep = comb(L-j, 2)  # bivariate coefficients through L-2-j
        C = C[:keep, :]
        blocks.append(C)
        row_labels.extend((j, mon) for mon in T.mons[:keep])
        C = (C @ H) % p
    columns = [(v, mon) for v in ["A", "Z", "e"] for mon in T.mons]
    return np.vstack(blocks), row_labels, columns


def main():
    import random
    from axis_strata import generic
    from axis_seed import axis_rank

    ap = argparse.ArgumentParser()
    ap.add_argument("--stages", type=int, nargs="+", default=[6, 8, 9, 10])
    ap.add_argument("--primes", type=int, nargs="+", default=[40009, 40031])
    args = ap.parse_args()
    gen = random.Random(792)
    cases = [
        ("Solovev_c2", dict(R0=1, F=[0, 0, 1], G=[], I=[1], P=[0, -12])),
        ("Solovev_c4", dict(R0=1, F=[0, 0, 1], G=[], I=[1], P=[0, -16])),
        ("generic", generic(gen)[0]),
        ("round", generic(gen, circular=True)[0]),
    ]
    for p in args.primes:
        for L in args.stages:
            for label, params in cases:
                M, _, _ = meridional_matrix(L, p, **params)
                rank = nmod_mat(M.tolist(), p).rank()
                null = M.shape[1] - rank
                old = axis_rank(L, p, **params)
                assert old["residual_max"] == 0
                print(json.dumps(dict(case=label, L=L, p=p, V_shape=M.shape,
                                      V_rank=rank, V_nullity=null,
                                      predicted_J_nullity=null+4*L-1,
                                      measured_J_nullity=old["nullity"])), flush=True)
                assert old["nullity"] == null + 4*L - 1
    print("PASS", flush=True)


if __name__ == "__main__":
    main()
