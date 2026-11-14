"""The s-gauge chart residual (swarm/L5/chart_jets.Chart.residual, gauge='s', sfix layout of swarm/M2/m2lib) over an
exact field: F_p (numpy int64, p < 2^31) or Q (object arrays of Fraction, for validation).  rho = 1.
Field ops: mul (PAlg index triples), d (integer factors), inv (Newton), all reduced mod p.
Rows: identity-free (closure rows dropped) in the order of Chart.residual; columns: Chart layout (unpack)."""
import sys, os
import numpy as np
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M2'))
sys.path.insert(0, os.path.join(HERE, '..', 'L5'))
from m2lib import sfix_chart, closure_drop, eq_levels  # noqa: E402


class FieldP:
    def __init__(self, p):
        self.p = p

    def arr(self, n):
        return np.zeros(n, dtype=np.int64)

    def c(self, x):
        if isinstance(x, Fraction):
            return (x.numerator % self.p) * pow(x.denominator % self.p, -1, self.p) % self.p
        return int(x) % self.p

    def red(self, a):
        return np.mod(a, self.p)

    def mulv(self, a, b):
        return (a * b) % self.p

    def inv0(self, x):
        return pow(int(x) % self.p, -1, self.p)


class FieldQ:
    def arr(self, n):
        return np.array([Fraction(0)] * n, dtype=object)

    def c(self, x):
        return Fraction(x)

    def red(self, a):
        return a

    def mulv(self, a, b):
        return a * b

    def inv0(self, x):
        return 1 / Fraction(x)


class ChartExact:
    def __init__(self, N, K, C0=Fraction(7, 10), Xe0=1, es=1):
        S = sfix_chart(N, fix_Xe=1.0, fix_C=0.7, fix_es=1.0)    # layout only (fixed slice)
        self.S, self.K, self.N = S, K, N
        A = S.A
        self.A = A
        self.n = A.n
        self.C0, self.Xe0, self.es = K.c(C0), K.c(Xe0), K.c(es)
        keep = np.ones(len(eq_levels(S)), bool)
        keep[closure_drop(S)] = False
        self.keep = keep
        self.lv = eq_levels(S)[keep]
        self.idx = A.index

    # series ops
    def mul(self, a, b):
        K = self.K
        out = K.arr(self.n)
        np.add.at(out, self.A.K, K.mulv(a[self.A.I], b[self.A.J]))
        return K.red(out)

    def d(self, a, ax):
        K = self.K
        out = K.arr(self.n)
        fac = self.A.dfac[ax].astype(np.int64)
        out[self.A.dtgt[ax]] = K.red(a[self.A.dsrc[ax]] * fac)
        return out

    def const(self, c):
        out = self.K.arr(self.n)
        out[0] = self.K.c(c)
        return out

    def inv(self, a):
        K = self.K
        b = self.const(0)
        b[0] = K.inv0(a[0])
        for _ in range(int(np.ceil(np.log2(self.N + 1))) + 1):
            b = self.mul(b, K.red(self.const(2) - self.mul(a, b)))
        return b

    def dot(self, A_, B_):
        return self.K.red(sum(self.mul(A_[i], B_[i]) for i in range(3)))

    def cross(self, A_, B_):
        m, r = self.mul, self.K.red
        return [r(m(A_[1], B_[2]) - m(A_[2], B_[1])), r(m(A_[2], B_[0]) - m(A_[0], B_[2])), r(m(A_[0], B_[1]) - m(A_[1], B_[0]))]

    def unpack(self, y):
        S, K, n = self.S, self.K, self.n
        o = S.off
        X = []
        for k in range(3):
            v = K.arr(n)
            v[S.xfree[k]] = y[o[k]:o[k + 1]]
            X.append(v)
        X[2][S.ie] = self.Xe0
        beta = K.arr(n); beta[S.bfree] = y[o[3]:o[4]]
        C = K.arr(n); C[S.cfree] = y[o[4]:o[5]]; C[0] = self.C0
        D = K.arr(n); D[S.pfree] = y[o[5]:o[6]]
        return X, beta, C, D

    def residual(self, y):
        K, A = self.K, self.A
        r = K.red
        X, beta, C, D = self.unpack(y)
        Xq = [[self.d(X[k], i) for k in range(3)] for i in range(3)]
        Xp, Xb, Xe = Xq
        Delta = self.dot(Xp, self.cross(Xb, Xe))
        Gbe, Gee = self.dot(Xb, Xe), self.dot(Xe, Xe)
        mu = self.inv(self.mul(beta, Delta))
        nu = self.mul(self.mul(beta, r(self.mul(C, Delta) - Gbe)), self.inv(Gee))
        B = [r(self.mul(beta, Xb[k]) + self.mul(nu, Xe[k])) for k in range(3)]
        Ai = [self.dot(B, Xq[i]) for i in range(3)]
        bser = self.const(1); bser[self.idx[(0, 1, 0)]] = K.c(1)
        R1 = r(self.dot(B, B) - bser)
        F = lambda i, j: r(self.d(Ai[j], i) - self.d(Ai[i], j))
        R3pb = r(F(0, 1) + self.inv(beta) + self.mul(self.mul(Delta, D), nu))
        R3pe = r(F(0, 2) - self.mul(self.mul(Delta, D), beta))
        R3be = F(1, 2)
        R2 = r(mu - self.const(1))
        cr = self.cross(Xb, Xe)
        iD = self.inv(Delta)
        e = self.mul(self.dot(cr, cr), self.mul(iD, iD))
        esr = r(self.d(e, 2)[:1] - self.es)
        n1, n2 = self.S.n1, self.S.n2
        full = np.concatenate([R1[:n1], R2[:n1], R3pb[:n2], R3pe[:n2], R3be[:n2], esr])
        return full[self.keep]
