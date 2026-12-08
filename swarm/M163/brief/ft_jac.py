"""M163 brief writer, first test (exact part): the local dimension of Z at a random point of a random fibre.

At a random rational point P of the chart U and random rational delta and lower constants, choose h_FFF = Xi_4(P) and
the five level-5 constants by solving the seven rows R_1..R_7 at P (they are affine in them). Then P lies in Z for
these constants. Report:
- the rank of the 7 x 5 coefficient matrix of the level-5 constants and of the augmented 7 x 6 matrix at P;
- the rank of the Jacobian of (R_0, ..., R_7) with respect to (t, c, d, a, u, v, e) at P: rank 6 means that the
  Zariski tangent space of Z at P is a line, so every component of Z through P has dimension <= 1;
- whether D(P) = 0 and whether D(P) is tangent to Z at P (all D R_j(P) = 0).
Exact over Q (Fractions), lane-facing loader only.
Usage: swarm/sw run M163 swarm/M163/brief/ft_jac.py [trials] [seed]
"""
import random
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/M146/attach/rows"))
import laurent as L  # noqa: E402

L5 = ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")


def rank(M):
    M = [list(r) for r in M]
    r = 0
    for col in range(len(M[0]) if M else 0):
        piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def solve(M, b):
    """least-squares-free exact solve of the consistent system M x = b (full column rank)."""
    n = len(M[0])
    A = [list(r) + [bi] for r, bi in zip(M, b)]
    piv_cols, r = [], 0
    for col in range(n):
        piv = next((i for i in range(r, len(A)) if A[i][col] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        A[r] = [x / A[r][col] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][col] != 0:
                f = A[i][col]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv_cols.append(col)
        r += 1
    assert r == n, "coefficient matrix not of full rank"
    assert all(row[n] == 0 for row in A[r:]), "inconsistent"
    return [A[i][n] for i in range(n)]


def dpart(f, i, pt):
    """value at pt of the partial derivative of f with respect to ALL[i]"""
    vals = [Fraction(pt[n]) for n in L.ALL]
    tot = Fraction(0)
    for ex, co in f.items():
        if not ex[i]:
            continue
        term = co * ex[i]
        for j, (v, e) in enumerate(zip(vals, ex)):
            e = e - 1 if j == i else e
            if e:
                term *= v ** e
        tot += term
    return tot


def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 163
    rnd = random.Random(seed)
    data = L.load(ROOT / "swarm/M146/attach/rows")
    rows = [data.chart[n] for n in L.ROWS]
    q = lambda: Fraction(rnd.choice([-1, 1]) * rnd.randint(1, 19), rnd.randint(1, 7))
    allok = True
    for tr in range(trials):
        pt = {k: q() for k in L.ALL}
        for k in ("hFFF",) + L5:
            pt[k] = Fraction(0)
        # h_FFF: R_0 = Xi_4 - h_FFF
        pt["hFFF"] = L.ev(rows[0], pt)
        # level-5 constants: R_j = b_j + sum_k M_jk m_k
        b = [L.ev(f, pt) for f in rows[1:]]
        M = [[None] * 5 for _ in range(7)]
        for k, name in enumerate(L5):
            p1 = dict(pt)
            p1[name] = Fraction(1)
            for j, f in enumerate(rows[1:]):
                M[j][k] = L.ev(f, p1) - b[j]
        rk, rka = rank(M), rank([M[j] + [b[j]] for j in range(7)])
        m = solve(M, [-x for x in b])
        pt.update(dict(zip(L5, m)))
        vals = [L.ev(f, pt) for f in rows]
        assert all(v == 0 for v in vals), vals
        J = [[dpart(f, L.ALL.index(x), pt) for x in L.CHART] for f in rows]
        rj = rank(J)
        DP = [L.ev(data.field[x], pt) for x in L.CHART]
        DR = [sum(J[j][i] * DP[i] for i in range(7)) for j in range(8)]
        print(f"trial {tr}: level-5 matrix rank {rk}, augmented {rka}; P in Z: yes; "
              f"Jacobian rank of the eight rows at P: {rj} (Zariski tangent dimension {7 - rj}); "
              f"D(P) = 0: {all(x == 0 for x in DP)}; D(P) tangent to Z: {all(x == 0 for x in DR)}")
        allok &= rj == 6
    print("RESULT: at every trial the component of Z through P has dimension <= 1" if allok
          else "RESULT: some trial has Zariski tangent dimension >= 2")


if __name__ == "__main__":
    main()
