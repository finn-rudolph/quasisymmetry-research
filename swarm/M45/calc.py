"""M45: operator calculus for the neighbourhoods of an axisymmetric flux torus (second, independent derivation).

A "form" is a dict {(a, b, j): coefficient(R, z, k)} standing for  sum coefficient * T^a G^b v_j,
T = B_pol . grad = (psi_z d_R - psi_R d_z)/R  (derivative along the field line in the poloidal plane),
G = grad psi . grad (normal derivative), v_j the cylindrical components (j = 0, 1, 2 for R, phi, z) of the mode
e^{i k phi} v(R, z).   d_R = aa T + bb G,  d_z = cc T + dd G,  [G, T] = wT T + wG G.

Used for: (1) the structure of the first-order system for a GENERAL axisymmetric background (psi, F = R B_phi);
(2) the second-order neighbourhood test (secondorder.py).  The first-order equations built here are compared with
those of onetorus.py / regular.py (jet form) in `check`.

Usage:  swarm/sw run M45 swarm/M45/calc.py check        # Solov'ev: forms == regular.reduced coefficients
        swarm/sw run M45 swarm/M45/calc.py general      # generic psi(R,z), F(psi): structure of the regular form
"""
import sys
import sympy as sp

R, z, k = sp.symbols('R z k', real=True)


class Calc:
    def __init__(self, psi, Fpol):
        """psi: expression in R, z; Fpol = R B_phi: expression in R, z (a function of psi for an equilibrium)."""
        self.psi = psi
        self.pR, self.pz = sp.diff(psi, R), sp.diff(psi, z)
        n2 = self.pR ** 2 + self.pz ** 2
        self.n2 = n2
        self.aa, self.bb, self.cc, self.dd = R * self.pz / n2, self.pR / n2, -R * self.pR / n2, self.pz / n2
        WR = self.Gs(self.pz / R) - self.Ts(self.pR)
        Wz = self.Gs(-self.pR / R) - self.Ts(self.pz)
        self.wT = sp.together(WR * self.aa + Wz * self.cc)
        self.wG = sp.together(WR * self.bb + Wz * self.dd)
        self.B = (self.pz / R, Fpol / R, -self.pR / R)

    # scalar derivatives
    def Ts(self, e):
        return (self.pz * sp.diff(e, R) - self.pR * sp.diff(e, z)) / R

    def Gs(self, e):
        return self.pR * sp.diff(e, R) + self.pz * sp.diff(e, z)

    # forms
    @staticmethod
    def add(*forms):
        out = {}
        for f in forms:
            for key, cf in f.items():
                out[key] = out.get(key, 0) + cf
        return out

    @staticmethod
    def mul(e, form):
        return {key: e * cf for key, cf in form.items()}

    def Gsym(self, key):
        """G applied to the symbol T^a G^b v_j, as a form."""
        a, b, j = key
        if a == 0:
            return {(0, b + 1, j): sp.Integer(1)}
        inner = self.Gsym((a - 1, b, j))                 # G T^{a-1} G^b v
        # G T X = T G X + wT T X + wG G X,  X = T^{a-1} G^b v
        return self.add(self.T(inner), {(a, b, j): self.wT}, self.mul(self.wG, inner))

    def T(self, form):
        out = {}
        for (a, b, j), cf in form.items():
            out = self.add(out, {(a, b, j): self.Ts(cf), (a + 1, b, j): cf})
        return out

    def G(self, form):
        out = {}
        for key, cf in form.items():
            out = self.add(out, {key: self.Gs(cf)}, self.mul(cf, self.Gsym(key)))
        return out

    def dR(self, form):
        return self.add(self.mul(self.aa, self.T(form)), self.mul(self.bb, self.G(form)))

    def dz(self, form):
        return self.add(self.mul(self.cc, self.T(form)), self.mul(self.dd, self.G(form)))

    def base_equations(self):
        """E1 = Y.B, E2 = Y.K, E3 = Y.grad psi, E4 = div v, with Y = sym(grad v) B, as forms."""
        v = [{(0, 0, j): sp.Integer(1)} for j in range(3)]
        ik = sp.I * k
        add, mul = self.add, self.mul
        SRR = self.dR(v[0])
        SPP = add(mul(ik / R, v[1]), mul(1 / R, v[0]))
        SZZ = self.dz(v[2])
        SRP = mul(sp.Rational(1, 2), add(self.dR(v[1]), mul(ik / R, v[0]), mul(-1 / R, v[1])))
        SRZ = mul(sp.Rational(1, 2), add(self.dz(v[0]), self.dR(v[2])))
        SPZ = mul(sp.Rational(1, 2), add(self.dz(v[1]), mul(ik / R, v[2])))
        BR, BP, BZ = self.B
        YR = add(mul(BR, SRR), mul(BP, SRP), mul(BZ, SRZ))
        YP = add(mul(BR, SRP), mul(BP, SPP), mul(BZ, SPZ))
        YZ = add(mul(BR, SRZ), mul(BP, SPZ), mul(BZ, SZZ))
        div = add(self.dR(v[0]), mul(1 / R, v[0]), mul(ik / R, v[1]), self.dz(v[2]))
        E1 = add(mul(BR, YR), mul(BP, YP), mul(BZ, YZ))
        E2 = mul(R, YP)
        E3 = add(mul(self.pR, YR), mul(self.pz, YZ))
        E4 = div
        return [E1, E2, E3, E4]

    def first_order(self):
        E = self.base_equations()
        return E + [self.G(E[0]), self.G(E[1])]

    def second_order_extra(self):
        """G(E3), G(E4), G^2(E1), G^2(E2)."""
        E = self.base_equations()
        return [self.G(E[2]), self.G(E[3]), self.G(self.G(E[0])), self.G(self.G(E[1]))]


def simp(form, fast=False):
    out = {}
    for key, cf in form.items():
        cf = sp.together(cf) if fast else sp.simplify(cf)
        if cf != 0:
            out[key] = cf
    return out


def check():
    sys.path.insert(0, 'swarm/M45')
    import regular as rg
    from onetorus import solovev_psi
    import onetorus as ot
    psi = solovev_psi(2).subs({ot.R: R, ot.z: z})
    cal = Calc(psi, sp.Integer(1))
    forms = cal.first_order()
    coef, d3, junk, _ = rg.reduced(solovev_psi(2))
    names = {(0, 0): 'f', (1, 0): 'ft', (0, 1): 'g', (1, 1): 'gt'}
    worst = 0
    for i, form in enumerate(forms):
        keys = set(form)
        extra = [key for key in keys if (key[0], key[1]) not in names and sp.simplify(form[key]) != 0]
        for (ab, nm) in names.items():
            for j in range(3):
                c1 = form.get((ab[0], ab[1], j), 0)
                c2 = coef[i, nm][j].subs({ot.R: R, ot.z: z, ot.k: k})
                d = sp.simplify(c1 - c2)
                if d != 0:
                    worst += 1
                    print('MISMATCH', i, nm, j, d)
        print(f'E{i + 1}: operator-calculus form == jet-form coefficients; other symbols with non-zero coefficient: {extra}')
    print('mismatches:', worst)


def general():
    psi = sp.Function('psi')(R, z)
    Fp = sp.Function('F')(psi)
    cal = Calc(psi, Fp)
    forms = cal.first_order()
    pR, pz = cal.pR, cal.pz
    n2 = cal.n2
    names = {(0, 0): 'f', (1, 0): 'ft', (0, 1): 'g', (1, 1): 'gt'}
    for i, form in enumerate(forms):
        bad = {key: sp.simplify(cf) for key, cf in form.items() if (key[0], key[1]) not in names}
        bad = {key: cf for key, cf in bad.items() if cf != 0}
        print(f'E{i + 1}: symbols beyond (f, ft, g, gt) with non-zero coefficient: {bad}')
    get = lambda i, ab: [sp.simplify(forms[i].get((ab[0], ab[1], j), 0)) for j in range(3)]
    print('E1 g, gt:', get(0, (0, 1)), get(0, (1, 1)))
    print('E2 g, gt:', get(1, (0, 1)), get(1, (1, 1)))
    print('E3 gt, E4 gt:', get(2, (1, 1)), get(3, (1, 1)))
    M1 = sp.Matrix([get(0, (1, 0)), get(1, (1, 0)), get(2, (1, 0))])
    print('ft-coefficients of E1, E2, E3:', M1.tolist())
    print('  det =', sp.factor(sp.simplify(M1.det())))
    M2 = sp.Matrix([get(2, (0, 1)), get(3, (0, 1)), [0, 1, 0]])
    print('g-coefficients of E3, E4:', M2.tolist()[:2])
    print('  det with e_phi =', sp.factor(sp.simplify(M2.det())))
    print('E5 gt-coefficients:', get(4, (1, 1)), ' (2 x E3 g-coefficients:', [2 * x for x in get(2, (0, 1))], ')')
    print('E6 gt-coefficients:', get(5, (1, 1)))


def check2(c=2):
    """All ten forms (first order and second-order extra) against direct symbolic differentiation of a test field."""
    psi = (R ** 2 - 1) ** 2 + sp.Integer(c) * R ** 2 * z ** 2
    cal = Calc(psi, sp.Integer(1))
    forms = cal.first_order() + cal.second_order_extra()
    vt = [R * z + sp.Rational(3, 10) * R ** 2 - z ** 2 + 1, sp.Rational(1, 2) * R ** 2 * z - R + sp.I * z + R ** 3 / 7,
          z ** 3 - R ** 2 + sp.Rational(1, 3) * R * z + sp.I * R * z ** 2]
    # direct: cylindrical formulas with explicit derivatives
    ik = sp.I * k
    dR_, dz_ = (lambda e: sp.diff(e, R)), (lambda e: sp.diff(e, z))
    BR, BP, BZ = cal.B
    SRR = dR_(vt[0]); SPP = (ik * vt[1] + vt[0]) / R; SZZ = dz_(vt[2])
    SRP = (dR_(vt[1]) + (ik * vt[0] - vt[1]) / R) / 2
    SRZ = (dz_(vt[0]) + dR_(vt[2])) / 2
    SPZ = (dz_(vt[1]) + ik * vt[2] / R) / 2
    YR = SRR * BR + SRP * BP + SRZ * BZ
    YP = SRP * BR + SPP * BP + SPZ * BZ
    YZ = SRZ * BR + SPZ * BP + SZZ * BZ
    E1 = YR * BR + YP * BP + YZ * BZ
    E2 = R * YP
    E3 = YR * cal.pR + YZ * cal.pz
    E4 = dR_(vt[0]) + vt[0] / R + ik * vt[1] / R + dz_(vt[2])
    Gs = cal.Gs
    direct = [E1, E2, E3, E4, Gs(E1), Gs(E2), Gs(E3), Gs(E4), Gs(Gs(E1)), Gs(Gs(E2))]

    def sym_value(key):
        a, b, j = key
        e = vt[j]
        for _ in range(b):
            e = cal.Gs(e)
        for _ in range(a):
            e = cal.Ts(e)
        return e

    names = ['E1', 'E2', 'E3', 'E4', 'G E1', 'G E2', 'G E3', 'G E4', 'G^2 E1', 'G^2 E2']
    pts = [(sp.Rational(11, 10), sp.Rational(1, 7), 2), (sp.Rational(4, 5), sp.Rational(-1, 3), 3)]
    for nm, form, de in zip(names, forms, direct):
        val = sum(cf * sym_value(key) for key, cf in form.items())
        diffs = [sp.nsimplify(sp.simplify((val - de).subs({R: a, z: b, k: kk}))) for a, b, kk in pts]
        print(f'{nm}: form - direct at two rational points: {diffs}; symbols {sorted(set((a, b) for a, b, j in form))}')


if __name__ == '__main__':
    {'check': check, 'general': general, 'check2': check2}[sys.argv[1]]()
