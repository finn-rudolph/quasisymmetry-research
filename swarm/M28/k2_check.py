"""R5, K = 2, d = 2, e = 1: machine check of the algebraic reductions used in theorem.md (Theorem K2).

Null coordinates of the fixed leading frame; conjugates are independent functions:
    zeta    = Zm2 w^-2 + Zm1 w^-1 + Z0 + Z1 w            (Z1 static)
    zetabar = Y2 w^2 + Y1 w + Y0 + Ym1 w^-1              (Ym1 static),   Y_k = conj Z_{-k}
    z       = Hm2 w^-2 + Hm1 w^-1 + H0 + H1 w + H2 w^2   (H2, Hm2 static)
E1 = zeta_t zetabar_t + z_t^2 (= b),  E2 = zetabar_t D zeta + zeta_t D zetabar + 2 z_t D z (= -2 i c),  D = w d/dw.
"""
import sympy as sp

w, ps, t = sp.symbols('w psi t')
F2 = lambda n: sp.Function(n)(ps, t)
F1 = lambda n: sp.Function(n)(ps)
ok = True

def chk(name, expr):
    global ok
    r = sp.simplify(sp.expand(expr))
    print(f'  {name}:', 'OK' if r == 0 else f'FAIL {r}')
    ok = ok and (r == 0)

def modes(ze, zb, zz):
    D = lambda f: w*sp.diff(f, w)
    E1 = sp.diff(ze, t)*sp.diff(zb, t) + sp.diff(zz, t)**2
    E2 = sp.diff(zb, t)*D(ze) + sp.diff(ze, t)*D(zb) + 2*sp.diff(zz, t)*D(zz)
    out = []
    for E in (E1, E2):
        p = sp.Poly(sp.expand(E*w**4), w)
        out.append({m[0] - 4: c for m, c in zip(p.monoms(), p.coeffs())})
    return out

dt = lambda f: sp.diff(f, t)

# ---------- general supports -------------------------------------------------------------------------------------
Zm2, Zm1, Z0, Y2, Y1, Y0, H0, H1, Hm1 = map(F2, 'Zm2 Zm1 Z0 Y2 Y1 Y0 H0 H1 Hm1'.split())
Z1, Ym1, H2, Hm2 = map(F1, 'Z1 Ym1 H2 Hm2'.split())
ze = Zm2/w**2 + Zm1/w + Z0 + Z1*w
zb = Y2*w**2 + Y1*w + Y0 + Ym1/w
zz = Hm2/w**2 + Hm1/w + H0 + H1*w + H2*w**2
E1, E2 = modes(ze, zb, zz)
print('general supports (d = 2, e = 1)')
chk('E1[2] = Z0_t Y2_t + H1_t^2', E1[2] - (dt(Z0)*dt(Y2) + dt(H1)**2))
chk('E1[1] = Z0_t Y1_t + Zm1_t Y2_t + 2 H0_t H1_t', E1[1] - (dt(Z0)*dt(Y1) + dt(Zm1)*dt(Y2) + 2*dt(H0)*dt(H1)))
chk('E2[3] = Y2_t Z1 + 4 H1_t H2', E2[3] - (dt(Y2)*Z1 + 4*dt(H1)*H2))
chk('E2[2] = Y1_t Z1 + 2 Z0_t Y2 + 2 H1_t H1 + 4 H0_t H2', E2[2] - (dt(Y1)*Z1 + 2*dt(Z0)*Y2 + 2*dt(H1)*H1 + 4*dt(H0)*H2))

# ---------- case B: Z1, H2 != 0 ----------------------------------------------------------------------------------
print('case B: Y2 = -mu^2 Z0 + s2, H1 = -mu Z0 + s1, mu = -4 H2/Z1')
mu = -4*H2/Z1
s1, s2 = F1('s1'), F1('s2')
sub = {Y2: -mu**2*Z0 + s2, H1: -mu*Z0 + s1}
E1b = {k: v.subs(sub).doit() for k, v in E1.items()}
E2b = {k: v.subs(sub).doit() for k, v in E2.items()}
chk('E2[3] = 0', E2b[3])
chk('E1[2] = 0', E1b[2])
chk('E2[2] = Y1_t Z1 + 2 (s2 - mu s1) Z0_t + 4 H2 H0_t', E2b[2] - (dt(Y1)*Z1 + 2*(s2 - mu*s1)*dt(Z0) + 4*H2*dt(H0)))
chk('E1[1] = Z0_t (Y1_t - mu^2 Zm1_t - 2 mu H0_t)', E1b[1] - dt(Z0)*(dt(Y1) - mu**2*dt(Zm1) - 2*mu*dt(H0)))

# ---------- case A: Z1 = H2 = 0 ----------------------------------------------------------------------------------
print('case A: Z1 = Ym1 = H2 = Hm2 = 0, H1 = kap Y2, Z0 = s0 - kap^2 Y2 (and conjugates)')
kap, kapb = F1('kap'), F1('kapb')
s0, s0b = sp.symbols('s0 s0b')
sub = {Z1: 0, Ym1: 0, H2: 0, Hm2: 0, H1: kap*Y2, Hm1: kapb*Zm2, Z0: s0 - kap**2*Y2, Y0: s0b - kapb**2*Zm2}
E1a = {k: v.subs(sub).doit() for k, v in E1.items()}
E2a = {k: v.subs(sub).doit() for k, v in E2.items()}
chk('E1[2] = 0', E1a[2])
chk('E2[2] = 0', E2a[2])
chk('E1[1] = Y2_t (Zm1_t - kap^2 Y1_t + 2 kap H0_t)', E1a[1] - dt(Y2)*(dt(Zm1) - kap**2*dt(Y1) + 2*kap*dt(H0)))
chk('E2[1] = -Y2_t (Zm1 + kap^2 Y1) + 2 Y2 (Zm1_t + kap H0_t)', E2a[1] - (-dt(Y2)*(Zm1 + kap**2*Y1) + 2*Y2*(dt(Zm1) + kap*dt(H0))))
chk('E1[0] = (1 + kap kapb)^2 Y2_t Zm2_t + Zm1_t Y1_t + H0_t^2',
    E1a[0] - ((1 + kap*kapb)**2*dt(Y2)*dt(Zm2) + dt(Zm1)*dt(Y1) + dt(H0)**2))
print('case A, static Zm1, Y1, H0 with Zm1 = -kap^2 Y1')
A1b = F1('A1b'); h0 = F1('h0')
sub2 = {Zm1: -kap**2*A1b, Y1: A1b, H0: h0}
E1c = {k: v.subs(sub2).doit() for k, v in E1a.items()}
E2c = {k: v.subs(sub2).doit() for k, v in E2a.items()}
for m in (1, 2, 3, 4):
    chk(f'E1[{m}] = 0', E1c.get(m, 0))
    chk(f'E2[{m}] = 0', E2c.get(m, 0))
chk('E2[0] = 2 (1 + kap kapb)(Zm2_t Y2 - Y2_t Zm2)', E2c[0] - 2*(1 + kap*kapb)*(dt(Zm2)*Y2 - dt(Y2)*Zm2))

# ---------- null-coordinate vector algebra against Cartesian ----------------------------------------------------
print('null coordinates')
u = sp.symbols('u1:4'); v = sp.symbols('v1:4')
nul = lambda a: (a[0] + sp.I*a[1], a[0] - sp.I*a[1], a[2])
cr = sp.Matrix(u).cross(sp.Matrix(v))
U, V = nul(u), nul(v)
crn = (sp.I*(U[2]*V[0] - U[0]*V[2]), -sp.I*(U[2]*V[1] - U[1]*V[2]), (U[1]*V[0] - U[0]*V[1])/(2*sp.I))
for i in range(3):
    chk(f'cross component {i}', nul(cr)[i] - crn[i])
chk('dot', sp.Matrix(u).dot(sp.Matrix(v)) - ((U[0]*V[1] + U[1]*V[0])/2 + U[2]*V[2]))
print('ALL OK' if ok else 'SOME CHECK FAILED')
