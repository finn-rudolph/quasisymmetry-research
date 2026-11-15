"""Exact symbolic checks of the slice (level-set) formulas against the Ricci tensor of the normal form.
 (1) tau1 = (no chi-derivative combination of Ricci)  ==  const * [2 kappa_gamma - N^-1 Lap_gamma N - c],
     gamma = dpsi^2/p + p F (dt - mu dpsi)^2, N = F^-1/2, c = F_t^2/F^3 - F_tt/(2 F^2).
 (2) coefficients of the hidden linear relation L1: (c_a - 6 tau1, c_b) are the components of the trace-free
     Hessian of f = F^(-3/4) on (N^2, gamma) in the frame e1 = sqrt(p)(d_psi + mu d_t), e2 = d_t/sqrt(pF).
 (3) Gauss: G^{chi chi} == const * [2 kappa - (trK)^2 + |K|^2], K = K0 + k, K0 = -(1/2N) L_beta gamma, k = (1/2N) d_chi gamma,
     beta = -d_t/F, trK = -F_t/(2 F^1.5)."""
import sympy as sp, pickle
from dp import *
st = pickle.load(open('swarm/M20/runs/strain_sys.pkl', 'rb'))
sp_ = pickle.load(open('swarm/M20/runs/nf_split.pkl', 'rb'))
tau1 = st['tau1']
p, m, F = P(0,0,0), M(0,0,0), FF(0,0)
a, b = P(0,1,0), M(0,1,0)
# slice coordinates y = (psi, t); functions as jets; slice total derivatives D(.,0), D(.,2)
Ds = [lambda e: D(e, 0), lambda e: D(e, 2)]
gam = sp.Matrix([[1/p + p*F*m**2, -p*F*m], [-p*F*m, p*F]])
gi = gam.inv().applyfunc(sp.simplify)
def christ(g, gi):
    G = [[[0]*2 for _ in range(2)] for _ in range(2)]
    for k in range(2):
        for i in range(2):
            for j in range(2):
                G[k][i][j] = sp.together(sum(gi[k, l]*(Ds[j](g[l, i]) + Ds[i](g[l, j]) - Ds[l](g[i, j])) for l in range(2))/2)
    return G
Gm = christ(gam, gi)
def gauss_curv(g, gi, Gm):
    # R_{1212} via Riemann, kappa = R_1212/det
    def Riem(l, k, i, j):   # R^l_{k i j}
        s = Ds[i](Gm[l][k][j]) - Ds[j](Gm[l][k][i])
        for q in range(2):
            s += Gm[l][i][q]*Gm[q][k][j] - Gm[l][j][q]*Gm[q][k][i]
        return s
    R1212 = sum(g[0, l]*Riem(l, 1, 0, 1) for l in range(2))
    return sp.together(R1212/g.det())
kap = gauss_curv(gam, gi, Gm)
def hess(f):
    return sp.Matrix(2, 2, lambda i, j: Ds[i](Ds[j](f)) - sum(Gm[k][i][j]*Ds[k](f) for k in range(2)))
def lap(f):
    H = hess(f); return sum(gi[i, j]*H[i, j] for i in range(2) for j in range(2))
N = F**sp.Rational(-1, 2)
c = FF(0,1)**2/F**3 - FF(0,2)/(2*F**2)
E = sp.together(2*kap - lap(N)/N - c)
ratio = sp.simplify(sp.together(tau1/E))
print('(1) tau1 / [2 kappa - Lap N / N - c] =', ratio)
# (3) Gauss
beta = [0, -1/F]
def lie_g(v, T):   # Lie derivative of a (0,2) tensor along v (components in (psi,t))
    return sp.Matrix(2, 2, lambda i, j: sum(v[k]*Ds[k](T[i, j]) for k in range(2))
                     + sum(T[k, j]*Ds[i](v[k]) + T[i, k]*Ds[j](v[k]) for k in range(2)))
K0 = -lie_g(beta, gam)/(2*N)
dgam = gam.applyfunc(lambda e: D(e, 1))
kk = dgam/(2*N)
K = K0 + kk
trK = sp.simplify(sum(gi[i, j]*K[i, j] for i in range(2) for j in range(2)))
print('    tr K + F_t/(2 F^1.5) =', sp.simplify(trK + FF(0,1)/(2*F**sp.Rational(3, 2))))
K2 = sum(gi[i, k]*gi[j, l]*K[i, j]*K[k, l] for i in range(2) for j in range(2) for k in range(2) for l in range(2))
Gs = sp.together(2*kap - trK**2 + K2)
print('(3) G^{chi chi}-numerator / [2 kappa - trK^2 + |K|^2] =', sp.simplify(sp.together(sp_['Gcc']/Gs)))
# (2) L1 coefficients vs trace-free Hessian of f = F^(-3/4)
L1 = st['L1']
pol = sp.Poly(L1, a, b)
ca, cb = pol.coeff_monomial(a), pol.coeff_monomial(b)
f = F**sp.Rational(-3, 4)
Hf = hess(f)
e1 = [sp.sqrt(p), sp.sqrt(p)*m]; e2 = [0, 1/sp.sqrt(p*F)]
H11 = sum(Hf[i, j]*e1[i]*e1[j] for i in range(2) for j in range(2))
H22 = sum(Hf[i, j]*e2[i]*e2[j] for i in range(2) for j in range(2))
H12 = sum(Hf[i, j]*e1[i]*e2[j] for i in range(2) for j in range(2))
# strain: d_chi gamma = s1 (e2^2 - e1^2) + 2 s2 e1 e2 with s1 = a/p, s2 = -p sqrt(F) b ; <h, Hess f> = s1 (H22 - H11) + 2 s2 H12
r_b = sp.simplify(sp.together(cb/(-2*p*sp.sqrt(F)*H12)))
print('(2) c_b / (-2 p sqrt(F) Hess f(e1,e2)) =', r_b)
r_a = sp.together((ca - 6*tau1) - r_b*(H22 - H11)/p)
print('    c_a - 6 tau1 - [same factor] * (Hess f(e2,e2) - Hess f(e1,e1))/p =', sp.simplify(r_a))
