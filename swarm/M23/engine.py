"""M23: exact jet-variable engine for X28's near-axis recurrence (vacuum and pressure sources optional).

Conventions are X28's (swarm/X28/vacuum_reduction.md, higher_order_reduction.md), with g = 1 (the Boozer angle phi
is arclength along the axis; B0 = 1, psi = r^2/2) and eta = 1 by default (length scaling; eta's sign is a gauge).

Frame order (n, b, t).  V1 = (a u, b u + d v, 0), a = eta/kappa, d = 1/a, b = d sigma.
Riccati: sigma' = -nu (1 + sigma^2 + a^4) - 2 (tau - I2) a^2.

Functions of phi are polynomials in jet variables k0.. (kappa and derivatives), L = 1/kappa, t0.. (tau and
derivatives), s = sigma, with constants nu, nui = 1/nu and the prescribed QS coefficients.  Laurent relations
L*k0 = 1, nu*nui = 1 are imposed by reduction (lex order, L and nui first).

Run: swarm/sw run M23 swarm/M23/engine.py   (self-test against X28's helical control)
"""
from flint import fmpq_mpoly_ctx, Ordering, fmpq

KMAX = 9
TMAX = 8


class Engine:
    def __init__(self, kmax=KMAX, tmax=TMAX, eta=1, extra=(), pressure=False):
        self.kmax, self.tmax = kmax, tmax
        names = ['L', 'nui', 'u', 'v']
        names += ['k%d' % i for i in range(kmax + 1)]
        names += ['t%d' % i for i in range(tmax + 1)]
        names += ['s', 'nu']
        # prescribed QS field-strength forms: b2 = b20 u^2 + b11 u v + b02 v^2, b3 cubic, b4 quartic
        self.cnames = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03',
                       'e40', 'e31', 'e22', 'e13', 'e04', 'j2', 'j4', 'I2'] + list(extra)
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
        self.eta = fmpq(eta)
        self.u, self.v = g['u'], g['v']
        self.q = self.u * self.u + self.v * self.v
        # derivation table
        self.dtab = {}
        for i in range(kmax):
            self.dtab['k%d' % i] = g['k%d' % (i + 1)]
        for i in range(tmax):
            self.dtab['t%d' % i] = g['t%d' % (i + 1)]
        self.dtab['L'] = self.red(-g['L'] * g['L'] * g['k1'])
        a = self.eta * g['L']
        self.a = a
        self.d = g['k0'] / self.eta
        self.b = self.red(self.d * g['s'])
        self.dtab['s'] = self.red(-g['nu'] * (1 + g['s'] ** 2 + a ** 4) - 2 * (g['t0'] - g['I2']) * a * a)
        self.kap, self.tau, self.sig, self.nu, self.nui = g['k0'], g['t0'], g['s'], g['nu'], g['nui']
        self.iota = {0: g['nu'], 2: g['j2'], 4: g['j4']}
        self.V = {}
        self.f = {}
        self.cond = {}

    # ---------------------------------------------------------------- basic algebra
    def red(self, p):
        p = divmod(p, self.relL)[1]
        return divmod(p, self.relnu)[1]

    def mul(self, a, b):
        return self.red(a * b)

    def dphi(self, p):
        """phi-derivative of a scalar polynomial (jets + Riccati)."""
        out = self.zero
        for name, dv in self.dtab.items():
            i = self.idx[name]
            if p.degrees()[i] > 0:
                out = out + p.derivative(i) * dv
        hi_k, hi_t = self.idx['k%d' % self.kmax], self.idx['t%d' % self.tmax]
        dg = p.degrees()
        if dg[hi_k] > 0 or dg[hi_t] > 0:
            raise RuntimeError('jet order exhausted: raise kmax/tmax')
        return self.red(out)

    def T(self, p):
        if isinstance(p, list):
            return [self.T(c) for c in p]
        iu, iv = self.idx['u'], self.idx['v']
        return -self.v * p.derivative(iu) + self.u * p.derivative(iv)

    def dot(self, A, B):
        return self.red(A[0] * B[0] + A[1] * B[1] + A[2] * B[2])

    def Omega(self, W):
        X, Y, Z = W
        return [self.red(-self.tau * Y + self.kap * Z), self.red(self.tau * X), self.red(-self.kap * X)]

    def Fv(self, W):
        O = self.Omega(W)
        return [self.dphi(W[i]) + O[i] for i in range(3)]

    def hom(self, p, n):
        iu, iv = self.idx['u'], self.idx['v']
        d = {m: c for m, c in p.to_dict().items() if m[iu] + m[iv] == n}
        return self.ctx.from_dict(d) if d else self.zero

    def divq(self, p):
        quo, rem = divmod(p, self.q)
        assert rem.is_zero(), 'not divisible by q'
        return quo

    def coeff_uv(self, p, i, j):
        iu, iv = self.idx['u'], self.idx['v']
        d = {}
        for m, c in p.to_dict().items():
            if m[iu] == i and m[iv] == j:
                mm = list(m)
                mm[iu] = 0
                mm[iv] = 0
                d[tuple(mm)] = c
        return self.ctx.from_dict(d) if d else self.zero

    # ---------------------------------------------------------------- field-strength data
    def setB(self, B=None):
        g = self.g
        u, v = self.u, self.v
        if B is None:
            B = {1: self.eta * u,
                 2: g['b20'] * u * u + g['b11'] * u * v + g['b02'] * v * v,
                 3: g['c30'] * u ** 3 + g['c21'] * u * u * v + g['c12'] * u * v * v + g['c03'] * v ** 3,
                 4: g['e40'] * u ** 4 + g['e31'] * u ** 3 * v + g['e22'] * u * u * v * v + g['e13'] * u * v ** 3
                    + g['e04'] * v ** 4}
        B = dict(B)
        B[0] = self.one
        nmax = max(B)
        self.B = B
        Bsq = {n: sum((B[k] * B[n - k] for k in range(n + 1)), self.zero) for n in range(nmax + 1)}
        Q = {0: self.one}
        for n in range(1, nmax + 1):
            Q[n] = -sum((Bsq[k] * Q[n - k] for k in range(1, n + 1)), self.zero)
        self.Q = Q

    # ---------------------------------------------------------------- recurrence
    def D(self, n):
        if n == 0:
            return [self.zero, self.zero, self.one]
        if n not in self._Dcache:
            F = self.Fv(self.V[n])
            out = list(F)
            jj = 0
            qp = self.one
            while 2 * jj < n:
                TV = self.T(self.V[n - 2 * jj])
                for i in range(3):
                    out[i] = out[i] + self.iota[2 * jj] * qp * TV[i]
                jj += 1
                qp = qp * self.q
            self._Dcache[n] = ([self.red(c) for c in out], F)
        return self._Dcache[n][0]

    def F(self, n):
        if n == 0:
            return [self.zero, self.zero, self.one]
        self.D(n)
        return self._Dcache[n][1]

    def first_order(self):
        self._Dcache = {}
        self.V = {1: [self.a * self.u, self.b * self.u + self.d * self.v, self.zero]}

    def reconstruct(self, n):
        """V_n^* = (X_n, Y_n^*, Z_n) with f_n = 0 (vacuum sources)."""
        V = self.V
        Z = self.zero
        for k in range(1, n):
            Z = Z - k * self.dot(self.D(n - k), V[k])
        Z = Z / n
        X = 2 * self.dphi(Z) + self.nu * self.T(Z)
        jj, qp = 1, self.q
        while 2 * jj < n:
            X = X + self.iota[2 * jj] * qp * self.T(V[n - 2 * jj][2])
            jj += 1
            qp = qp * self.q
        for k in range(1, n):
            X = X + self.dot(self.D(k), self.F(n - k))
        X = X - self.Q[n]
        X = self.red(X * self.g['L']) / 2
        # Jlow_(n-1)
        iu, iv = self.idx['u'], self.idx['v']
        W = [sum((V[k][i] for k in range(1, n)), self.zero) for i in range(3)]
        WP = [sum((self.F(k)[i] for k in range(1, n)), self.zero) for i in range(3)]
        WP[2] = WP[2] + 1
        Wu = [c.derivative(iu) for c in W]
        Wv = [c.derivative(iv) for c in W]
        # det of columns (Wu, Wv, WP); only degree n-1 needed: truncate products
        def trunc(p, deg):
            d = {m: c for m, c in p.to_dict().items() if m[iu] + m[iv] <= deg}
            return self.ctx.from_dict(d) if d else self.zero
        det = self.zero
        perms = [((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)]
        for (i, j, k), sgn in perms:
            t1 = trunc(self.red(Wu[i] * Wv[j]), n - 1)
            det = det + sgn * trunc(self.red(t1 * WP[k]), n - 1)
        Jlow = self.hom(det, n - 1)
        H = self.Q[n - 1] - Jlow - self.red(self.d * X.derivative(iu)) + self.red(self.b * X.derivative(iv))
        H = self.red(H)
        Y = self.red(self.d * H.integral(iv))   # 1/a = d
        return [X, Y, Z]

    def terminal(self, N):
        """R_N = K_N/(N q) from V_1..V_(N-1)."""
        V = self.V
        K = self.zero
        for A in range(1, N):
            Bn = N - A
            DA = self.D(A)
            K = K + A * self.dot(DA, self.T(V[Bn])) - Bn * self.dot(self.T(DA), V[Bn])
        return self.divq(self.red(K)) / N

    def level(self, n, verbose=False):
        """Reconstruct V_n^*, compute c_k of R_(n+1)^*, set f_n, return (c list, ODE condition)."""
        Vs = self.reconstruct(n)
        self.V[n] = Vs
        self._Dcache.pop(n, None)
        R = self.terminal(n + 1)
        c = [self.coeff_uv(R, n - 1 - k, k) for k in range(n)]
        # f_n = (n+1) c1 / (n (n-1) nu d),   1/d = a
        f = self.red(c[1] * self.nui * self.a) * fmpq(n + 1, n * (n - 1))
        self.f[n] = f
        Vn = list(Vs)
        Vn[1] = Vn[1] + f * self.u ** n
        self.V[n] = Vn
        self._Dcache.pop(n, None)
        # ODE condition (n-1) nu c0 + c1' + 2 (a'/a + nu sigma) c1,  a'/a = -k1 L
        h = 2 * (-self.g['k1'] * self.g['L'] + self.nu * self.sig)
        ode = self.red((n - 1) * self.nu * c[0] + self.dphi(c[1]) + h * c[1])
        self.cond[n] = (c, ode)
        return c, ode

    # ---------------------------------------------------------------- evaluation helpers
    def subs(self, p, vals):
        """Substitute a dict name->rational; returns polynomial in the remaining generators."""
        return p.subs({k: fmpq(v) if not isinstance(v, fmpq) else v for k, v in vals.items()})


def selftest():
    E = Engine()
    g = E.g
    u, v = E.u, E.v
    # X28's helical control: g = kappa = eta = nu = 1, tau = -1, sigma = 0, b2 = v^2/2
    E.setB()
    E.first_order()
    c2, ode2 = E.level(2)
    ctrl = {'L': 1, 'nui': 1, 'k0': 1, 'nu': 1, 't0': -1, 's': 0, 'b20': 0, 'b11': 0, 'b02': fmpq(1, 2), 'I2': 0}
    for i in range(1, E.kmax + 1):
        ctrl['k%d' % i] = 0
    for i in range(1, E.tmax + 1):
        ctrl['t%d' % i] = 0
    print('helix control: c0,c1 at n=2:', [E.subs(c, ctrl) for c in c2], ' ode2:', E.subs(ode2, ctrl))
    print('V2 at control:', [E.subs(c, ctrl) for c in E.V[2]])
    print('number of terms: c0', len(c2[0]), 'c1', len(c2[1]), 'ode2', len(ode2))
    c3, ode3 = E.level(3)
    print('helix control: R4 baseline [u2,uv,v2]:', [E.subs(c, ctrl) for c in c3])
    print('expected (X28): [-c12/2 - 3*c30/2 + j + 19/4, -3*c03/2, c12/2 + 3*c30/2 + j + 1/4]')
    print('number of terms: c0', len(c3[0]), 'c1', len(c3[1]), 'c2', len(c3[2]), 'ode3', len(ode3))
    return E


if __name__ == '__main__':
    import time
    t0 = time.time()
    selftest()
    print('time %.1fs' % (time.time() - t0))
