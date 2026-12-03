"""X79 brief writer: which axis data decide the axis rank? The near-axis grading.

Zoom about the axis point: x = lambda X. B_l(X) = B(lambda X), p_l(X) = p(lambda X), C_l = lambda C, D_l = lambda D
is again an exact solution (curl_X B_l = lambda (curl B)(lambda X)), and its stage-9 Jacobian has the same rank as
the original for lambda != 0. Its Taylor coefficient of degree k is lambda^k times the original one, so the
lambda-adic elementary divisors of J(lambda) (X25's cleared assembler, entries polynomial in lambda) show at which
order of the near-axis expansion the rank is decided: pivots of order k depend only on axis data of degree <= k
(B through degree k, i.e. psi through order k + 1, and the profiles at matching order).
Prints the number of new pivots at each order, for generic and circular members.
Usage: python swarm/X79/brief/axis_lambda_orders.py [--prime 40009] [--degree 40]
"""
import argparse, json, random, sys, time
import numpy as np
from flint import nmod_mat
sys.path.insert(0, 'swarm/X79/brief'); sys.path.insert(0, 'swarm/X25')
from axis_seed import axis_seed                       # noqa: E402
from axis_strata import generic                       # noqa: E402
from independent_assembly import MHS                  # noqa: E402
from circular_ray_orders import array, pivots         # noqa: E402


def scaled_jacobian(S, X, lam, p):
    Y = X.copy()
    for j, (name, lev, comp, idx) in enumerate(S.cols):
        if name in ('p', 'B'):
            Y[j] = Y[j] * pow(lam, int(sum(S.R.mons[idx])), p) % p
        else:
            Y[j] = Y[j] * lam % p
    new = MHS(9, p); xx = new.pack_seed(S, Y); res, J = new.evaluate(xx)
    assert not np.any(np.asarray(res) % p)
    return np.asarray(J, dtype=np.int64) % p


def orders(S, X, p, deg, precision):
    vals = [scaled_jacobian(S, X, t, p) for t in range(deg + 1)]
    shape = vals[0].shape
    V = nmod_mat([[pow(t, k, p) for k in range(deg + 1)] for t in range(deg + 1)], p)
    coeff = (array(V.inv()) @ np.array([v.reshape(-1) for v in vals])) % p
    for t in (deg + 3, deg + 7):
        pred = (np.array([pow(t, k, p) for k in range(deg + 1)], dtype=np.int64) @ coeff) % p
        assert np.array_equal(pred, scaled_jacobian(S, X, t, p).reshape(-1)), 'degree bound too small'
    A = [coeff[k].reshape(shape) for k in range(min(deg, precision) + 1)]
    A += [np.zeros(shape, dtype=np.int64) for _ in range(precision + 1 - len(A))]
    total = 0; out = {}; order = 0
    while True:
        cs = pivots(nmod_mat(A[0].tolist(), p)); r = len(cs)
        if r:
            out[order] = r; total += r
        if total >= 673 or len(A) <= 1 or min(A[0].shape) == r:
            break
        if r:
            rs = pivots(nmod_mat(A[0][:, cs].T.tolist(), p))
            rr = rs + [i for i in range(A[0].shape[0]) if i not in rs]
            cc = cs + [i for i in range(A[0].shape[1]) if i not in cs]
            arr = [M[np.ix_(rr, cc)] for M in A]
            B = [nmod_mat(M[:r, :r].tolist(), p) for M in arr]; E = [nmod_mat(M[:r, r:].tolist(), p) for M in arr]
            C = [nmod_mat(M[r:, :r].tolist(), p) for M in arr]; D = [nmod_mat(M[r:, r:].tolist(), p) for M in arr]
            bi = B[0].inv(); Xs = []; Y = []
            for k in range(len(A)):
                rhs = E[k]
                for j in range(1, k + 1):
                    rhs = rhs - B[j] * Xs[k - j]
                Xs.append(bi * rhs)
                yy = D[k]
                for j in range(k + 1):
                    yy = yy - C[j] * Xs[k - j]
                Y.append(array(yy))
            assert not np.any(Y[0])
            A = Y
        A = A[1:]; order += 1
    return out, total, len(A) - 1


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--prime', type=int, default=40009)
    ap.add_argument('--degree', type=int, default=40); ap.add_argument('--precision', type=int, default=24)
    a = ap.parse_args(); p = a.prime
    rng = random.Random(13)
    cases = [('solovev c=2', dict(R0=1, F=[0, 0, 1], G=[], I=[1], P=[0, -12])),
             ('generic #0', generic(rng)[0]), ('generic #1', generic(rng)[0]),
             ('solovev c=4 (circular)', dict(R0=1, F=[0, 0, 1], G=[], I=[1], P=[0, -16])),
             ('circular #0', generic(rng, circular=True)[0]), ('circular #1', generic(rng, circular=True)[0])]
    for name, data in cases:
        t = time.time(); S, X, _ = axis_seed(9, p, **data)
        o, total, left = orders(S, X, p, a.degree, a.precision)
        print(json.dumps(dict(case=name, prime=p, pivots_by_order=o, total_rank=total, precision_left=left,
                              sec=round(time.time() - t, 1))), flush=True)


if __name__ == '__main__':
    main()
