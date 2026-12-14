"""M233: exact check of the Lean rank-one rows of companion 15 (lean-pressure/QS/Defs/RankOneSources.lean,
RankOneRows.lean), re-implemented from the Lean definitions, independently of X157/disk.py.

Polynomials in the moving disk variables u (= x) and v (= z) are dicts {(i, j): coefficient}; the
coefficients are sympy expressions in jet symbols, and the axial derivative D is a derivation given by
rules on these symbols (as Pressure.D acts coefficientwise on smooth coefficients).

Mode 'free' (control): free jets of k, x = Dk/k, y = tau - I, s and of the free functions; h = 1,
b = 0 and symbols d3, e, j. Checks 12's recentered identity (FreeIdentitiesOn.recentered)
    R21 = 4 DE + K (d3 - 2 s e + s^2 j) + j / K,   E = x^2 + y^2 + K/4,
after imposing R20 = 0 through Df2 = -initial(2,0)/(2K) (HasRows.binormal; X = 0 in L).

Mode 'wave' (the open lemma RankSlice.row_identities): L with e = d3 = j = 0, the tilt law
Dm = 1 + 2y/K (m = -s), constant energy through the substitution of X157/constant
    Dx = (2y - V) y - K/4,   Dy = (V - 2y) x      (free V, V', V'', ... ; valid where r > 0),
and Df2, Df3 from R20 = R30 = 0. Prints R32, R31 against
    Phi = K (p1 + 2 p2 m + p3 (m^2 + K^-2)),  T' target = K (p0 + 2 p1 m + p2 (m^2 + K^-2)) - S'
with (p0,p1,p2,p3) = (3 H31/4, H22/2, 3 H13/4, 3 H04), g = 2E^2 - 2 I^2 E, lam = 2I, C = 2I - P.

Mode 'size' (sizing for a Lean evaluation): as 'free' but with Df2, Df3 left free (jets fa1, fb1, ...).
Prints, for each of R20, R21, R30, R31, R32, the number of monomials of the numerator, the
denominator, the highest jet of each function and the profile constants that occur.

Run from the repository root:  swarm/sw run M233 swarm/M233/rowcheck.py [free|wave|size|both]
"""
import re
import sys
import sympy as sp

NTRUNC = 4      # products are truncated above this total degree in (u, v); rows of degree 3 need <= 3
NJET = 8        # number of free jet symbols per function

I, P, P1, A1, a3, d3s, es, js, E = sp.symbols('I P P1 A1 a3 d3 e j E')
HH = {(i, m - i): sp.Symbol(f'H{i}{m - i}') for m in (4, 5) for i in range(m + 1)}


def jets(name, n=NJET):
    return [sp.Symbol(f'{name}{i}') for i in range(n + 1)]


# ---------------------------------------------------------------- polynomial operations
def clean(a):
    out = {}
    for key, c in a.items():
        c = sp.expand(c)
        if c != 0:
            out[key] = c
    return out


def add(*ps):
    out = {}
    for a in ps:
        for key, c in a.items():
            out[key] = out.get(key, 0) + c
    return clean(out)


def scal(c, a):
    return clean({key: c * x for key, x in a.items()})


def neg(a):
    return scal(-1, a)


def sub(a, b):
    return add(a, neg(b))


def mul(a, b, N=NTRUNC):
    out = {}
    for (i1, j1), c1 in a.items():
        for (i2, j2), c2 in b.items():
            if i1 + j1 + i2 + j2 <= N:
                key = (i1 + i2, j1 + j2)
                out[key] = out.get(key, 0) + c1 * c2
    return clean(out)


def const(c):
    return clean({(0, 0): c})


def dpart(a, m):
    return {key: c for key, c in a.items() if sum(key) == m}


def du(a):
    return clean({(i - 1, j): i * c for (i, j), c in a.items() if i > 0})


def dv(a):
    return clean({(i, j - 1): j * c for (i, j), c in a.items() if j > 0})


def intV(a):
    return clean({(i, j + 1): c / (j + 1) for (i, j), c in a.items()})


def coeff(a, i, j):
    return a.get((i, j), sp.Integer(0))


U1 = {(1, 0): sp.Integer(1)}
V1 = {(0, 1): sp.Integer(1)}


def upow(n):
    return {(n, 0): sp.Integer(1)}


class Model:
    def __init__(self, mode):
        self.free_f = mode == 'size'
        mode = 'free' if mode == 'size' else mode
        self.mode = mode
        self.rules = {}
        k = jets('k')
        self.k = k[0]
        x = jets('x')
        y = jets('y')
        self.x, self.y = x[0], y[0]
        f2, f3 = jets('fa'), jets('fb')
        self.f = {2: f2[0], 3: f3[0]}
        if self.free_f:
            for J in (f2, f3):
                for i in range(NJET):
                    self.rules[J[i]] = J[i + 1]
        # k' = k x: only k0 is used; higher k jets never appear
        self.rules[k[0]] = k[0] * x[0]
        if mode == 'free':
            self.h, self.b, self.d3, self.e, self.j = 1, 0, d3s, es, js
            s = jets('s')
            self.s = s[0]
            for J in (x, y):
                for i in range(NJET):
                    self.rules[J[i]] = J[i + 1]
            # the tilt law of 12 (RiccatiOn) with h = 1, b = 0
            self.rules[s[0]] = -1 - 2 * y[0] / k[0] ** 2
            self.sder = self.rules[s[0]]
        else:
            self.h, self.b, self.d3, self.e, self.j = 1, 0, 0, 0, 0
            V = jets('V')
            self.V = V[0]
            mm = sp.Symbol('m')
            self.m = mm
            self.s = -mm
            K = k[0] ** 2
            self.rules[x[0]] = (2 * y[0] - V[0]) * y[0] - K / 4
            self.rules[y[0]] = (V[0] - 2 * y[0]) * x[0]
            self.rules[mm] = 1 + 2 * y[0] / K
            for i in range(NJET):
                self.rules[V[i]] = V[i + 1]
            self.sder = -self.rules[mm]
        self.K = self.k ** 2
        self.tau = self.y + I
        self.L0 = self.x
        self.f2der = None
        self.f3der = None

    # the axial derivative: a derivation on coefficient expressions
    def Dc(self, c):
        c = sp.sympify(c)
        out = 0
        for sym in c.free_symbols:
            if sym in self.rules:
                out += sp.diff(c, sym) * self.rules[sym]
        return sp.expand(out)

    def D(self, a):
        return clean({key: self.Dc(c) for key, c in a.items()})

    # ------------------------------------------------------------ RankOneSources
    def potential(self):
        ypoly = add(V1, scal(-self.s, U1))
        y2 = mul(ypoly, ypoly, 5)
        y3 = mul(y2, ypoly, 5)
        u2 = mul(U1, U1, 5)
        u3 = mul(u2, U1, 5)
        terms = [scal(sp.Rational(self.h, 2) if isinstance(self.h, int) else self.h / 2, u2),
                 scal(sp.Rational(self.b, 2) if isinstance(self.b, int) else self.b / 2, y2),
                 scal(a3 / 6, u3),
                 scal(sp.sympify(self.d3) / 2, mul(u2, ypoly, 5)),
                 scal(sp.sympify(self.e) / 2, mul(U1, y2, 5)),
                 scal(sp.sympify(self.j) / 6, y3)]
        for m in (4, 5):
            for i in range(m + 1):
                mono = const(1)
                for _ in range(m - i):
                    mono = mul(mono, U1, 5)
                for _ in range(i):
                    mono = mul(mono, ypoly, 5)
                terms.append(scal(HH[(m - i, i)], mono))
        return add(*terms)

    def build(self):
        self.H = self.potential()
        self.invF = clean({(i, 0): (-1) ** i * (i + 1) for i in range(5)})
        H = self.H
        euler = add(mul(U1, du(H)), mul(V1, dv(H)))
        aTail = add(scal(-2 * I - P, H), scal(A1 / 2, mul(H, H)))

        def nextQ(q, Lam, m):
            return add(q, dpart(sub(neg(mul(aTail, q)), mul(Lam, euler)), m))

        src = [(const(1), const(I))]
        for i in range(3):
            q_old, L_old = src[i]
            q = nextQ(q_old, L_old, i + 1)
            pH = add(const(P), scal(P1, H))
            aH = add(const(-2 * I - P), scal(A1, H))
            Lam = add(L_old, scal(sp.Rational(1, i + 3),
                                  dpart(sub(neg(mul(self.invF, pH)), mul(q, aH)), i + 1)))
            src.append((q, Lam))
        self.q = nextQ(src[3][0], src[3][1], 4)
        self.lam = src[3][1]

    # ------------------------------------------------------------ RankOneRows
    def metric(self, a, b):
        return add(scal(1 / self.K, mul(a[0], b[0])), scal(self.K, mul(a[1], b[1])), mul(a[2], b[2]))

    def advect(self, a):
        H, q = self.H, self.q
        return add(mul(q, self.D(a)), neg(mul(dv(H), du(a))),
                   mul(add(du(H), scal(self.sder, mul(q, U1))), dv(a)))

    def velocity(self, U):
        K, q, L, tau = self.K, self.q, self.L0, self.tau
        N = add(self.advect(U[0]),
                mul(q, add(scal(-L, U[0]), scal(-K * tau, U[1]), scal(K, U[2]))))
        Lc = add(self.advect(U[1]), mul(q, add(scal(L, U[1]), scal(tau / K, U[0]))))
        T = add(self.advect(U[2]), mul(q, sub(const(1), U[0])))
        return (N, Lc, T)

    @staticmethod
    def Xu(U):
        return tuple(du(c) for c in U)

    @staticmethod
    def Xv(U):
        return tuple(dv(c) for c in U)

    @staticmethod
    def det(a, b, c):
        return add(mul(sub(mul(a[1], b[2]), mul(a[2], b[1])), c[0]),
                   mul(sub(mul(a[2], b[0]), mul(a[0], b[2])), c[1]),
                   mul(sub(mul(a[0], b[1]), mul(a[1], b[0])), c[2]))

    def E1(self, U, vel):
        return add(self.metric(vel, self.Xu(U)), mul(self.lam, mul(self.invF, V1)))

    def E2(self, U, vel):
        return sub(self.metric(vel, self.Xv(U)), mul(self.lam, mul(self.invF, U1)))

    def residual(self, U, m):
        vel = self.velocity(U)
        return dpart(sub(du(self.E2(U, vel)), dv(self.E1(U, vel))), m - 1)

    def triangular(self, m, U):
        vel = self.velocity(U)
        w = scal(sp.Rational(1, m), dpart(add(mul(U1, self.E1(U, vel)), mul(V1, self.E2(U, vel))), m))
        V = (U[0], U[1], sub(U[2], w))
        velV = self.velocity(V)
        n = scal(sp.Rational(1, 2), dpart(sub(self.metric(velV, velV), self.invF), m))
        Z = (add(V[0], n), V[1], V[2])
        velZ = self.velocity(Z)
        area = sub(self.det(self.Xu(Z), self.Xv(Z), velZ), mul(self.q, self.invF))
        return (Z[0], sub(Z[1], intV(dpart(area, m - 1))), Z[2])

    def run(self):
        self.build()
        shape = {1: (U1, V1, {})}
        self.rows = {}
        for m in (2, 3):
            before = self.triangular(m, shape[m - 1])
            init0 = coeff(self.residual(before, m), m - 1, 0)
            fm = self.f[m]
            # HasRows.binormal / R_m0 = 0 with X = 0: Df_m = -initial m 0 / (m K)
            if not self.free_f:
                self.rules[fm] = sp.expand(-init0 / (m * self.K))
            shape[m] = (before[0], add(before[1], scal(fm, upow(m))), before[2])
            res = self.residual(shape[m], m)
            for i in range(m):
                self.rows[(m, i)] = sp.expand(coeff(res, m - 1 - i, i))
            print(f'degree {m}: rows computed', flush=True)
        return self.rows


def simp(c):
    """Exact zero test for a rational expression: expand the numerator of its normal form."""
    n, d = sp.fraction(sp.together(sp.expand(c)))
    n = sp.expand(n)
    return sp.Integer(0) if n == 0 else n / d


def top_jets_absent(exprs):
    """Truncation guard: the last jet symbols must never be reached."""
    tops = {sp.Symbol(f'{name}{NJET}') for name in ('x', 'y', 'V', 'fa', 'fb', 'k', 's')}
    return all(not (sp.sympify(e).free_symbols & tops) for e in exprs)


def show(label, c):
    s = str(c)
    print(label, s if len(s) < 400 else f'<{len(s)} chars>', flush=True)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'both'
    ok = True
    if mode in ('free', 'both'):
        M = Model('free')
        R = M.run()
        assert top_jets_absent(R.values()), 'truncation of jets reached'
        x, y, K, s = M.x, M.y, M.K, M.s
        Ener = x ** 2 + y ** 2 + K / 4
        r20 = simp(R[(2, 0)])
        show('free: R20 =', r20)
        rec = simp(R[(2, 1)] - (4 * M.Dc(Ener) + K * (d3s - 2 * s * es + s ** 2 * js) + js / K))
        show("free: R21 - (4E' + K(d3 - 2se + s^2 j) + j/K) =", rec)
        show('free: R30 =', simp(R[(3, 0)]))
        ok = ok and rec == 0 and r20 == 0
    if mode in ('wave', 'both'):
        M = Model('wave')
        R = M.run()
        assert top_jets_absent(R.values()), 'truncation of jets reached'
        x, y, K, m = M.x, M.y, M.K, M.m
        Ener = x ** 2 + y ** 2 + K / 4
        dE = simp(M.Dc(Ener))
        r20, r21, r30 = simp(R[(2, 0)]), simp(R[(2, 1)]), simp(R[(3, 0)])
        show('wave: DE =', dE)
        show('wave: R20 =', r20)
        show('wave: R21 =', r21)
        show('wave: R30 =', r30)
        ok = ok and dE == 0 and r20 == 0 and r21 == 0 and r30 == 0
        p0, p1, p2, p3 = 3 * HH[(3, 1)] / 4, HH[(2, 2)] / 2, 3 * HH[(1, 3)] / 4, 3 * HH[(0, 4)]
        Dx, Dy = M.Dc(x), M.Dc(y)
        S = x * Dy - y * Dx + (E + x ** 2 + y ** 2) * y
        M.rules[E] = 0
        S1 = M.Dc(S)
        S2 = M.Dc(S1)
        g, lam, C = 2 * E ** 2 - 2 * I ** 2 * E, 2 * I, 2 * I - P
        G = g + K ** 2 / 16 - (Dx - 2 * y ** 2) ** 2 - (Dy + 2 * x * y) ** 2 - lam * S
        T = G / K - C * y - m * S1
        T1 = M.Dc(T)
        Phi = K * (p1 + 2 * p2 * m + p3 * (m ** 2 + K ** -2))
        rhs2 = K * (p0 + 2 * p1 * m + p2 * (m ** 2 + K ** -2)) - S1
        subE = {E: Ener}
        first = simp((S2 - Phi).subs(subE))
        second = simp((T1 - rhs2).subs(subE))
        R32, R31 = R[(3, 2)], R[(3, 1)]
        assert top_jets_absent([first, second]), 'truncation of jets reached'
        if first != 0:
            show("wave: R32 / (S'' - Phi) =", simp(sp.cancel(R32 / first)))
        if second != 0:
            show("wave: R31 / (T' - rhs) =", simp(sp.cancel(R31 / second)))
        c1 = simp(first + R32 / 4)
        c2 = simp(second + R31 / 8 - m * R32 / 4)
        show("wave: (S'' - Phi) + R32/4 =", c1)
        show("wave: (T' - rhs) + R31/8 - m R32/4 =", c2)
        ok = ok and c1 == 0 and c2 == 0
    if mode == 'size':
        M = Model('size')
        R = M.run()
        assert top_jets_absent(R.values()), 'truncation of jets reached'
        fams = ('k', 'x', 'y', 's', 'fa', 'fb')
        for key in sorted(R):
            n, d = sp.fraction(sp.together(R[key]))
            n = sp.expand(n)
            top = {}
            for sym in n.free_symbols | sp.sympify(d).free_symbols:
                mt = re.fullmatch(r'(k|x|y|s|fa|fb)(\d+)', sym.name)
                if mt:
                    top[mt.group(1)] = max(top.get(mt.group(1), -1), int(mt.group(2)))
            jets_s = ', '.join(f'{f}^({top[f]})' for f in fams if f in top)
            consts = sorted(sym.name for sym in n.free_symbols
                            if sym in {I, P, P1, A1, a3, d3s, es, js} or sym in HH.values())
            print(f'size: R{key[0]}{key[1]}: {len(sp.Add.make_args(n))} monomials over {d}; '
                  f'highest jets {jets_s}; constants {" ".join(consts)}', flush=True)
        return
    print('PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
