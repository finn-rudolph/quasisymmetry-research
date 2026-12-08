"""Explicit form of the syzygy, with Laurent-polynomial coefficients (no denominator Delta):

   R_{3+j} = binom(4,j) t^{-j} R_3 + x_{j1} R1 + x_{j2} R2 + x_{j3} D R1 + x_{j4} D R2 - tau_j R0 ,  j = 1..4.

The script computes x_j = (m-part of T_j) A^{-1} (exact division by Delta), prints x_j and tau_j, and verifies the
identity as an identity of Laurent polynomials over Q in the 7 chart variables and all 14 constants.
Usage: pyenv/bin/python work/syzygy_explicit.py   (writes work/syzygy_coeffs.txt)"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fl import *
from math import comb

S = Sys(consts=None, free=CONST)
names = S.names; ctx = S.ctx
MS = ("mFFF", "mFFG", "mFGG", "mGGG")
zero = (ctx.from_dict({}), (0, 0, 0))

def coeff_of(x, cname):
    num, sh = x; i = names.index(cname); d = {}
    for e, c in zip(num.monoms(), num.coeffs()):
        if e[i] == 1:
            e = list(e); e[i] = 0; d[tuple(e)] = c
        else:
            assert e[i] == 0
    return S.norm((ctx.from_dict(d), sh))
def tinv(j): return (ctx.from_dict({tuple([0] * len(names)): 1}), (j, 0, 0))
def scal(x, q): return (x[0] * q, x[1])
def det(M):
    n = len(M)
    if n == 1: return M[0][0]
    out = zero
    for j in range(n):
        if M[0][j][0] == 0: continue
        out = S.add(out, S.mul(M[0][j], det([row[:j] + row[j + 1:] for row in M[1:]])), 1 if j % 2 == 0 else -1)
    return out
def adj(M):
    n = len(M); out = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            c = det([row[:j] + row[j + 1:] for k, row in enumerate(M) if k != i])
            out[j][i] = c if (i + j) % 2 == 0 else scal(c, -1)
    return out
def divide(x, y):
    """exact division of Laurent elements x / y (y's numerator must divide)"""
    # x = xn / m(xs), y = yn / m(ys):  x / y = xn * m(ys) / (yn * m(xs))
    num = x[0] * S.mono(y[1])
    q, r = divmod(num, y[0])
    assert r == 0, "not divisible"
    return S.norm((q, x[1]))
def show(x):
    num, sh = x
    den = "*".join("%s^%d" % (v, k) for v, k in zip("tcd", sh) if k)
    return "(%s)%s" % (str(num).replace("dl", "delta"), "/(" + den + ")" if den else "")

R = {n: S.rows[n] for n in ROWS}
E = [R["R1_W12"], R["R2_W21"], S.D(R["R1_W12"]), S.D(R["R2_W21"])]
A = [[coeff_of(e, m) for m in MS] for e in E]
Delta = det(A); Adj = adj(A)
out = []
allok = True
for j in range(1, 5):
    T = S.add(R[ROWS[3 + j]], S.mul(scal(tinv(j), comb(4, j)), R["R3_H04"]), -1)
    tm = [coeff_of(T, m) for m in MS]
    tau = coeff_of(T, "hFFF")
    x = []
    for k in range(4):
        acc = zero
        for i in range(4):
            acc = S.add(acc, S.mul(tm[i], Adj[i][k]))
        x.append(divide(acc, Delta))
    rhs = scal(S.mul(tau, R["R0_Xi"]), -1)
    for k in range(4):
        rhs = S.add(rhs, S.mul(x[k], E[k]))
    ok = S.add(T, rhs, -1)[0] == 0
    allok &= ok
    line = "j=%d (%s): identity %s\n   tau_j = %s\n" % (j, ROWS[3 + j], "VERIFIED" if ok else "FAILED", show(tau))
    for k, nm in enumerate(("R1", "R2", "D R1", "D R2")):
        line += "   x_j[%s] = %s\n" % (nm, show(x[k]))
    print(line); out.append(line)
print("ALL FOUR IDENTITIES VERIFIED" if allok else "FAILURE")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "syzygy_coeffs.txt"), "w").write("\n".join(out))
