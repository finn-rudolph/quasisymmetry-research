# Referee check of M126 Theorem 2 (Lorentzian example), independent of the lane's code.
import sympy as sp
R, ph, z, R0 = sp.symbols('R phi z R0', positive=True)
X = (R, ph, z)
ginv = sp.diag(1, 1/R**2, -1)          # inverse metric of dR^2 + R^2 dphi^2 - dz^2
vol = R                                 # sqrt|det g|
chi = ph + sp.Rational(1,2)*(R**2-R0**2)*z + z**3/3
grad = lambda f: [sum(ginv[i,j]*sp.diff(f, X[j]) for j in range(3)) for i in range(3)]
dot = lambda f, k: sp.expand(sum(ginv[i,j]*sp.diff(f,X[i])*sp.diff(k,X[j]) for i in range(3) for j in range(3)))
B = grad(chi)
div = sp.simplify(sum(sp.diff(vol*B[i], X[i]) for i in range(3))/vol)
print('div B =', div)
u = [0, 1, 0]
print('u.B =', sp.simplify(sum(sp.Matrix(sp.diag(1,R**2,-1))[i,i]*u[i]*B[i] for i in range(3))))
# [u,B] = d_phi B (components independent of phi)
print('[u,B] =', [sp.diff(b, ph) for b in B])
# i_u i_B mu: mu = R dR^dphi^dz ; i_B mu = R(B^R dphi^dz - B^phi dR^dz + B^z dR^dphi); i_u of that
# i_u (dphi^dz) = dz, i_u(dR^dz)=0, i_u(dR^dphi) = -dR
psi_form = (R*B[0], 0, -R*B[2])   # coefficient of (dR, dphi, dz): R*B^R dz - R*B^z dR -> careful below
# i_u i_B mu = R*(B^R * dz - B^z * (-dR))? compute directly with wedge rule
# i_B mu = R*(B^R dphi^dz + B^phi dz^dR + B^z dR^dphi); i_u = contraction with d_phi in first slot:
# i_u(dphi^dz)=dz, i_u(dz^dR)=0, i_u(dR^dphi) = -dR  ->  i_u i_B mu = R B^R dz - R B^z dR ; brief: (B x u).dx = i_u i_B mu up to sign
dpsi = (-R*B[2], 0, R*B[0])  # (dR, dphi, dz) components
psi = sp.Rational(1,8)*(R**2-R0**2)**2 + sp.Rational(1,2)*R**2*z**2
print('d psi check:', [sp.simplify(sp.diff(psi, X[i]) - dpsi[i]) for i in range(3)])
Hs = sp.hessian(psi, (R, z)).subs({R:R0, z:0})
print('Hessian of psi on Gamma:', Hs)
F = dot(chi, chi); G = dot(chi, F); H = dot(chi, G)
# W = vol * det(grad F, grad G, grad chi) components
M = sp.Matrix([grad(F), grad(G), grad(chi)])
W = sp.simplify(vol*M.det())
W0 = sp.simplify(W.subs({R:R0, z:0}))
print('W on Gamma =', W0, ' F on Gamma =', sp.simplify(F.subs({R:R0,z:0})))
# h(F,G) along z = 0 (where G = 0): expand in r = R - R0
r = sp.symbols('r')
Fz0 = sp.simplify(F.subs(z, 0)); Gz0 = sp.simplify(G.subs(z, 0)); Hz0 = sp.simplify(H.subs(z,0))
print('G on z=0:', Gz0)
# check d/dz of G at z=0 nonzero to have (F,G) coords; compute h_F, h_FF for R0=1 via series in rho = R^2-1
for R0v in [1, sp.Rational(3,2)]:
    Fs = sp.series(Fz0.subs({R0:R0v, R:R0v+r}), r, 0, 5).removeO()
    Hs_ = sp.series(Hz0.subs({R0:R0v, R:R0v+r}), r, 0, 5).removeO()
    # invert: express H as series in (F - F0)
    F0 = Fs.subs(r, 0); t = sp.symbols('t')
    # solve r as series in t = F - F0
    a = sp.symbols('a1:5')
    rs = sum(a[i]*t**(i+1) for i in range(4))
    eqs = sp.expand(sp.series(Fs.subs(r, rs) - F0 - t, t, 0, 5).removeO())
    sol = sp.solve([eqs.coeff(t, k) for k in range(1,5)], a, dict=True)[0]
    Ht = sp.expand(sp.series(Hs_.subs(r, rs.subs(sol)), t, 0, 4).removeO())
    print('R0 =', R0v, ': F0 =', F0, ' h(F,0) =', Ht, ' -> h_F =', Ht.coeff(t,1), ' h_FF =', 2*Ht.coeff(t,2), ' -R0^2 =', -R0v**2)
