"""M141: p-adic Newton lift of census survivors on the conditions N_0, N_2, ..., N_K (Hurwitz series mod p^(k+1)).
A point on a smooth component of the characteristic-0 variety lifts at every step (the residual lies in the row space
of the Jacobian mod p); a point that exists only mod p (an artefact of characteristic p) fails at some step.
Usage: lift.py p K steps nmax file.json   (lifts the first nmax survivors to precision p^steps)
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import field  # noqa: E402

p, K, steps, nmax = (int(a) for a in sys.argv[1:5])
surv = json.load(open(sys.argv[5]))['survivors'][:nmax]
keys = ['k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4']
FIELDS = {}


def N_at(X, q):
    if q not in FIELDS:
        FIELDS[q] = field.Field(q)
    C = {k: X[:, keys.index(k)] for k in field.CONST}
    xi, _, _, _ = FIELDS[q].run(X[:, 0], X[:, 1], X[:, 2], C, K)
    return xi[0::2].T % q            # (n, K/2 + 1)


def solve_mod_p(Jm, r):
    """find d with d . Jm = r (mod p): Jm (12, m), r (m,). Returns d or None."""
    A = np.concatenate([Jm.T % p, r[:, None] % p], axis=1)     # (m, 13): rows = equations
    rows, cols = A.shape
    piv = []
    rr = 0
    for c in range(cols - 1):
        pr = next((i for i in range(rr, rows) if A[i, c]), None)
        if pr is None:
            continue
        A[[rr, pr]] = A[[pr, rr]]
        A[rr] = A[rr] * pow(int(A[rr, c]), -1, p) % p
        for i in range(rows):
            if i != rr and A[i, c]:
                A[i] = (A[i] - A[i, c] * A[rr]) % p
        piv.append(c)
        rr += 1
    if any(A[i, -1] for i in range(rr, rows)):
        return None, rr
    d = np.zeros(cols - 1, dtype=np.int64)
    for i, c in enumerate(piv):
        d[c] = A[i, -1]
    return d, rr


X0 = np.array([[s[k] for k in keys] for s in surv], dtype=np.int64)
# Jacobian mod p from mod p^2 differences
q2 = p * p
B = np.repeat(X0, 13, axis=0)
for i in range(12):
    B[np.arange(len(X0)) * 13 + 1 + i, i] += p
NB = N_at(B, q2)
for j in range(len(X0)):
    base = NB[j * 13]
    Jm = np.array([((NB[j * 13 + 1 + i] - base) % q2) // p for i in range(12)])
    x = X0[j].copy()
    status = 'lifted to p^%d' % steps
    rank = None
    for k in range(1, steps):
        q = p ** (k + 1)
        n = N_at(x[None, :], q)[0]
        assert (n % p ** k == 0).all(), 'not a solution mod p^%d' % k
        r = (-(n // p ** k)) % p
        d, rank = solve_mod_p(Jm, r)
        if d is None:
            status = 'FAILS at step %d (residual not in the row space mod p; rank %d)' % (k, rank)
            break
        x = (x + p ** k * d) % (p ** (k + 1))
    else:
        n = N_at(x[None, :], p ** steps)[0]
        assert (n == 0).all()
    print('survivor %d %s: %s; final x mod p^%d = %s' % (j, tuple(X0[j]), status, steps, tuple(int(v) for v in x)),
          flush=True)
