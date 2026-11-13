"""Linearised strong QS (no force balance) at the SHEARED PINCH (twisted, straight lines, non-Killing):
  e = (0, sin kx, cos kx), w = y cos kx - z sin kx, l = y sin kx + z cos kx, B = f(x,w) e,
  u = c e - (c_w/k) xhat + (c_x/k - l c_w) e_perp,  c = c(f)   (contact Hamiltonian field of c; NOTES L7).
Question: are there strong-QS deformations beyond the straight-line family (f: one function of two variables)?
Run: swarm/sw run C4 swarm/C4/lin_pinch.py N
"""
import sys, math
import numpy as np
import jax, jax.numpy as jnp
from pjets import PAlg
from lin_strongqs import count, polyser, dpoly

jax.config.update("jax_enable_x64", True)


def trig(A, X, x0, k):
    dx = X - A.const(x0)
    c, s = A.const(0.0), A.const(0.0)
    term = A.const(1.0)
    for n in range(A.N + 1):
        c = c + math.cos(k * x0 + n * math.pi / 2) * k**n / math.factorial(n) * term
        s = s + math.sin(k * x0 + n * math.pi / 2) * k**n / math.factorial(n) * term
        term = A.mul(term, dx)
    return c, s


def base_pinch(A, x0, k, fcoef, cc):
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    ck, sk = trig(A, X, x0[0], k)
    w = A.mul(Y, ck) - A.mul(Z, sk)
    l = A.mul(Y, sk) + A.mul(Z, ck)
    # f(x,w) = sum fcoef[(i,j)] x^i w^j ; f_x (at fixed w), f_w
    def pol(co):
        out = A.const(0.0)
        for (i, j), cij in co.items():
            t = A.const(cij)
            for _ in range(i):
                t = A.mul(t, X)
            for _ in range(j):
                t = A.mul(t, w)
            out = out + t
        return out
    f = pol(fcoef)
    fx = pol({(i - 1, j): i * v for (i, j), v in fcoef.items() if i > 0})
    fw = pol({(i, j - 1): j * v for (i, j), v in fcoef.items() if j > 0})
    c = polyser(A, cc, f)
    dc = polyser(A, dpoly(cc), f)
    cx, cw = A.mul(dc, fx), A.mul(dc, fw)
    e = [A.const(0.0), sk, ck]
    ep = [A.const(0.0), ck, -sk]
    B = [A.mul(f, e[i]) for i in range(3)]
    g = cx / k - A.mul(l, cw)
    u = [-cw / k, A.mul(c, e[1]) + A.mul(g, ep[1]), A.mul(c, e[2]) + A.mul(g, ep[2])]
    return B, u


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    A = PAlg(N, 0.3)
    x0 = (0.31, 0.47, 0.23)
    B, u = base_pinch(A, x0, 0.9, {(0, 0): 1.0, (1, 0): 0.3, (0, 1): 0.5, (2, 0): -0.4, (1, 1): 0.2, (0, 2): 0.6, (2, 1): 0.15, (0, 3): -0.1},
                      [0.3, 0.8, -0.25])
    count(A, B, u, "sheared pinch generic f(x,w), c(f)")
