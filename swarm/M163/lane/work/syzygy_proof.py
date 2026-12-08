"""Exact symbolic proof of the syzygy (all 14 constants symbolic, Laurent polynomial identity over Q):

   Delta * T_j  =  y_j . (R1, R2, D R1, D R2)  -  Delta * tau_j * R0 ,     j = 1..4,
   T_j := R_{3+j} - binom(4,j) t^{-j} R_3 ,

where (R1, R2, DR1, DR2) = A m + r with m = (mFFF, mFFG, mFGG, mGGG), Delta = det A, y_j = (m-part of T_j) adj(A),
tau_j = coefficient of hFFF in T_j.  The script also factors Delta and tests divisibility of y_j by Delta.
Usage: pyenv/bin/python work/syzygy_proof.py"""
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
            assert e[i] == 0, "not affine in " + cname
    return S.norm((ctx.from_dict(d), sh))

def free_part(x, cnames):
    num, sh = x; idx = [names.index(c) for c in cnames]; d = {}
    for e, c in zip(num.monoms(), num.coeffs()):
        if all(e[i] == 0 for i in idx): d[e] = c
    return S.norm((ctx.from_dict(d), sh))

def tinv(j):  # t^{-j}
    return (ctx.from_dict({tuple([0] * len(names)): 1}), (j, 0, 0))

def scal(x, q):
    return (x[0] * q, x[1])

t0 = time.time()
R = {n: S.rows[n] for n in ROWS}
E = [R["R1_W12"], R["R2_W21"], S.D(R["R1_W12"]), S.D(R["R2_W21"])]
A = [[coeff_of(e, m) for m in MS] for e in E]
print("A entries (terms):", [[len(x[0]) for x in row] for row in A])

def det(M):
    n = len(M)
    if n == 1: return M[0][0]
    out = zero
    for j in range(n):
        if M[0][j][0] == 0: continue
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        out = S.add(out, S.mul(M[0][j], det(minor)), 1 if j % 2 == 0 else -1)
    return out

Delta = det(A)
print("Delta: %d terms, shift %s" % (len(Delta[0]), Delta[1]))
fac = Delta[0].factor()
print("Delta factorization: const", fac[0], "factors:", [(str(f), m) for f, m in fac[1]])
print("   D_a =", S.field["a"][0], "/ shift", S.field["a"][1])
Db = S.add(S.field["a"], S.mul(S.var("dl"), S.field["t"]))
print("   D_b = D(a + dl t) =", Db[0], "/ shift", Db[1])

def adj(M):
    n = len(M)
    out = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            minor = [row[:j] + row[j + 1:] for k, row in enumerate(M) if k != i]
            c = det(minor)
            out[j][i] = c if (i + j) % 2 == 0 else scal(c, -1)
    return out

Adj = adj(A)
allok = True
for j in range(1, 5):
    T = S.add(R[ROWS[3 + j]], S.mul(scal(tinv(j), comb(4, j)), R["R3_H04"]), -1)
    assert coeff_of(T, "hFFFF")[0] == 0
    tm = [coeff_of(T, m) for m in MS]
    tau = coeff_of(T, "hFFF")
    y = []
    for k in range(4):
        acc = zero
        for i in range(4):
            acc = S.add(acc, S.mul(tm[i], Adj[i][k]))
        y.append(acc)
    lhs = S.mul(Delta, T)
    rhs = zero
    for k in range(4):
        rhs = S.add(rhs, S.mul(y[k], E[k]))
    rhs = S.add(rhs, S.mul(S.mul(Delta, tau), R["R0_Xi"]), -1)
    diff = S.add(lhs, rhs, -1)
    ok = (diff[0] == 0)
    allok &= ok
    # divisibility of y by Delta (is T_j in the ideal without the factor Delta?)
    divs = []
    for k in range(4):
        q, r = divmod(y[k][0] * S.mono(Delta[1]), Delta[0]) if y[k][0] != 0 else (0, 0)
        divs.append(r == 0)
    print("j=%d: T_j has %d terms; identity Delta*T_j = y.(R1,R2,DR1,DR2) - Delta*tau*R0 : %s ; tau_j terms %d ; y_k divisible by Delta: %s ; time %.0fs"
          % (j, len(T[0]), "VERIFIED" if ok else "FAILED (%d terms left)" % len(diff[0]), len(tau[0]), divs, time.time() - t0))
print("ALL IDENTITIES VERIFIED" if allok else "SOME IDENTITY FAILED")
