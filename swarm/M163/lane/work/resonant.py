"""Symmetric Killing data and the linearized fifth-order system (floating point exploration + helpers).

Symmetric constants: omG = lFG = mFFG = mGGG = 0.  Symmetric stationary point (fixed by the reversing map theta):
    p = (t, c, d=-c, a=-dl*t/2, u=-(dl*t+4c), v=dl*t+4c, e=0).
Given (t, c, dl, omF, lGG, mFGG): hF, hFF, lFF from D(p)=0; hFFF, mFFF, hFFFF from R0=R1=R3=0 (R2=0 follows).
Lam = dD/dP(p) (7x7), C = d(R0,R1,R2,R3)/dP(p) (4x7).  A mode (lam, e): Lam e = lam e; it survives iff C e = 0.

Usage: pyenv/bin/python work/resonant.py [seed]      (prints the spectrum and the residuals at a random point)
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from fl import *

SYMZERO = {"omG": 0, "lFG": 0, "mFFG": 0, "mGGG": 0}
FREE = ("dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "lFF", "lGG", "mFFF", "mFGG")

class Num:
    """numpy evaluators of the field, the rows R0..R3 and their P-gradients; variables = CHART + FREE"""
    def __init__(self, dtype=np.float64):
        self.S = S = Sys(consts=SYMZERO, free=FREE)
        self.names = S.names
        self.dtype = dtype
        self.f = {}
        for x in CHART:
            self.f["D_" + x] = S.field[x]
        self.f["A"] = S.A
        for k, n in (("R0", "R0_Xi"), ("R1", "R1_W12"), ("R2", "R2_W21"), ("R3", "R3_H04")):
            self.f[k] = S.rows[n]
        self.grad = {}
        for k in list(self.f):
            if k == "A":
                continue
            self.grad[k] = [self.dP(self.f[k], i) for i in range(7)]
        self.ev_cache = {}

    def dP(self, x, i):
        """partial derivative of the Laurent element x = num/mono w.r.t. chart variable i"""
        S = self.S
        num, sh = x
        out = (num.derivative(i), sh)
        if i < 3 and sh[i]:
            sh2 = list(sh); sh2[i] += 1
            out = S.add(out, (num * sh[i], tuple(sh2)), -1)
        return S.norm(out)

    def arrays(self, x):
        key = id(x)
        if key not in self.ev_cache:
            num, sh = x
            E = np.array([[int(k) for k in m] for m in num.monoms()], dtype=np.int64).reshape(-1, len(self.names))
            co = np.array([float(int(c.p)) / float(int(c.q)) for c in num.coeffs()], dtype=np.float64)
            self.ev_cache[key] = (E, co, sh, x)
        return self.ev_cache[key][:3]

    def ev(self, x, vals):
        E, co, sh = self.arrays(x)
        v = np.array([vals[n] for n in self.names], dtype=self.dtype)
        if len(co) == 0:
            return self.dtype(0)
        terms = co * np.prod(np.power(v[None, :], E), axis=1)
        return terms.sum() / (vals["t"] ** int(sh[0]) * vals["c"] ** int(sh[1]) * vals["d"] ** int(sh[2]))

    def affine_solve(self, x, name, vals):
        v0 = dict(vals); v0[name] = 0.0
        v1 = dict(vals); v1[name] = 1.0
        f0, f1 = self.ev(x, v0), self.ev(x, v1)
        return -f0 / (f1 - f0)

    def killing(self, t, c, dl, omF, lGG, mFGG):
        """the symmetric Killing datum: returns the dict of all values"""
        v = {"t": t, "c": c, "d": -c, "a": -dl * t / 2, "u": -(dl * t + 4 * c), "v": dl * t + 4 * c, "e": 0.0,
             "dl": dl, "omF": omF, "lGG": lGG, "mFGG": mFGG, "hFFF": 0.0, "hFFFF": 0.0, "mFFF": 0.0, "lFF": 0.0, "hFF": 0.0}
        v["hF"] = v["a"] ** 2 + 2 * dl * t * c
        sig = dl * t + 4 * c
        # A = sigma^2  (affine in hFF)
        v0 = dict(v); v0["hFF"] = 0.0; v1 = dict(v); v1["hFF"] = 1.0
        A0, A1 = self.ev(self.f["A"], v0), self.ev(self.f["A"], v1)
        v["hFF"] = (sig ** 2 - A0) / (A1 - A0)
        v["lFF"] = self.affine_solve(self.f["D_e"], "lFF", v)
        v["hFFF"] = self.affine_solve(self.f["R0"], "hFFF", v)
        v["mFFF"] = self.affine_solve(self.f["R1"], "mFFF", v)
        v["hFFFF"] = self.affine_solve(self.f["R3"], "hFFFF", v)
        return v

    def Lam(self, v):
        return np.array([[self.ev(self.grad["D_" + x][i], v) for i in range(7)] for x in CHART], dtype=self.dtype)

    def C(self, v):
        return np.array([[self.ev(self.grad[k][i], v) for i in range(7)] for k in ("R0", "R1", "R2", "R3")], dtype=self.dtype)

    def check(self, v):
        return [self.ev(self.f["D_" + x], v) for x in CHART], [self.ev(self.f[k], v) for k in ("R0", "R1", "R2", "R3")]

if __name__ == "__main__":
    import random
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    N = Num()
    for trial in range(2):
        par = [rnd.uniform(-2, 2) for _ in range(6)]
        par[0] = -1.0 if trial == 0 else 1.0
        v = N.killing(*par)
        Dv, Rv = N.check(v)
        print("params (t,c,dl,omF,lGG,mFGG) =", ["%.4f" % x for x in par])
        print("  |D(p)| = %.2e   |R0..R3(p)| = %.2e" % (max(abs(x) for x in Dv), max(abs(x) for x in Rv)))
        L = N.Lam(v); C = N.C(v)
        w, V = np.linalg.eig(L)
        print("  eigenvalues of Lam:", ["%.4g%+.4gi" % (z.real, z.imag) for z in w])
        for j in range(7):
            e = V[:, j]
            res = np.abs(C @ e) / (np.linalg.norm(C, axis=1) * np.linalg.norm(e))
            print("    lam = %10.4g%+10.4gi   relative |dR_i e|, i=0..3: %s" % (w[j].real, w[j].imag, ["%.2e" % x for x in res]))
