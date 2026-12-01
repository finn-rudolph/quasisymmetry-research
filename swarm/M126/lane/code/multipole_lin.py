"""
Linearised quasisymmetry at an axisymmetric vacuum field with a degenerate axis circle (result.md, Section 7e, Prop. 7.6).

Background: chi0 = phi + f(R,z), f harmonic and axisymmetric, f = O(dist^3) at the circle R = 1, z = 0; u0 = d_phi.
A first-order deformation in the Fourier mode e^{i n phi}, n != 0, is a vector field Xi = (A, P, Z)(x,z) e^{i n phi}
(components in the basis d_R, d_phi, d_z; x = R - 1) with   div Xi = 0,   [Xi, B0] = grad(Xi . B0):
  (phi)  R^3 (f_x P_x + f_z P_z) + 2 i n R P + 2 A + i n R (A f_x + Z f_z) = 0
  (R)    R^2 (f_x A_x + f_z A_z) + i n A + R^2 P_x + R^2 (A_x f_x + Z_x f_z) = 0
  (z)    R^2 (f_x Z_x + f_z Z_z) + i n Z + R^2 P_z + R^2 (A_z f_x + Z_z f_z) = 0
  (d)    A + R A_x + i n R P + R Z_z = 0                                   (R = 1 + x).
The program solves these equations for formal power series truncated at total degree D (exact linear algebra over Q(i))
and prints the dimension of the space of 1-jets (the 12 coefficients of degree <= 1 of A, P, Z) of solutions.
A formal solution with vanishing 1-jet vanishes (induction on the degree, see result.md).  So "dimension 0" proves
that the mode n has no formal first-order deformation; rigid motions give dimension 2 for n = +-1.

Run: python3 code/multipole_lin.py [degrees]      (default degrees 3 4 5: under a minute; degree 6 takes 2 minutes)
"""
import sys
from fractions import Fraction as Fr
from rigidity_cert import GQ, IM, rank_exact


def polymul(a, b, D):
    out = {}
    for (i, j), u in a.items():
        for (k, l), v in b.items():
            if i + j + k + l <= D:
                key = (i + k, j + l)
                out[key] = out.get(key, GQ(0)) + u * v
    return out


def harmonic_f(alpha, beta, extra, Dmax):
    """f = sum_{d>=3} f_d with (1+x)(f_xx+f_zz) + f_x = 0 exactly up to degree Dmax; cubic part
    alpha(x^3-3xz^2) + beta(3x^2z-z^3); 'extra' = dict degree -> (g, h): free harmonic part g Re(x+iz)^d + h Im(x+iz)^d."""
    def harm(d, g, h):
        out = {}
        # (x + i z)^d = sum_k C(d,k) x^(d-k) (i z)^k
        from math import comb
        for k in range(d + 1):
            c = comb(d, k)
            re, im = [(1, 0), (0, 1), (-1, 0), (0, -1)][k % 4]
            val = Fr(g) * re * c + Fr(h) * im * c
            if val != 0:
                out[(d - k, k)] = val
        return out
    f = {}
    parts = {3: harm(3, alpha, beta)}
    for (k, v) in parts[3].items():
        f[k] = v
    for d in range(4, Dmax + 1):
        prev = parts[d - 1]
        # rhs_{d-2} = -( x * Lap2(prev) + d_x prev ),  solve Lap2(part_d) = rhs
        rhs = {}
        for (i, j), v in prev.items():
            if i >= 2:
                rhs[(i - 1, j)] = rhs.get((i - 1, j), 0) - v * i * (i - 1)
            if j >= 2:
                rhs[(i + 1, j - 2)] = rhs.get((i + 1, j - 2), 0) - v * j * (j - 1)
            if i >= 1:
                rhs[(i - 1, j)] = rhs.get((i - 1, j), 0) - v * i
        # particular solution: choose coefficients of x^a z^b with b >= 2 by descending recursion in a
        part = {}
        # unknown q_{a,b}, a+b=d: (a+2)(a+1) q_{a+2,b-2} + b(b-1) q_{a,b} = rhs_{a,b-2};  set q_{d,0} = q_{d-1,1} = 0
        for b in range(2, d + 1):
            a = d - b
            r = rhs.get((a, b - 2), 0)
            part[(a, b)] = (r - (a + 2) * (a + 1) * part.get((a + 2, b - 2), 0)) / (b * (b - 1))
        g, h = extra.get(d, (0, 0))
        for k, v in harm(d, g, h).items():
            part[k] = part.get(k, 0) + v
        part = {k: v for k, v in part.items() if v != 0}
        parts[d] = part
        for k, v in part.items():
            f[k] = f.get(k, 0) + v
    # check
    lap = {}
    for (i, j), v in f.items():
        for (di, mult) in ((0, 1), (1, 1)):          # (1 + x) * f_xx
            if i >= 2:
                lap[(i - 2 + di, j)] = lap.get((i - 2 + di, j), 0) + v * i * (i - 1)
            if j >= 2:
                lap[(i + di, j - 2)] = lap.get((i + di, j - 2), 0) + v * j * (j - 1)
        if i >= 1:
            lap[(i - 1, j)] = lap.get((i - 1, j), 0) + v * i
    assert all(v == 0 for (i, j), v in lap.items() if i + j <= Dmax - 2), "f is not harmonic"
    return {k: GQ(v) for k, v in f.items()}


def dx(p):
    return {(i - 1, j): v * i for (i, j), v in p.items() if i >= 1}


def dz(p):
    return {(i, j - 1): v * j for (i, j), v in p.items() if j >= 1}


def one_jet_dim(n, f, D):
    """dimension of {1-jets of solutions of the system truncated at degree D}"""
    fx, fz = dx(f), dz(f)
    R = {(0, 0): GQ(1), (1, 0): GQ(1)}
    R2 = polymul(R, R, 2); R3 = polymul(R2, R, 3)
    monos = [(i, d - i) for d in range(D + 1) for i in range(d + 1)]
    idx = {}
    for comp in range(3):
        for mo in monos:
            idx[(comp, mo)] = len(idx)
    nun = len(idx)
    eqs = [(e, mo) for e in range(4) for mo in monos if mo[0] + mo[1] <= D - 1]
    eidx = {k: r for r, k in enumerate(eqs)}
    rows = [[GQ(0)] * nun for _ in eqs]
    inn = GQ(0, n)

    def add(e, poly_coef, comp, deriv):
        """add  poly_coef(x,z) * deriv(unknown comp)  to equation e"""
        for mo in monos:
            i, j = mo
            if deriv == 'x':
                if i < 1: continue
                base = {(i - 1, j): GQ(i)}
            elif deriv == 'z':
                if j < 1: continue
                base = {(i, j - 1): GQ(j)}
            else:
                base = {(i, j): GQ(1)}
            pr = polymul(poly_coef, base, D - 1)
            col = idx[(comp, mo)]
            for mm, v in pr.items():
                r = eidx[(e, mm)]
                rows[r][col] = rows[r][col] + v

    Dm = D - 1
    sc = lambda c, p: {k: c * v for k, v in p.items()}
    A_, P_, Z_ = 0, 1, 2
    # (phi)
    add(0, polymul(R3, fx, Dm), P_, 'x'); add(0, polymul(R3, fz, Dm), P_, 'z'); add(0, sc(2 * inn, R), P_, '')
    add(0, {(0, 0): GQ(2)}, A_, ''); add(0, sc(inn, polymul(R, fx, Dm)), A_, ''); add(0, sc(inn, polymul(R, fz, Dm)), Z_, '')
    # (R)
    add(1, sc(GQ(2), polymul(R2, fx, Dm)), A_, 'x'); add(1, polymul(R2, fz, Dm), A_, 'z'); add(1, {(0, 0): inn}, A_, '')
    add(1, R2, P_, 'x'); add(1, polymul(R2, fz, Dm), Z_, 'x')
    # (z)
    add(2, polymul(R2, fx, Dm), Z_, 'x'); add(2, sc(GQ(2), polymul(R2, fz, Dm)), Z_, 'z'); add(2, {(0, 0): inn}, Z_, '')
    add(2, R2, P_, 'z'); add(2, polymul(R2, fx, Dm), A_, 'z')
    # (d)
    add(3, {(0, 0): GQ(1)}, A_, ''); add(3, R, A_, 'x'); add(3, sc(inn, R), P_, ''); add(3, R, Z_, 'z')
    # dimension of the projection of the kernel to the 1-jet = (#1-jet coordinates) - (rank [M] - rank [M without 1-jet columns])
    jet = [idx[(comp, mo)] for comp in range(3) for mo in monos if mo[0] + mo[1] <= 1]
    rest = [c for c in range(nun) if c not in jet]
    rk_all = rank_exact([r[:] for r in rows])
    rk_rest = rank_exact([[r[c] for c in rest] for r in rows])
    return len(jet) - (rk_all - rk_rest)


if __name__ == '__main__':
    cases = [("toroidal field, f = 0", Fr(0), Fr(0), {}),
             ("cubic f: alpha=1/3, beta=1/5", Fr(1, 3), Fr(1, 5), {}),
             ("cubic f: alpha=0, beta=1/2", Fr(0), Fr(1, 2), {}),
             ("cubic f: alpha=-2/7, beta=0", Fr(-2, 7), Fr(0), {}),
             ("cubic + free higher parts", Fr(1, 4), Fr(-1, 3), {4: (Fr(1, 2), Fr(1, 7)), 5: (Fr(-1, 3), Fr(2, 5))})]
    Ds = [int(a) for a in sys.argv[1:]] or [3, 4, 5]
    for title, al, be, extra in cases:
        f = harmonic_f(al, be, extra, max(Ds) + 2)
        print("==", title)
        for n in (1, 2, 3, 7):
            print("   n = %d: dimension of the 1-jets of solutions, truncation degree D = %s: %s" % (
                n, Ds, [one_jet_dim(n, f, D) for D in Ds]), flush=True)
