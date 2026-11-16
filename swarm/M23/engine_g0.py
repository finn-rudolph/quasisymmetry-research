"""M23: the recurrence with pressure/current specialised to the class G = 0 (P = T = 0):

    tau = I2 - nu/kappa^2,   sigma = kappa'/(nu kappa),   kappa'' = -nu^2 kappa + nu^2/kappa^3,
    kappa'^2 = 2 nu^2 A - nu^2 kappa^2 - nu^2/kappa^2      (eta = g = 1; kappa^2 = A + B cos(2 nu s), A^2 - B^2 = 1).

Every function on the axis is a Laurent polynomial in kappa (k0, L = 1/k0), at most linear in k1 = kappa'.
Levels 2, 3, 4 (level 4 needs beta3 and S4).
"""
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from engine import Engine
from engine_p import EngineP


class EngineG0(EngineP):
    def __init__(self):
        names = ['k1', 'L', 'nui', 'u', 'v', 'k0', 'nu', 'A']
        self.cnames = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03',
                       'e40', 'e31', 'e22', 'e13', 'e04', 'j2', 'j4', 'I2', 'pp', 'I4', 'pp2']
        names += self.cnames
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = dict(zip(names, self.ctx.gens()))
        g = self.g
        self.idx = {n: i for i, n in enumerate(names)}
        L, k0, k1, nu, nui = g['L'], g['k0'], g['k1'], g['nu'], g['nui']
        self.relL = L * k0 - 1
        self.relnu = nui * nu - 1
        self.relE = k1 * k1 + nu * nu * k0 * k0 + nu * nu * L * L - 2 * nu * nu * g['A']
        self.one = self.ctx.from_dict({tuple([0] * len(names)): fmpq(1)})
        self.zero = self.one - self.one
        self.eta = fmpq(1)
        self.u, self.v = g['u'], g['v']
        self.q = self.u * self.u + self.v * self.v
        self.dtab = {'k0': k1, 'k1': self.red(-nu * nu * k0 + nu * nu * L ** 3), 'L': self.red(-L * L * k1)}
        self.a = L
        self.d = k0
        self.sig = self.red(L * k1 * nui)
        self.b = self.red(self.d * self.sig)
        self.kap = k0
        self.tau = self.red(g['I2'] - nu * L * L)
        self.nu, self.nui = nu, nui
        self.iota = {0: nu, 2: g['j2'], 4: g['j4']}
        self.V, self.f, self.cond = {}, {}, {}

    def red(self, p):
        while True:
            p0 = p
            p = divmod(p, self.relE)[1]
            p = divmod(p, self.relL)[1]
            p = divmod(p, self.relnu)[1]
            if p == p0:
                return p

    def dphi(self, p):
        out = self.zero
        dg = p.degrees()
        for name, dv in self.dtab.items():
            i = self.idx[name]
            if dg[i] > 0:
                out = out + p.derivative(i) * dv
        return self.red(out)

    def Tinv3(self, t):
        """inverse of T_theta on cubic forms."""
        c = lambda i, j: self.coeff_uv(t, i, j)
        t30, t21, t12, t03 = c(3, 0), c(2, 1), c(1, 2), c(0, 3)
        u, v = self.u, self.v
        x21 = t30; x12 = -t03
        x30 = (2 * x12 - t21) / 3; x03 = (t12 + 2 * x21) / 3
        return x30 * u ** 3 + x21 * u * u * v + x12 * u * v * v + x03 * v ** 3

    def setB(self, B=None):
        EngineP.setB(self, B)
        g = self.g
        S, q = self.S, self.q
        beta1, beta2 = self.beta[1], self.beta[2]
        rhs3 = g['pp'] * S[3] + g['pp2'] * q * S[1] - g['j2'] * q * self.T(beta1)
        beta3 = self.red(self.nui * self.Tinv3(self.red(rhs3)))
        assert self.red(self.nu * self.T(beta3) - rhs3) == 0
        self.beta[3] = beta3
        self.bS[3] = self.red(beta3 + beta2 * S[1] + beta1 * S[2])
        self.IS[5] = self.red(g['I2'] * q * S[3] + g['I4'] * q * q * S[1])

    def level(self, n, verbose=False):
        Vs = self.reconstruct(n)
        self.V[n] = Vs
        self._Dcache.pop(n, None)
        R = self.terminal(n + 1)
        c = [self.coeff_uv(R, n - 1 - k, k) for k in range(n)]
        f = self.red(c[1] * self.nui * self.a) * fmpq(n + 1, n * (n - 1))
        self.f[n] = f
        Vn = list(Vs)
        Vn[1] = Vn[1] + f * self.u ** n
        self.V[n] = Vn
        self._Dcache.pop(n, None)
        # 2(a'/a + nu sigma) = 2(-k1 L + nu sigma) = 0 on this class (P = 0)
        h = self.red(2 * (-self.g['k1'] * self.g['L'] + self.nu * self.sig))
        ode = self.red((n - 1) * self.nu * c[0] + self.dphi(c[1]) + h * c[1])
        self.cond[n] = (c, ode)
        return c, ode

    def collect(self, p):
        """coefficients of kappa^e * k1^j as polynomials in the constants: dict (e, j) -> poly."""
        d = {}
        ik0, iL, ik1 = self.idx['k0'], self.idx['L'], self.idx['k1']
        for m, c in p.to_dict().items():
            key = (int(m[ik0]) - int(m[iL]), int(m[ik1]))
            mm = list(m); mm[ik0] = mm[iL] = mm[ik1] = 0
            d.setdefault(key, {})[tuple(mm)] = c
        return {k: self.ctx.from_dict(v) for k, v in d.items()}


if __name__ == '__main__':
    import time
    t0 = time.time()
    E = EngineG0()
    E.setB(); E.first_order()
    print('R2:', E.terminal(2))
    c2, Q2 = E.level(2)
    c3, Q3 = E.level(3)
    for nm, p in (('Q2', Q2), ('C3', c3[2]), ('Q3', Q3)):
        col = E.collect(p)
        print(nm, 'coefficient keys (kappa power, k1 power):', sorted(col))
    print('time %.1fs' % (time.time() - t0))
    c4, Q4 = E.level(4)
    for nm, p in (('c2', c4[2]), ('c3', c4[3]), ('Q4', Q4)):
        col = E.collect(p)
        print('level 4', nm, 'terms', len(p), 'keys:', sorted(col))
    print('time %.1fs' % (time.time() - t0))
