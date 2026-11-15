"""Exact rational translation-exceptional jets and generalized zero mode.

See translation.md Proposition 4. All series calculations use Fraction;
the output is ordinary Cartesian polynomial coefficients compatible with
gaussian.packq and M16 Stage. This module performs no work on import.

Parameters: A,B,gamma,D,kappa real rational, q0 a pair of rationals.
The default is the inverse-Gaussian background, with its harmonic
coordinate centered to w(0)=0. The mode is normalized by R(0)=C(0)=0;
it differs from gaussian.py's mode by an infinitesimal symmetric change.
"""

import argparse
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from gaussian import Z, O, I, ca, cm, cs, conv, holpoly, polymul, packq
from profile_scan import modq


DEFAULT_PARAMS = dict(A=1, B=1, gamma=0, D=1, kappa=0, q0=(1, 0))


def cinv(a):
    den = a[0] * a[0] + a[1] * a[1]
    if not den:
        raise ValueError("q0 must be nonzero")
    return (a[0] / den, -a[1] / den)


def ccompose(a, w, N):
    """Complex ordinary-power-series composition, requiring w[0]=0."""
    if w[0] != Z:
        raise ValueError("inner series must have zero constant")
    out = [Z] * (N + 1)
    power = [O] + [Z] * N
    for j in range(min(N + 1, len(a))):
        if a[j] != Z:
            out = [ca(out[k], cm(a[j], power[k])) for k in range(N + 1)]
        if j < N:
            power = [conv(power, w, k) for k in range(N + 1)]
    return out


def reciprocal(q, N):
    out = [cinv(q[0])] + [Z] * N
    for k in range(1, N + 1):
        value = Z
        for j in range(1, k + 1):
            value = ca(value, cm(q[j], out[k - j]))
        out[k] = cs(cm(out[0], value), -1)
    return out


def normalized_params(params=None, **kwargs):
    data = dict(DEFAULT_PARAMS)
    if params is not None:
        data.update(params)
    data.update(kwargs)
    out = {k: Q(data[k]) for k in ("A", "B", "gamma", "D", "kappa")}
    out["q0"] = tuple(Q(t) for t in data["q0"])
    if len(out["q0"]) != 2:
        raise ValueError("q0 must have real and imaginary components")
    cinv(out["q0"])
    if not out["A"]:
        raise ValueError("A=0 is outside the stated U family chart")
    return out


def series(N, params=None, **kwargs):
    """Return w,q,1/q,C and real R coefficients through degree N."""
    d = normalized_params(params, **kwargs)
    A, B, gamma, D, kappa = (d[k] for k in ("A", "B", "gamma", "D", "kappa"))

    # a=d_w log q, with a'''=kappa a'.
    a = [Z] * (N + 1)
    a[0] = (A, D)
    if N >= 1:
        a[1] = (B, -A * gamma)
    if N >= 2:
        a[2] = (kappa * A / 2, -B * gamma / 2)
    for n in range(1, N - 1):
        a[n + 2] = cs(a[n], kappa / ((n + 2) * (n + 1)))

    w = [Z] * (N + 1)
    q = [d["q0"]] + [Z] * N
    for k in range(N):
        # q'=a(w)q^2, w'=q; zero constant of w makes this triangular.
        aw = ccompose(a, w, k)
        qq = [conv(q, q, j) for j in range(k + 1)]
        q[k + 1] = cs(conv(aw, qq, k), Q(1, k + 1))
        w[k + 1] = cs(q[k], Q(1, k + 1))
    iq = reciprocal(q, N)

    # P=A C_kappa+B S_kappa; Qreal=C_-kappa+gamma S_-kappa.
    P = [Q(0)] * (N + 1)
    Qreal = [Q(0)] * (N + 1)
    P[0] = A
    Qreal[0] = Q(1)
    if N >= 1:
        P[1] = B
        Qreal[1] = gamma
    for n in range(N - 1):
        den = (n + 2) * (n + 1)
        P[n + 2] = kappa * P[n] / den
        Qreal[n + 2] = -kappa * Qreal[n] / den

    # R'=Qreal^-2, R(0)=0.
    invQ = [Q(1)] + [Q(0)] * N
    for k in range(1, N + 1):
        invQ[k] = -sum(Qreal[j] * invQ[k - j] for j in range(1, k + 1))
    R = [Q(0)] * (N + 1)
    for k in range(N):
        R[k + 1] = sum(invQ[j] * invQ[k - j] for j in range(k + 1)) / (k + 1)

    # Ahol(w)=i integral_0^w P(t)dt has Re Ahol=-R alpha.
    # C_zeta=Ahol(w(zeta)), C(0)=0, hence q C_w=Ahol.
    Ahol = [Z] * (N + 1)
    for k in range(N):
        Ahol[k + 1] = (Q(0), P[k] / (k + 1))
    derivative_C = ccompose(Ahol, w, N)
    C = [Z] * (N + 1)
    for k in range(N):
        C[k + 1] = cs(derivative_C[k], Q(1, k + 1))
    return w, q, iq, C, R


def pcompose_real(coeffs, p, N):
    """Real scalar composition using the complex sparse-poly helpers."""
    out = {}
    power = {(0, 0, 0): O}
    for j, coefficient in enumerate(coeffs[:N + 1]):
        if coefficient:
            for monomial, value in power.items():
                out[monomial] = ca(out.get(monomial, Z), cs(value, coefficient))
        if j < N:
            power = polymul(power, p, N)
    return {m: c for m, c in out.items() if c != Z}


def seed_polys(L, params=None, **kwargs):
    """Return (chi,K,f,v), all exact rational sparse Cartesian polynomials."""
    w, q, iq, C, R = series(L, params, **kwargs)
    wp = holpoly(w)
    psi = {m: (c[1], Q(0)) for m, c in wp.items() if c[1]}
    Rp = pcompose_real(R, psi, L - 1)
    V = polymul(Rp, holpoly(iq), L - 1)
    V = {m: cs(c, -1) for m, c in V.items()}
    for m, c in holpoly(C).items():
        if sum(m) <= L - 1:
            V[m] = ca(V.get(m, Z), c)

    chi = {m: c[0] for m, c in wp.items() if sum(m) and c[0]}
    chi[(0, 0, 1)] = Q(1)
    K = [{}, {}, {(0, 0, 0): Q(1)}]
    v = [{m: c[j] for m, c in V.items() if c[j]} for j in range(2)]
    v.append({m: c[0] for m, c in Rp.items() if c[0]})

    # h=Re(q C), f=-z h. All q,C are holomorphic, so f is harmonic.
    qC = [conv(q, C, k) for k in range(L)]
    hp = holpoly(qC)
    f = {(m[0], m[1], 1): -c[0]
         for m, c in hp.items() if sum(m) + 1 <= L and c[0]}
    return chi, K, f, v


def seed(S, params=None, **kwargs):
    chi, K, f, v = seed_polys(S.L, params, **kwargs)
    X0q, X1q = packq(S, chi, K), packq(S, f, v)
    return (np.array([modq(x, S.p) for x in X0q], dtype=np.int64),
            np.array([modq(x, S.p) for x in X1q], dtype=np.int64))


def base_units(params=None, **kwargs):
    d = normalized_params(params, **kwargs)
    s = d["q0"][0] ** 2 + d["q0"][1] ** 2
    return (2 * s ** 2 * d["A"],
            4 * s ** 4 * (d["A"] ** 2 * d["gamma"] + d["D"] * d["B"]))


def main():
    from vj import Stage
    from flint import nmod_mat
    parser = argparse.ArgumentParser()
    parser.add_argument("--levels", default="9,10")
    parser.add_argument("--prime", type=int, default=32003)
    for name in ("A", "B", "gamma", "D", "kappa"):
        parser.add_argument("--" + name, default=str(DEFAULT_PARAMS[name]))
    parser.add_argument("--q0", default="1,0")
    parser.add_argument("--out", default="exceptional_family")
    args = parser.parse_args()
    params = {k: getattr(args, k) for k in ("A", "B", "gamma", "D", "kappa")}
    params["q0"] = tuple(args.q0.split(","))
    G, W = base_units(params)
    results = []
    for L in map(int, args.levels.split(",")):
        S = Stage(L, args.prime)
        X0, X1 = seed(S, params)
        J = S.jacobian(X0)
        assert not np.any(S.residual(X0))
        assert not np.any((J @ X1) % args.prime)
        rank = nmod_mat(J.tolist(), args.prime).rank()
        record = dict(L=L, prime=args.prime, rank=rank,
                      nullity=len(S.cols) - rank,
                      seed_and_linear_mode_verified=True, G=str(G), W=str(W))
        results.append(record)
        print(json.dumps(record), flush=True)
    Path(f"swarm/X17/runs/{args.out}.json").write_text(
        json.dumps(dict(params=params, results=results), indent=2) + "\n")


if __name__ == "__main__":
    main()
