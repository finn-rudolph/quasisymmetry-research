"""Recover the pressure obstructions by solving the five Boozer equations degree by degree.

Only the differential algebra, first-order data and monomial extraction are borrowed
from the caller. The reconstruction, beta, sources, free coefficient and residuals
here are read directly from E1-E5. No call is made to the X28 recurrence.
"""

import argparse

import sympy as s
from flint import fmpq

from cc_jets import CCJets


class Direct:
    def __init__(self, ring):
        self.E = ring
        self.red, self.ds = ring.red, ring.dphi
        self.g, self.iu, self.iv = ring.g, ring.idx['u'], ring.idx['v']
        self.u, self.v, self.q = ring.u, ring.v, ring.q
        self.z, self.one = ring.zero, ring.one
        self.zero3 = (self.z, self.z, self.z)
        self.io = {0: ring.nu, 2: self.g['j2']*self.q, 4: self.g['j4']*self.q**2}
        self.V = {1: (ring.a*self.u, ring.b*self.u + ring.d*self.v, self.z)}
        self.Fcache, self.Dcache = {}, {}
        self.sources()

    def ang(self, p):
        return self.u*p.derivative(self.iv) - self.v*p.derivative(self.iu)

    def dot(self, a, b):
        return self.red(sum((x*y for x, y in zip(a, b)), self.z))

    def part(self, a, b, n):
        return self.red(sum((a[i]*b[n-i] for i in a if n-i in b), self.z))

    def antiderivative(self, p, d):
        # Solve d_theta f = p on homogeneous degree d. At even d fix the
        # angle average (only d=2 is used here, with mean (f20+f02)/2).
        mat = s.zeros(d+1)
        for j in range(d+1):
            if j:
                mat[j-1, j] = j
            if j < d:
                mat[j+1, j] = j-d
        rhs = [self.E.coeff_uv(p, d-j, j) for j in range(d+1)]
        if d == 2:
            mat[d, :] = s.Matrix([[1, 0, 1]])
            rhs[d] = self.z
        inv = mat.inv()
        co = [sum((fmpq(int(r.p), int(r.q))*a for r, a in zip(inv.row(j), rhs)), self.z)
              for j in range(d+1)]
        f = self.red(sum((a*self.u**(d-j)*self.v**j for j, a in enumerate(co)), self.z))
        assert self.red(self.ang(f)-p).is_zero()
        return f

    def sources(self):
        u, v, q, g = self.u, self.v, self.q, self.g
        def shape(names, d):
            return sum((g[n]*u**(d-j)*v**j for j, n in enumerate(names.split())), self.z)
        B = {0: self.one, 1: u, 2: shape('b20 b11 b02', 2),
             3: shape('c30 c21 c12 c03', 3), 4: shape('e40 e31 e22 e13 e04', 4)}
        B2 = {n: self.part(B, B, n) for n in range(6)}
        inv = {0: self.one}
        for n in range(1, 6):
            inv[n] = -self.part(B2, inv, n)
        n, I, pp, j2 = self.E.nu, g['I2'], g['pp'], g['j2']
        # The angle means of E5 in degrees zero and two fix G2 and G4.
        G2 = -pp/2-n*I
        meanS2 = fmpq(3, 2)-g['b20']-g['b02']+G2+n*I
        G4 = -n*g['I4']-j2*I/2-(pp*meanS2+g['pp2'])/4
        G = {0: self.one, 2: G2*q, 4: G4*q**2}
        Ip = {2: I*q, 4: g['I4']*q**2}
        h = {a: G.get(a, self.z)+self.part(self.io, Ip, a) for a in range(6)}
        self.S = {a: self.part(h, inv, a) for a in range(6)}
        self.GS = {a: self.part(G, self.S, a) for a in range(6)}
        self.IS = {a: self.part(Ip, self.S, a) for a in range(6)}
        beta = {0: self.z}
        for a in range(4):
            # D beta = G_psi + iota I_psi + p_psi S on the particular branch.
            rhs = self.part({0: 2*I, 2: 4*g['I4']*q}, self.io, a)
            rhs += {0: 2*G2, 2: 4*G4*q}.get(a, self.z)
            rhs += self.part({0: pp, 2: g['pp2']*q}, self.S, a)
            if a >= 2:
                rhs -= self.io[2]*self.ang(beta[a-2])
            if a:
                beta[a] = self.antiderivative(self.red(rhs*self.E.nui), a)
            assert self.red(self.ds(beta[a])+n*self.ang(beta[a])-rhs).is_zero()
        self.bS = {a: self.part(beta, self.S, a) for a in range(4)}

    def put(self, n, value):
        self.V[n] = value
        self.Fcache.clear()
        self.Dcache.clear()

    def Fs(self, n):
        if n == 0:
            return (self.z, self.z, self.one)
        if n not in self.Fcache:
            X, Y, Z = self.V.get(n, self.zero3)
            tau, k = self.E.tau, self.E.kap
            self.Fcache[n] = tuple(map(self.red, (self.ds(X)-tau*Y+k*Z, self.ds(Y)+tau*X, self.ds(Z)-k*X)))
        return self.Fcache[n]

    def D(self, n):
        if n not in self.Dcache:
            out = list(self.Fs(n))
            for j, c in self.io.items():
                if n-j in self.V:
                    for i, v in enumerate(self.V[n-j]):
                        out[i] += c*self.ang(v)
            self.Dcache[n] = tuple(map(self.red, out))
        return self.Dcache[n]

    def E1(self, n):
        return self.red(sum((j*self.dot(self.D(n-j), self.V[j]) for j in self.V if j <= n), self.z)
                        - self.q*self.bS.get(n-2, self.z))

    def E2(self, n):
        return self.red(sum((self.dot(self.D(n-j), map(self.ang, self.V[j])) for j in self.V if j <= n), self.z)
                        - self.IS[n])

    def E3(self, n):
        return self.red(sum((self.dot(self.D(j), self.Fs(n-j)) for j in range(n+1)), self.z) - self.GS[n])

    def E4(self, n):
        det = self.z
        for i, Vi in self.V.items():
            for j, Vj in self.V.items():
                m = n+2-i-j
                if m < 0:
                    continue
                a = [p.derivative(self.iu) for p in Vi]
                b = [p.derivative(self.iv) for p in Vj]
                c = self.Fs(m)
                for l in range(3):
                    h, k = (l+1)%3, (l+2)%3
                    det += self.red(a[h]*b[k]-a[k]*b[h])*c[l]
        return self.red(det-self.S[n])

    def projected(self, n):
        # The unknown tangent component Z_(n+1) occurs as (n+1) Z_(n+1)
        # in E1 and d_theta Z_(n+1) in E2. Eliminate it explicitly.
        p = self.red(self.E2(n+1)-self.ang(self.E1(n+1))/(n+1))
        quo, rem = divmod(p, self.q)
        assert rem.is_zero()
        return quo

    def rows(self, nmax=4):
        assert self.E3(1).is_zero() and self.E4(0).is_zero() and self.projected(1).is_zero()
        for n in range(2, nmax+1):
            Z = -self.E1(n)/n
            self.put(n, (self.z, self.z, Z))
            X = self.red(self.E3(n)*self.E.a)/2
            self.put(n, (X, self.z, Z))
            Y = self.red(-self.E4(n-1).integral(self.iv)*self.E.d)
            self.put(n, (X, Y, Z))
            base = self.projected(n)
            c1 = self.E.coeff_uv(base, n-2, 1)
            self.put(n, (X, Y+self.u**n, Z))
            response = self.E.coeff_uv(self.projected(n)-base, n-2, 1)
            assert self.red(response + self.E.nu*self.E.d*fmpq(n*(n-1), n+1)).is_zero()
            f = self.red(c1*self.E.nui*self.E.a*fmpq(n+1, n*(n-1)))
            self.put(n, (X, Y+f*self.u**n, Z))
            assert self.E1(n).is_zero() and self.E3(n).is_zero() and self.E4(n-1).is_zero()
            r = self.projected(n)
            assert self.E.coeff_uv(r, n-2, 1).is_zero()
            for j in range(2, n):
                yield (f'C{n}' if n == 3 else f'C{n}{j}'), self.E.coeff_uv(r, n-1-j, j)
            yield f'Q{n}', self.red((n-1)*self.E.nu*self.E.coeff_uv(r, n-1, 0))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chart', choices=['bounded', 'iso'], default='bounded')
    parser.add_argument('--nmax', type=int, default=4)
    args = parser.parse_args()
    E = CCJets(args.chart)
    first = dict(E.rows(args.nmax))
    for name, p in Direct(E).rows(args.nmax):
        assert (p-first.pop(name)).is_zero(), name
        print(f'{name}: Boozer residual and recurrence agree, {len(p)} symbolic monomials', flush=True)
    assert not first


if __name__ == '__main__':
    main()
