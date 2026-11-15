"""Exact verification of the first hidden condition (Lemma 4 of theorem.md).
 Identity for arbitrary jets of p, mu (3 variables) and F(psi,t):
   D_chi tau1 = l1 D_psi K1 + l2 D_t K1 + l3 D_psi K2 + l4 D_t K2 + n1 K1 + n2 K2 + L1/(2p),
 K1 = 4 F p^2 G^chi_psi, K2 = 4 p^2 G^chi_t (mixed Einstein components, linear in the strain),
 L1 = c_a a + c_b b + c_0 (a = p_chi, b = mu_chi) with
   c_a a + c_b b = 6 tau1 a + (16/3) F^(15/4) p^4 <d_chi gamma, Hess_gamma F^(-3/4)>,
   c_0 = 8 F^4 p^4 div_gamma(N^3 A),  A = d(tr K) - div_gamma K0  (Codazzi defect of the symmetric ansatz K0)."""
import sympy as sp, pickle
from dp import *
st = pickle.load(open('swarm/M20/runs/strain_sys.pkl', 'rb'))
e = pickle.load(open('swarm/M20/runs/nf_eqs.pkl', 'rb'))
g, Gup = e['g'], e['Gup']
tau1, K, L1, lam, nu = st['tau1'], st['K'], st['L1'], st['lam'], st['nu']
p, m, F = P(0,0,0), M(0,0,0), FF(0,0)
a, b = P(0,1,0), M(0,1,0)
# normalisation of K1, K2
mixed = [sp.together(sum(Gup[1, k]*g[k, i] for k in range(3))) for i in (0, 2)]
print('K1 - 4 F p^2 G^chi_psi =', sp.simplify(K[0] - 4*F*p**2*mixed[0]), '; K2 - 4 p^2 G^chi_t =', sp.simplify(K[1] - 4*p**2*mixed[1]))
print('multipliers l =', lam)
ident = D(tau1, 1) - (lam[0]*D(K[0], 0) + lam[1]*D(K[0], 2) + lam[2]*D(K[1], 0) + lam[3]*D(K[1], 2)) - nu[0]*K[0] - nu[1]*K[1] - L1/(2*p)
print('identity residual:', sp.simplify(sp.together(ident)))
# geometric form of c_0
Fs, ps = sp.symbols('Fs ps', positive=True)
clean = lambda q: sp.simplify(sp.together(sp.sympify(q).subs({F: Fs**2, p: ps**2})))
Ds = [lambda q: D(q, 0), lambda q: D(q, 2)]
gam = sp.Matrix([[1/p + p*F*m**2, -p*F*m], [-p*F*m, p*F]]); gi = gam.inv().applyfunc(sp.simplify)
Gm = [[[sp.together(sum(gi[k, l]*(Ds[j](gam[l, i]) + Ds[i](gam[l, j]) - Ds[l](gam[i, j])) for l in range(2))/2)
        for j in range(2)] for i in range(2)] for k in range(2)]
N = F**sp.Rational(-1, 2); beta = [0, -1/F]
def lie(v, T):
    return sp.Matrix(2, 2, lambda i, j: sum(v[k]*Ds[k](T[i, j]) for k in range(2))
                     + sum(T[k, j]*Ds[i](v[k]) + T[i, k]*Ds[j](v[k]) for k in range(2)))
K0 = -lie(beta, gam)/(2*N)
def cov2(T, l, i, j):   # nabla_l T_ij
    return Ds[l](T[i, j]) - sum(Gm[q][l][i]*T[q, j] + Gm[q][l][j]*T[i, q] for q in range(2))
divK0 = [sum(gi[l, i]*cov2(K0, l, i, j) for l in range(2) for i in range(2)) for j in range(2)]
trK = -FF(0,1)/(2*F**sp.Rational(3, 2))
A = [Ds[j](trK) - divK0[j] for j in range(2)]
w = [N**3*A[j] for j in range(2)]
divw = sum(gi[i, j]*(Ds[i](w[j]) - sum(Gm[q][i][j]*w[q] for q in range(2))) for i in range(2) for j in range(2))
c0 = sp.Poly(L1, a, b).coeff_monomial(1)
print('c_0 - 8 F^4 p^4 div(N^3 A) =', clean(c0 - 8*F**4*p**4*divw))
# Codazzi in geometric form: K_j proportional to (div k - A)_j ?
kk = gam.applyfunc(lambda q: D(q, 1))/(2*N)
divk = [sum(gi[l, i]*cov2(kk, l, i, j) for l in range(2) for i in range(2)) for j in range(2)]
for j, nm_ in ((0, 'psi'), (1, 't')):
    print('Codazzi: (div k - A)_%s / K%d =' % (nm_, j+1), clean((divk[j] - A[j])/K[j]))
