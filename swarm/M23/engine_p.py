"""M23: the recurrence with pressure and current (X28's Theorem B, particular phi-independent beta branch),
in quadrupole variables.  g = eta = 1.

  P = kappa'/kappa - nu sigma,   T = tau - I2 + nu/kappa^2    (so tau = T + I2 - nu/kappa^2);
  Riccati sigma' + nu(1 + sigma^2 + a^4) + 2 (tau - I2) a^2 = 0  <=>  the same equation (K) for kappa''.

Profiles: G = 1 + G2 r^2 + G4 r^4, I = I2 r^2 + I4 r^4, iota = nu + j2 r^2, p_psi = pp + pp2 r^2, psi = r^2/2.
E5 on the particular branch (X28 pressure_terminal.md (P2)-(P4)):
  h2 := G2 + nu I2 = -pp/2,
  beta1 = -(2 pp/nu) v,   beta2 = (pp/nu) [ (3/4 - b2c) 2uv + b2s (u^2 - v^2) ],  b2c = (b20 - b02)/2, b2s = b11/2,
  (G + iota I)_4 = G4 + nu I4 + j2 I2 = j2 I2/2 - (pp/4)(3/2 - b20 - b02 - pp/2) - pp2/4.
S = (G + iota I)/B^2:  S1 = Q1, S2 = Q2 + h2 q, S3 = Q3 + h2 q Q1, S4 = Q4 + h2 q Q2 + (G + iota I)_4 q^2.
"""
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from engine import Engine

PMAX = 7


class EngineP(Engine):
    def __init__(self, pmax=PMAX):
        self.kmax = self.tmax = pmax
        names = ['L', 'nui', 'u', 'v', 'k0', 'k1']
        names += ['P%d' % i for i in range(pmax + 1)]
        names += ['T%d' % i for i in range(pmax + 1)]
        names += ['nu']
        self.cnames = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03',
                       'e40', 'e31', 'e22', 'e13', 'e04', 'j2', 'j4', 'I2', 'pp', 'I4', 'pp2']
        names += self.cnames
        self.names = names
        self.ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
        self.g = dict(zip(names, self.ctx.gens()))
        g = self.g
        self.idx = {n: i for i, n in enumerate(names)}
        self.relL = g['L'] * g['k0'] - 1
        self.relnu = g['nui'] * g['nu'] - 1
        self.one = self.ctx.from_dict({tuple([0] * len(names)): fmpq(1)})
        self.zero = self.one - self.one
        self.eta = fmpq(1)
        self.u, self.v = g['u'], g['v']
        self.q = self.u * self.u + self.v * self.v
        L, k0, k1, nu, nui = g['L'], g['k0'], g['k1'], g['nu'], g['nui']
        P0, P1, T0 = g['P0'], g['P1'], g['T0']
        self.dtab = {'k0': k1,
                     'k1': self.red(2 * P0 * k1 - (P0 * P0 - P1 + nu * nu) * k0 + nu * nu * L ** 3 - 2 * nu * T0 * L),
                     'L': self.red(-L * L * k1)}
        for i in range(pmax):
            self.dtab['P%d' % i] = g['P%d' % (i + 1)]
            self.dtab['T%d' % i] = g['T%d' % (i + 1)]
        self.a = L
        self.d = k0
        self.sig = self.red((L * k1 - P0) * nui)
        self.b = self.red(self.d * self.sig)
        self.kap = k0
        self.tau = self.red(T0 + g['I2'] - nu * L * L)
        self.nu, self.nui = nu, nui
        self.iota = {0: nu, 2: g['j2'], 4: g['j4']}
        self.V, self.f, self.cond = {}, {}, {}
        self.hi = [self.idx['P%d' % pmax], self.idx['T%d' % pmax]]

    def dphi(self, p):
        out = self.zero
        dg = p.degrees()
        for name, dv in self.dtab.items():
            i = self.idx[name]
            if dg[i] > 0:
                out = out + p.derivative(i) * dv
        if dg[self.hi[0]] > 0 or dg[self.hi[1]] > 0:
            raise RuntimeError('jet order exhausted')
        return self.red(out)

    def setB(self, B=None):
        Engine.setB(self, B)
        g = self.g
        u, v, q = self.u, self.v, self.q
        nu, nui, pp = g['nu'], g['nui'], g['pp']
        Q = self.Q
        h2 = -pp / 2
        self.G2 = h2 - nu * g['I2']
        GI4 = g['j2'] * g['I2'] / 2 - (pp / 4) * (fmpq(3, 2) - g['b20'] - g['b02'] - pp / 2) - g['pp2'] / 4
        self.G4 = GI4 - nu * g['I4'] - g['j2'] * g['I2']
        self.S = {0: self.one, 1: Q[1], 2: Q[2] + h2 * q, 3: Q[3] + h2 * q * Q[1], 4: Q[4] + h2 * q * Q[2] + GI4 * q * q}
        if 5 in Q:
            self.S[5] = Q[5] + h2 * q * Q[3] + GI4 * q * q * Q[1]
        b2c = (g['b20'] - g['b02']) / 2
        b2s = g['b11'] / 2
        beta1 = self.red(-2 * pp * nui * v)
        beta2 = self.red(pp * nui * ((fmpq(3, 4) - b2c) * 2 * u * v + b2s * (u * u - v * v)))
        self.beta = {0: self.zero, 1: beta1, 2: beta2}
        S = self.S
        self.bS = {-1: self.zero, 0: self.zero, 1: beta1, 2: self.red(beta2 + beta1 * S[1])}
        self.GS = {1: S[1], 2: S[2] + self.G2 * q, 3: S[3] + self.G2 * q * S[1],
                   4: S[4] + self.G2 * q * S[2] + self.G4 * q * q}
        if 5 in S:
            self.GS[5] = S[5] + self.G2 * q * S[3] + self.G4 * q * q * S[1]
        I2, I4 = g['I2'], g['I4']
        self.IS = {2: I2 * q, 3: I2 * q * S[1], 4: I2 * q * S[2] + I4 * q * q}

    def reconstruct(self, n):
        V = self.V
        Z = self.q * self.bS[n - 2]
        for k in range(1, n):
            Z = Z - k * self.dot(self.D(n - k), V[k])
        Z = self.red(Z) / n
        X = 2 * self.dphi(Z) + self.nu * self.T(Z)
        jj, qp = 1, self.q
        while 2 * jj < n:
            X = X + self.iota[2 * jj] * qp * self.T(V[n - 2 * jj][2])
            jj += 1
            qp = qp * self.q
        for k in range(1, n):
            X = X + self.dot(self.D(k), self.F(n - k))
        X = X - self.GS[n]
        X = self.red(X * self.g['L']) / 2
        iu, iv = self.idx['u'], self.idx['v']
        W = [sum((V[k][i] for k in range(1, n)), self.zero) for i in range(3)]
        WP = [sum((self.F(k)[i] for k in range(1, n)), self.zero) for i in range(3)]
        WP[2] = WP[2] + 1
        Wu = [c.derivative(iu) for c in W]
        Wv = [c.derivative(iv) for c in W]
        def trunc(p, deg):
            d = {m: c for m, c in p.to_dict().items() if m[iu] + m[iv] <= deg}
            return self.ctx.from_dict(d) if d else self.zero
        det = self.zero
        perms = [((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)]
        for (i, j, k), sgn in perms:
            t1 = trunc(self.red(Wu[i] * Wv[j]), n - 1)
            det = det + sgn * trunc(self.red(t1 * WP[k]), n - 1)
        Jlow = self.hom(det, n - 1)
        H = self.S[n - 1] - Jlow - self.red(self.d * X.derivative(iu)) + self.red(self.b * X.derivative(iv))
        H = self.red(H)
        Y = self.red(self.d * H.integral(iv))
        return [X, Y, Z]

    def terminal(self, N):
        V = self.V
        K = self.zero
        for A in range(1, N):
            Bn = N - A
            DA = self.D(A)
            K = K + A * self.dot(DA, self.T(V[Bn])) - Bn * self.dot(self.T(DA), V[Bn])
        R = self.divq(self.red(K)) / N
        R = R - self.divq(self.red(self.IS[N])) + self.red(self.T(self.bS[N - 2])) / N
        return self.red(R)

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
        h = -2 * self.g['P0']
        ode = self.red((n - 1) * self.nu * c[0] + self.dphi(c[1]) + h * c[1])
        self.cond[n] = (c, ode)
        return c, ode

    def orders(self, p):
        dg = p.degrees()
        po = max([i for i in range(self.kmax + 1) if dg[self.idx['P%d' % i]] > 0], default=-1)
        to = max([i for i in range(self.kmax + 1) if dg[self.idx['T%d' % i]] > 0], default=-1)
        return po, to


if __name__ == '__main__':
    import time
    t0 = time.time()
    E = EngineP()
    g = E.g
    E.setB(); E.first_order()
    print('R2 (first order terminal, must vanish):', E.terminal(2))
    c2, Q2 = E.level(2)
    c3, Q3 = E.level(3)
    # X28's circular pressure control: kappa = nu = I2 = pp = 1, tau = sigma = I4 = pp2 = 0, B2 = -u^2/2, B3 = u^3/3,
    # j2 = -3/4.  In these variables: P = 0, T = tau - I2 + nu/kappa^2 = 0, all jets zero.
    ctrl = {'L': 1, 'nui': 1, 'k0': 1, 'k1': 0, 'nu': 1, 'I2': 1, 'pp': 1, 'I4': 0, 'pp2': 0,
            'b20': fmpq(-1, 2), 'b11': 0, 'b02': 0, 'c30': fmpq(1, 3), 'c21': 0, 'c12': 0, 'c03': 0, 'j2': fmpq(-3, 4)}
    for i in range(E.kmax + 1):
        ctrl['P%d' % i] = 0; ctrl['T%d' % i] = 0
    sub = lambda p: E.subs(p, ctrl)
    print('circular pressure control: level 2 c0, c1, Q2:', sub(c2[0]), sub(c2[1]), sub(Q2))
    print('circular pressure control: level 3 c0, c1, c2, Q3:', [sub(x) for x in c3], sub(Q3))
    print('V2:', [sub(x) for x in E.V[2]])
    print('V3:', [sub(x) for x in E.V[3]])
    # vacuum limit must reproduce engine2
    from engine2 import Engine2
    E2 = Engine2(); E2.setB(); E2.first_order(); d2, q2 = E2.level(2); d3, q3 = E2.level(3)
    vac = {'I2': 0, 'pp': 0, 'I4': 0, 'pp2': 0}
    same = lambda p, p2: str(E.subs(p, vac)) == str(p2)
    print('vacuum limit equals engine2: Q2', same(Q2, q2), ' C3', same(c3[2], d3[2]), ' Q3', same(Q3, q3))
    print('terms: Q2 %d, C3 %d, Q3 %d; time %.1fs' % (len(Q2), len(c3[2]), len(Q3), time.time() - t0))
