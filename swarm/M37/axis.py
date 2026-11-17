"""M37 axis: invariants of a jet (chi, u) along the field line through the base point (the axis, if the point is of
axis type), as truncated power series; D = (B/|B|).grad is the derivative with respect to arclength along the axis.

Conventions (M32 theorem.md): B = grad chi, F = |B|^2, t = B/|B|, grad F = 2 F kappa n on an axis, b = t x n,
Hess_perp chi = B0 [[-P,-T],[-T,P]] in (n, b), (grad u)_ij = d_j u_i, u11 = n.(grad u) n, u12 = n.(grad u) b,
u21 = b.(grad u) n, s1 = u11 (sym part), s2 = (u12+u21)/2, tau = torsion.
"""
import numpy as np
from tps import Ring, Vec


def series_from_jet(S, X, d, dtype=float):
    """chi and u of a jetsys.JetSys coefficient vector X as series truncated at degree d (chi) -- the caller chooses d"""
    R = Ring(d, dtype)
    chi = R.zero(); u = [R.zero(), R.zero(), R.zero()]
    for i, c in enumerate(S.cols):
        m = c[-1]
        if sum(m) > d:
            continue
        if c[0] == 'chi':
            chi[R.idx[m]] = X[i]
        else:
            u[c[1]][R.idx[m]] = X[i]
    return R, chi, u


class AxisData:
    def __init__(self, R, chi, u):
        self.R = R; V = self.V = Vec(R)
        B = V.grad(chi)
        F = V.dot(B, B)
        B0 = R.sqrt(F)
        iB0 = R.inv(B0)
        t = V.scal(iB0, B)
        h = [[R.diff(B[i], j) for j in range(3)] for i in range(3)]
        N = [[R.diff(u[i], j) for j in range(3)] for i in range(3)]          # N_ij = d_j u_i
        gF = V.grad(F)
        gFt = V.dot(gF, t)
        gFp = [gF[i] - R.mul(gFt, t[i]) for i in range(3)]
        ngFp = R.sqrt(V.dot(gFp, gFp))
        n = V.scal(R.inv(ngFp), gFp)
        b = V.cross(t, n)
        self.B, self.F, self.B0, self.t, self.n, self.b, self.h, self.N = B, F, B0, t, n, b, h, N
        self.kappa = R.mul(ngFp, R.inv(F)) * 0.5
        hn = V.matvec(h, n); hb = V.matvec(h, b)
        self.P = -R.mul(V.dot(n, hn), iB0)
        self.T = -R.mul(V.dot(n, hb), iB0)
        Nn = V.matvec(N, n); Nb = V.matvec(N, b)
        self.u11 = V.dot(n, Nn); self.u12 = V.dot(n, Nb); self.u21 = V.dot(b, Nn); self.u22 = V.dot(b, Nb)
        self.s1 = (self.u11 - self.u22) * 0.5
        self.s2 = (self.u12 + self.u21) * 0.5
        Db = [self.D(b[i]) for i in range(3)]
        self.tau = -V.dot(n, Db)
        G = V.dot(B, gF)
        self.G = G
        self.W = V.det(gF, V.grad(G), B)
        self.Hf = V.dot(B, V.grad(G))                     # H = B.grad G
        # transverse Hessian of psi on the axis (M32 Lemma 2 (d)), B0 = 1 form generalised: use the definition
        # grad psi = B x u, Q_ij = d_j (B x u)_i restricted to (n, b)
        gpsi = V.cross(B, u)
        Hp = [[R.diff(gpsi[i], j) for j in range(3)] for i in range(3)]
        Hpn = V.matvec(Hp, n); Hpb = V.matvec(Hp, b)
        self.Qnn = V.dot(n, Hpn); self.Qnb = V.dot(n, Hpb); self.Qbn = V.dot(b, Hpn); self.Qbb = V.dot(b, Hpb)
        self.detQ = R.mul(self.Qnn, self.Qbb) - R.mul(self.Qnb, self.Qbn)
        self.gpsi = gpsi

    def D(self, f):
        """arclength derivative along the field lines: (t . grad) f"""
        return self.V.dirder(self.t, f)

    def Dk(self, f, k):
        for _ in range(k):
            f = self.D(f)
        return f
