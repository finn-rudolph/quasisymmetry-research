"""R5: Fourier modes in the u-time, fixed leading frame (nu0 = x+iy, e3 = z).

Unknowns (Laurent polynomials in w = e^{i theta}, coefficients functions of (psi, t)):
    zeta = x + i y = sum Z[k] w^k,  zetabar = sum Y[k] w^k (Y[k] = conj Z[-k]),  z = sum H[k] w^k (H[-k] = conj H[k]).
Equations (D = w d/dw, theta-derivative = i D), P = p(psi) + b(psi,t)/2:
    N1 : zeta_tt = P_psi (z_t D zeta - zeta_t D z) + P_t (zeta_psi D z - z_psi D zeta)
    N1c: conj of N1
    N2 : z_tt = (1/2) P_psi (zeta_t D zetabar - zetabar_t D zeta) + (1/2) P_t (zetabar_psi D zeta - zeta_psi D zetabar)
    N3 : det d(zeta, zetabar, z)/d(psi, ln w, t) = -2            (unit Jacobian)
    E1 : zeta_t zetabar_t + z_t^2 = b ;  E2: zetabar_t D zeta + zeta_t D zetabar + 2 z_t D z = -2 i c
    E3 : (zetabar_t zeta_psi + zeta_t zetabar_psi)/2 + z_t z_psi = W
Prints the coefficient equations from the top degree downwards.
usage: modes.py K [ntop]
"""
import sys
import sympy as sp

K = int(sys.argv[1]) if len(sys.argv) > 1 else 2
ntop = int(sys.argv[2]) if len(sys.argv) > 2 else 4
w = sp.Symbol('w')
Pp, Pt = sp.symbols('P_psi P_t')

def fam(name):
    d = {}
    for suf in ('', '_t', '_p', '_tt'):
        d[suf] = {k: sp.Symbol(f'{name}{k}{suf}'.replace('-', 'm')) for k in range(-K, K + 1)}
    return d

Z, Y, H = fam('Z'), fam('Y'), fam('H')

def ser(F, suf, kill=()):
    return sum(F[suf][k] * w**k for k in range(-K, K + 1) if k not in kill)

def D(f):
    return sp.expand(w * sp.diff(f, w))

kz, ky = (K,), (-K,)          # Z[K] = 0, Y[-K] = 0 (top mode a has a.nu0 = 0)
z0, zt, zp, ztt = (ser(Z, s, kz) for s in ('', '_t', '_p', '_tt'))
y0, yt, yp, ytt = (ser(Y, s, ky) for s in ('', '_t', '_p', '_tt'))
h0, ht, hp, htt = (ser(H, s) for s in ('', '_t', '_p', '_tt'))

eqs = {
 'N1':  ztt - Pp*(ht*D(z0) - zt*D(h0)) - Pt*(zp*D(h0) - hp*D(z0)),
 'N1c': ytt + Pp*(ht*D(y0) - yt*D(h0)) + Pt*(yp*D(h0) - hp*D(y0)),
 'N2':  htt - Pp*(zt*D(y0) - yt*D(z0))/2 - Pt*(yp*D(z0) - zp*D(y0))/2,
 'N3':  sp.Matrix([[zp, yp, hp], [D(z0), D(y0), D(h0)], [zt, yt, ht]]).det() + 2,
 'E1':  zt*yt + ht**2,
 'E2':  yt*D(z0) + zt*D(y0) + 2*ht*D(h0),
 'E3':  (yt*zp + zt*yp)/2 + ht*hp,
}

def coeffs(expr):
    e = sp.expand(expr * w**(4*K))
    p = sp.Poly(e, w)
    return {m[0] - 4*K: c for m, c in zip(p.monoms(), p.coeffs())}

if __name__ == '__main__':
    for name, e in eqs.items():
        c = coeffs(e)
        top = max(c)
        print(f'== {name}: degrees {min(c)}..{top}')
        for m in range(top, top - ntop, -1):
            if m in c:
                print(f'  [{m}] ', sp.factor(c[m]))
