"""Check (1) the Hasimoto soliton solves r_T = r_s x r_ss, (2) the linearised LIE in the Frenet frame
(NOTES.md) on V = dr/dnu and V = dr/dtau0 (40-digit evaluation of symbolic derivatives),
(3) the leaf constraint derived from beta = w/kappa (abstract symbolic identity)."""
import sympy as sp
import mpmath as mp

mp.mp.dps = 40
s, T, nu, t0 = sp.symbols('s T nu tau0', real=True)
eta = nu*(s - 2*t0*T)
Th = t0*s + (nu**2 - t0**2)*T
A = 2*nu/(nu**2 + t0**2)
r = sp.Matrix([s - A*sp.tanh(eta), A/sp.cosh(eta)*sp.cos(Th), A/sp.cosh(eta)*sp.sin(Th)])
d = sp.diff
pt = (mp.mpf(3)/7, mp.mpf(2)/5, mp.mpf(6)/5, mp.mpf(1)/3)

def ev(e):
    return abs(sp.lambdify((s, T, nu, t0), e, 'mpmath')(*pt))

rs, rss, rT = d(r, s), d(r, s, 2), d(r, T)
res = (rT - rs.cross(rss))
print("LIE residual:", mp.nstr(max(ev(c) for c in res), 5), " |r_s|^2-1:", mp.nstr(ev(rs.dot(rs) - 1), 5))

tvec = rs
kap = sp.sqrt(rss.dot(rss))
nvec = rss/kap
bvec = tvec.cross(nvec)
tau = -d(bvec, s).dot(nvec)
print("kappa - 2 nu sech:", mp.nstr(ev(kap - 2*nu/sp.cosh(eta)), 5), " tau - tau0:", mp.nstr(ev(tau - t0), 5))

for par in (nu, t0):
    V = d(r, par)
    al, be, ga = V.dot(tvec), V.dot(nvec), V.dot(bvec)
    e0 = d(al, s) - kap*be
    e1 = d(al, T) - (-2*kap*tau*be - kap*d(ga, s) + d(kap, s)*ga)
    e2 = d(be, T) - (-d(ga, s, 2) - 2*tau*d(be, s) - d(tau, s)*be + d(kap, s, 2)/kap*ga)
    e3 = d(ga, T) - (d(be, s, 2) + kap**2*be - d(kap, s, 2)/kap*be - 2*tau*d(ga, s) - d(tau, s)*ga)
    print("linearised LIE residuals for d/d%s:" % par, [mp.nstr(ev(e), 5) for e in (e0, e1, e2, e3)],
          " sizes:", [mp.nstr(ev(x), 5) for x in (al, be, ga)])

# (3) abstract derivation of the leaf constraint
K = sp.Function('kappa')(s, T)
Ta = sp.Function('tau')(s, T)
w = sp.Function('w')(T)
a = sp.Function('a')(T)       # a = alpha0'(T) = -Omega
KT = -2*d(K, s)*Ta - K*d(Ta, s)
TT = d(d(K, s, 2)/K - Ta**2 + K**2/2, s)
hs = -(d(w, T)*s + a + 2*w*Ta)/K**2
hT = -2*Ta*hs + w*(1 - 2*d(K, s, 2)/K**3 + 2*d(K, s)**2/K**4)
dT_hs = d(hs, T).subs({d(K, T): KT, d(Ta, T): TT}).doit()
ds_hT = d(hT, s)
C = sp.simplify((dT_hs - ds_hT)*K**2/2)
Gdens = K**2/2 + 2*Ta**2 + 2*(d(K, s)/K)**2
print("C (w const, a const) - d_s[w*G + 2 a tau]:",
      sp.simplify((C - d(w*Gdens + 2*a*Ta, s)).subs({d(w, T): 0, d(a, T): 0}).doit()))
print("C in general minus d_s[w G + 2 a tau] =",
      sp.simplify(C - d(w*Gdens + 2*a*Ta, s)))
