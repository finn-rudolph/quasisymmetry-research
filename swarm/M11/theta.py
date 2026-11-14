"""Closed-form accident scalar (M11).  For a vector field B with B(0) != 0, at the point 0:
   V = (B.grad)B, s = B.V, beta = |B|^2, D1 = grad B (D1[i,j] = d_j B_i), D2[i] = Hessian of B_i, all at 0,
   Theta~ = beta <grad_B V, B x V> + <beta V - s B, D1 (B x V)>,   grad_B V = D1 V + D2(B, B)
   = beta^4 * kappa * mu  with mu = kappa (tau + <N, grad_b n>) (pwave.py).  Accident (top block, sigma != 0) <=> Theta~ = 0.
   sigma = traceless symmetric part of Pi D1 Pi on B(0)^perp (transverse shear).  Pure integer arithmetic mod p.
"""
import numpy as np


def jets_from_arrays(Barr, p):
    """B as 3 coefficient arrays a[i,j,k] (coefficient of x^i y^j z^k): returns B0, D1, D2 mod p."""
    B0 = np.array([int(b[0, 0, 0]) % p for b in Barr], dtype=object)
    e = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    D1 = np.array([[int(b[e[j]]) % p for j in range(3)] for b in Barr], dtype=object)
    D2 = np.zeros((3, 3, 3), dtype=object)
    for i, b in enumerate(Barr):
        for j in range(3):
            for k in range(3):
                m = [0, 0, 0]
                m[j] += 1
                m[k] += 1
                c = int(b[tuple(m)]) % p
                D2[i, j, k] = (2 * c if j == k else c) % p
    return B0, D1, D2


def cross(a, b):
    return np.array([a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], dtype=object)


def theta(B0, D1, D2, p):
    beta = int(B0.dot(B0)) % p
    V = D1.dot(B0) % p
    s = int(B0.dot(V)) % p
    gV = (D1.dot(V) + np.array([B0.dot(D2[i]).dot(B0) for i in range(3)], dtype=object)) % p
    W = cross(B0, V) % p
    t1 = beta * int(gV.dot(W)) % p
    t2 = int(((beta * V - s * B0) % p).dot(D1.dot(W) % p)) % p
    return (t1 + t2) % p


def shear(B0, D1, p, inv):
    """2x2 transverse shear in a basis (e1, e2) of B0^perp (not orthonormal: only its vanishing is used):
    returns the traceless symmetric part of G_ab = <e_a, D1 e_b> w.r.t. the induced metric h_ab = <e_a, e_b>."""
    # basis of B0^perp: e1 = B0 x c1, e2 = B0 x e1 for a coordinate vector c1 not parallel to B0
    for c in ([1, 0, 0], [0, 1, 0], [0, 0, 1]):
        e1 = cross(B0, np.array(c, dtype=object)) % p
        if any(int(v) % p for v in e1):
            break
    e2 = cross(B0, e1) % p
    E = [e1, e2]
    G = np.array([[int(E[a].dot(D1.dot(E[b]))) % p for b in range(2)] for a in range(2)], dtype=object)
    h = np.array([[int(E[a].dot(E[b])) % p for b in range(2)] for a in range(2)], dtype=object)
    Gs = (G + G.T) * inv(2) % p
    # traceless part w.r.t. h: Gs - (tr(h^-1 Gs)/2) h
    dh = (h[0, 0] * h[1, 1] - h[0, 1] * h[1, 0]) % p
    hinv = np.array([[h[1, 1], -h[0, 1]], [-h[1, 0], h[0, 0]]], dtype=object) * inv(dh) % p
    tr = int((hinv.dot(Gs)).trace()) % p
    return (Gs - tr * inv(2) * h) % p
