"""Formal (Taylor-series) solution count for the linearised 'data-preserving deformation' system

        div Y = 0,      (grad Y + grad Y^T) B = 0            (*)

around an axisymmetric field  B = grad(psi) x grad(phi) + F grad(phi),  for Y ~ exp(i k phi).

(*) says: the infinitesimal change of embedding Y keeps the volume form and the 1-form B^flat of the
frozen-in field B (the 'abstract data' of result.md, object O1).  Killing fields always solve (*).
A quasisymmetry field u of B is a solution of (*) that in addition commutes with B.

Method: unknown Taylor coefficients of (Y_R, Y_phi, Y_z) to total degree d at a base point (R0, z0);
impose the four equations (multiplied by R^2) to total degree d-1; exact rational linear algebra (flint).
Reported: complex dimension of the space of m-jets (m = 0..3) of solutions of the truncated system.
For d -> infinity this decreases to the dimension of m-jets of formal power series solutions.

Run:  ../pyenv/bin/python linear_rigidity.py
"""
import sys, itertools
import sympy as sp
from flint import fmpq, fmpq_mat

R, z = sp.symbols('R z')

def taylor_dict(expr, R0, z0, deg):
    """dict {(i,j): Rational} of the Taylor polynomial of expr at (R0,z0) in (R-R0, z-z0), total degree <= deg."""
    xi, eta, t = sp.symbols('xi eta t')
    e = expr.subs({R: R0 + t*xi, z: z0 + t*eta})
    ser = sp.series(e, t, 0, deg + 1).removeO()
    poly = sp.Poly(sp.expand(ser.subs(t, 1)), xi, eta)
    out = {}
    for (i, j), cf in poly.terms():
        if i + j <= deg:
            cf = sp.nsimplify(cf)
            assert cf.is_Rational, cf
            out[(i, j)] = fmpq(int(cf.p), int(cf.q))
    return out

def pmul(p, q, deg):
    out = {}
    for (a, b), c1 in p.items():
        for (c, d_), c2 in q.items():
            if a + b + c + d_ <= deg:
                key = (a + c, b + d_)
                out[key] = out.get(key, fmpq(0)) + c1*c2
    return out

def build(psi, F, k, R0, z0, d):
    """Return real matrix (as list of rows of fmpq) of the complexified system, and index helpers."""
    deg_eq = d - 1
    T = lambda e: taylor_dict(sp.sympify(e), R0, z0, deg_eq)
    psiR, psiz = sp.diff(psi, R), sp.diff(psi, z)
    Rp = T(R); Fp = T(F); pR = T(psiR); pz = T(psiz)
    mpz = {key: -v for key, v in pz.items()}
    one = {(0, 0): fmpq(1)}
    kq = fmpq(k)
    sc = lambda p, c: {key: v*c for key, v in p.items()}
    M = lambda *ps: __import__('functools').reduce(lambda a, b: pmul(a, b, deg_eq), ps)
    # unknowns: 0 -> a (Y_R), 1 -> dt (Y_phi = i*dt), 2 -> c (Y_z); derivative types: 0 none, 1 d_R, 2 d_z
    # each equation: list of (coef_poly, unknown, dtype, phase) with phase 0 -> real factor 1, 1 -> factor i
    eqs = []
    # (1') R[2 a_R (-psi_z) + (c_R + a_z) psi_R] + i F (k a + R dt_R - dt) = 0
    eqs.append([(sc(M(Rp, mpz), fmpq(2)), 0, 1, 0), (M(Rp, pR), 2, 1, 0), (M(Rp, pR), 0, 2, 0),
                (sc(Fp, kq), 0, 0, 1), (M(Fp, Rp), 1, 1, 1), (sc(Fp, fmpq(-1)), 1, 0, 1)])
    # (2') R[(c_R + a_z)(-psi_z) + 2 c_z psi_R] + i F (k c + R dt_z) = 0
    eqs.append([(M(Rp, mpz), 2, 1, 0), (M(Rp, mpz), 0, 2, 0), (sc(M(Rp, pR), fmpq(2)), 2, 2, 0),
                (sc(Fp, kq), 2, 0, 1), (M(Fp, Rp), 1, 2, 1)])
    # (3') i[(k a + R dt_R - dt)(-psi_z) + (k c + R dt_z) psi_R] + 2 (a - k dt) F = 0
    eqs.append([(sc(mpz, kq), 0, 0, 1), (M(Rp, mpz), 1, 1, 1), (sc(mpz, fmpq(-1)), 1, 0, 1),
                (sc(pR, kq), 2, 0, 1), (M(Rp, pR), 1, 2, 1),
                (sc(Fp, fmpq(2)), 0, 0, 0), (sc(Fp, -2*kq), 1, 0, 0)])
    # (4') R (a_R + c_z) + a - k dt = 0
    eqs.append([(Rp, 0, 1, 0), (Rp, 2, 2, 0), (one, 0, 0, 0), (sc(one, -kq), 1, 0, 0)])

    mons = [(i, j) for tot in range(d + 1) for i in range(tot, -1, -1) for j in [tot - i]]
    midx = {m: n for n, m in enumerate(mons)}
    nm = len(mons)
    emons = [(i, j) for tot in range(deg_eq + 1) for i in range(tot, -1, -1) for j in [tot - i]]
    eidx = {m: n for n, m in enumerate(emons)}
    ne = len(emons)
    ncol = 2*3*nm            # real and imaginary parts
    nrow = 2*4*ne
    rows = {}
    def add(r, c, v):
        if v != 0:
            rows[(r, c)] = rows.get((r, c), fmpq(0)) + v
    for e, terms in enumerate(eqs):
        for (cp, unk, dt, ph) in terms:
            for (a, b) in mons:
                # derivative of monomial
                if dt == 0:
                    mono, fac = (a, b), fmpq(1)
                elif dt == 1:
                    if a == 0: continue
                    mono, fac = (a - 1, b), fmpq(a)
                else:
                    if b == 0: continue
                    mono, fac = (a, b - 1), fmpq(b)
                col = unk*nm + midx[(a, b)]
                for (i, j), cv in cp.items():
                    key = (mono[0] + i, mono[1] + j)
                    if key[0] + key[1] > deg_eq: continue
                    row = e*ne + eidx[key]
                    v = cv*fac
                    if ph == 0:      # real coefficient: Re <- Re, Im <- Im
                        add(row, col, v); add(4*ne + row, 3*nm + col, v)
                    else:            # i * v: Re <- -v*Im, Im <- v*Re
                        add(row, 3*nm + col, -v); add(4*ne + row, col, v)
    return rows, nrow, ncol, mons, nm

def jet_dims(psi, F, k, R0, z0, d, mmax=3):
    rows, nrow, ncol, mons, nm = build(psi, F, k, R0, z0, d)
    def nullity(extra_cols):
        nr = nrow + len(extra_cols)
        A = fmpq_mat(nr, ncol)
        for (r, c), v in rows.items():
            A[r, c] = v
        for n, c in enumerate(extra_cols):
            A[nrow + n, c] = fmpq(1)
        return ncol - A.rank()
    n0 = nullity([])
    out = []
    for m in range(mmax + 1):
        cols = [blk*nm + n for blk in range(6) for n, (i, j) in enumerate(mons) if i + j <= m]
        out.append((n0 - nullity(cols))//2)
    return n0//2, out

if __name__ == '__main__':
    R0, z0 = sp.Rational(6, 5), sp.Rational(1, 7)          # generic base point off the axis
    q = R**2
    backgrounds = {
        "toroidal vacuum  psi=0, F=1": (sp.Integer(0)*R, sp.Integer(1) + 0*R),
        "Solov'ev equilibrium  psi=(R^2-1)^2+R^2 z^2, F=3": ((q-1)**2 + q*z**2, sp.Integer(3) + 0*R),
        "Solov'ev equilibrium with F F' != 0": None,   # filled below
        "non-equilibrium axisymmetric  psi=(R^2-1)^2+R^2 z^2+R^3 z, F=2+psi":
            ((q-1)**2 + q*z**2 + R**3*z, 2 + (q-1)**2 + q*z**2 + R**3*z),
    }
    # equilibrium with F^2 = F0^2 - 2 c psi, c = 1, normalised so that F = 2 at the base point
    psi3 = (q-1)**2 + q*z**2 + z**2/2
    psi30 = psi3.subs({R: R0, z: z0})
    backgrounds["Solov'ev equilibrium with F F' != 0"] = (psi3, sp.sqrt(4 + 2*psi30 - 2*psi3))
    dlist = [int(a) for a in sys.argv[1:]] or [6, 9, 12]
    for name, (psi, F) in backgrounds.items():
        print("\nBackground:", name)
        for k in (0, 1, 2, 3):
            for d in dlist:
                n0, jets = jet_dims(psi, F, k, R0, z0, d)
                print(f"  k={k}  d={d:2d}  dim(truncated solutions)={n0:4d}   dim of m-jets, m=0..3: {jets}", flush=True)
