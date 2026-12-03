"""X79 brief writer: t-adic elementary-divisor orders of the FULL cleared stage-9 Jacobian along the vertical ray
(R, z) = (1, t) from the magnetic axis, for Solov'ev psi = (R^2-1)^2 + c R^2 z^2, I = 1 (X25's independent cleared
assembler, entries polynomial in t of degree <= 20, X26 axis_minor.md Sec. 2). c = 4 is on the circular-Hessian
stratum (a = d = 8, b = 0), where the axis rank is 671; c = 2 is a control (axis rank 673).
Prints the rank of the constant term and, for each order k >= 1, the number of new pivots of order k (the
elementary divisors t^k of the matrix over F_p[[t]]), until the rank reaches 673 or the precision runs out.
Usage: python swarm/X79/brief/circular_ray_orders.py [--c 4] [--prime 40009] [--precision 12]
"""
import argparse, json, sys, time
import numpy as np
from flint import nmod_mat
sys.path.insert(0, 'swarm/X25')
from solovev_certificate import seed           # noqa: E402
from independent_assembly import MHS          # noqa: E402


def array(M):
    return np.array([[int(M[i, j]) for j in range(M.ncols())] for i in range(M.nrows())], dtype=np.int64)


def pivots(M):
    A, r = M.rref()
    return [next(j for j in range(A.ncols()) if A[i, j]) for i in range(r)]


def evaluate(t, p, c):
    old, x = seed(9, p, c=c, zc=str(t))
    new = MHS(9, p); xx = new.pack_seed(old, x)
    residual, J = new.evaluate(xx)
    assert not np.any(residual)
    return np.asarray(J, dtype=np.int64) % p


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--c', default='4'); ap.add_argument('--prime', type=int, default=40009)
    ap.add_argument('--degree', type=int, default=20); ap.add_argument('--precision', type=int, default=12)
    a = ap.parse_args(); p = a.prime; deg = a.degree; t0 = time.time()
    vals = [evaluate(t, p, a.c) for t in range(deg + 1)]
    shape = vals[0].shape
    V = nmod_mat([[pow(t, k, p) for k in range(deg + 1)] for t in range(deg + 1)], p)
    coeff = (array(V.inv()) @ np.array([v.reshape(-1) for v in vals])) % p
    for t in (deg + 3, deg + 7):
        pred = (np.array([pow(t, k, p) for k in range(deg + 1)], dtype=np.int64) @ coeff) % p
        assert np.array_equal(pred, evaluate(t, p, a.c).reshape(-1))
    A = [coeff[k].reshape(shape) for k in range(min(deg, a.precision) + 1)]
    A += [np.zeros(shape, dtype=np.int64) for _ in range(a.precision + 1 - len(A))]
    del vals, coeff
    total = 0; orders = {}; order = 0
    while True:
        M0 = nmod_mat(A[0].tolist(), p); cs = pivots(M0); r = len(cs)
        if r:
            orders[order] = r; total += r
        print(json.dumps(dict(order=order, new_pivots=r, total_rank=total, size=list(A[0].shape))), flush=True)
        if total >= 673 or len(A) <= 1 or min(A[0].shape) == r:
            break
        if r:
            rs = pivots(nmod_mat(A[0][:, cs].T.tolist(), p))
            rr = rs + [i for i in range(A[0].shape[0]) if i not in rs]
            cc = cs + [i for i in range(A[0].shape[1]) if i not in cs]
            arr = [M[np.ix_(rr, cc)] for M in A]
            B = [nmod_mat(M[:r, :r].tolist(), p) for M in arr]; E = [nmod_mat(M[:r, r:].tolist(), p) for M in arr]
            C = [nmod_mat(M[r:, :r].tolist(), p) for M in arr]; D = [nmod_mat(M[r:, r:].tolist(), p) for M in arr]
            bi = B[0].inv(); X = []; Y = []
            for k in range(len(A)):
                rhs = E[k]
                for j in range(1, k + 1):
                    rhs = rhs - B[j] * X[k - j]
                X.append(bi * rhs)
                yy = D[k]
                for j in range(k + 1):
                    yy = yy - C[j] * X[k - j]
                Y.append(array(yy))
            assert not np.any(Y[0])
            A = Y
        A = A[1:]; order += 1
    print(json.dumps(dict(DONE=True, c=a.c, prime=p, ray='(1,0,t)', orders=orders, total_rank=total,
                          precision=a.precision, sec=round(time.time() - t0, 1))), flush=True)


if __name__ == '__main__':
    main()
