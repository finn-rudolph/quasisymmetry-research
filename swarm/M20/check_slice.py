"""Exact symbolic checks of the slice (level-set) formulas against the Ricci tensor of the normal form.
 gamma = dpsi^2/p + p F (dt - mu dpsi)^2 (induced metric on chi = const), N = F^-1/2, beta = -d_t/F,
 K0 = -(1/2N) L_beta gamma, k = (1/2N) d_chi gamma, K = K0 + k, c = F_t^2/F^3 - F_tt/(2 F^2).
 (1) tau1 (the Ricci combination without chi-derivatives) = 2 F^3 p^3 [2 kappa_gamma - Lap_gamma N / N - c].
 (2) tr_gamma K = -F_t/(2 F^1.5); tr_gamma k = 0.
 (3) Gauss: G^{chi chi}-numerator = -2 F^2 p^3 [2 kappa - (trK)^2 + |K|^2].
 (4) L1 = c_a a + c_b b + c_0: (c_a - 6 tau1, c_b) = common factor * (Hess f(e2,e2) - Hess f(e1,e1), -2 Hess f(e1,e2)) in strain
     variables, f = F^(-3/4), e1 = sqrt(p)(d_psi + mu d_t), e2 = d_t/sqrt(pF); i.e. L1 = factor * <d_chi gamma, Hess_gamma f> + c_0.
 (5) evolution: d_chi k = (2 L_beta k)^o + E^o(gamma) + N |k|^2 gamma, E = L_beta K0 + N K0 gamma^-1 K0 - Hess N,
     holds identically once p_chichi, mu_chichi are replaced by the evolution equations (modulo tau1 and Gauss if needed).
 Square roots are removed by F = Fs^2, p = ps^2 (Fs, ps > 0)."""
import sympy as sp, pickle
from dp import *
st = pickle.load(open('swarm/M20/runs/strain_sys.pkl', 'rb'))
sp_ = pickle.load(open('swarm/M20/runs/nf_split.pkl', 'rb'))
tau1 = st['tau1']
p, m, F = P(0,0,0), M(0,0,0), FF(0,0)
a, b = P(0,1,0), M(0,1,0)
Fs, ps = sp.symbols('Fs ps', positive=True)
def clean(e):
    return sp.simplify(sp.together(sp.sympify(e).subs({F: Fs**2, p: ps**2})))
Ds = [lambda e: D(e, 0), lambda e: D(e, 2)]
gam = sp.Matrix([[1/p + p*F*m**2, -p*F*m], [-p*F*m, p*F]])
gi = gam.inv().applyfunc(sp.simplify)
Gm = [[[sp.together(sum(gi[k, l]*(Ds[j](gam[l, i]) + Ds[i](gam[l, j]) - Ds[l](gam[i, j])) for l in range(2))/2)
        for j in range(2)] for i in range(2)] for k in range(2)]
def Riem(l, k, i, j):
    s = Ds[i](Gm[l][k][j]) - Ds[j](Gm[l][k][i])
    for q in range(2):
        s += Gm[l][i][q]*Gm[q][k][j] - Gm[l][j][q]*Gm[q][k][i]
    return s
kap = sp.together(sum(gam[0, l]*Riem(l, 1, 0, 1) for l in range(2))/gam.det())
def hess(f):
    return sp.Matrix(2, 2, lambda i, j: Ds[i](Ds[j](f)) - sum(Gm[k][i][j]*Ds[k](f) for k in range(2)))
tr = lambda T: sum(gi[i, j]*T[i, j] for i in range(2) for j in range(2))
ip = lambda S, T: sum(gi[i, k]*gi[j, l]*S[i, j]*T[k, l] for i in range(2) for j in range(2) for k in range(2) for l in range(2))
def lie(v, T):
    return sp.Matrix(2, 2, lambda i, j: sum(v[k]*Ds[k](T[i, j]) for k in range(2))
                     + sum(T[k, j]*Ds[i](v[k]) + T[i, k]*Ds[j](v[k]) for k in range(2)))
N = F**sp.Rational(-1, 2)
c = FF(0,1)**2/F**3 - FF(0,2)/(2*F**2)
E1 = 2*kap - tr(hess(N))/N - c
print('(1) tau1 - 2 F^3 p^3 [2 kappa - Lap N/N - c] =', clean(tau1 - 2*F**3*p**3*E1))
beta = [0, -1/F]
K0 = -lie(beta, gam)/(2*N)
kk = gam.applyfunc(lambda e: D(e, 1))/(2*N)
K = K0 + kk
print('(2) tr K + F_t/(2 F^1.5) =', clean(tr(K) + FF(0,1)/(2*F**sp.Rational(3, 2))), '; tr k =', clean(tr(kk)))
print('(3) Gauss numerator + 2 F^2 p^3 [2 kappa - trK^2 + |K|^2] =', clean(sp_['Gcc'] + 2*F**2*p**3*(2*kap - tr(K)**2 + ip(K, K))))
pol = sp.Poly(st['L1'], a, b)
ca, cb, c0 = pol.coeff_monomial(a), pol.coeff_monomial(b), pol.coeff_monomial(1)
f = F**sp.Rational(-3, 4)
Hf = hess(f)
dgam = gam.applyfunc(lambda e: D(e, 1))
lin = ip(dgam, Hf)                       # <d_chi gamma, Hess f>, linear in (a, b)
fac = sp.Rational(16, 3)*F**sp.Rational(15, 4)*p**4
print('(4) c_a a + c_b b - 6 tau1 a - (16/3) F^(15/4) p^4 <d_chi gamma, Hess F^(-3/4)> =', clean((ca - 6*tau1)*a + cb*b - fac*lin))
# (5) evolution of k
pcc, mcc = sp_['pcc'], sp_['mcc']
sub2 = {P(0,2,0): pcc, M(0,2,0): mcc}
dk = kk.applyfunc(lambda e: D(e, 1)).subs(sub2)
Lbk = lie(beta, kk)
tf = lambda T: T - tr(T)*gam/2
Ecal = lie(beta, K0) + N*K0*gi*K0 - hess(N)
rhs = tf(2*Lbk) + tf(Ecal) + N*ip(kk, kk)*gam
Z = (dk - rhs)
Zc = Z.applyfunc(clean)
print('(5) d_chi k - [(2 L_beta k)^o + E^o + N|k|^2 gamma] with the evolution equations inserted: zero entries?', [z == 0 for z in Zc])
t1 = clean(tau1)
print('    residual / tau1 (must be free of derivatives: the two solved evolution equations differ from the trace-free ones by tau1):',
      [sp.simplify(z/t1) for z in Zc])
