"""Check of momentum.md §3 (lines 43-57): subtracting the two volume equations with different normal
derivatives L_{1,1} != L_{1,2}.

Pass i:  Udot/F = j_i (beta C + k_i G) + w_i (beta S + k_i C),  j_i = h L1_i + Gam/F  (Proposition 11 (1)).
Lane: with j=(k1 j1-k2 j2)/dk, b=(beta(j1-j2)+k1 w1-k2 w2)/dk, e=beta(w1-w2)/dk,
      lambda0 = beta(j_i - j) + k_i (w_i - b), lambda1 = beta w_i - k_i e,
      claims  j G + b C + e S = 0  and  Udot/F = (beta j + lambda0) C + lambda1 S.
"""
import sympy as sp

beta, C, G, S, k1, k2, w1, w2, h, L11, L12, Gam, F = sp.symbols('beta C G S k1 k2 w1 w2 h L11 L12 Gamma F')
j1 = h * L11 + Gam / F
j2 = h * L12 + Gam / F
dk = k1 - k2
pass_eq = {1: j1 * (beta * C + k1 * G) + w1 * (beta * S + k1 * C),
           2: j2 * (beta * C + k2 * G) + w2 * (beta * S + k2 * C)}
j = (k1 * j1 - k2 * j2) / dk
bb = (beta * (j1 - j2) + k1 * w1 - k2 * w2) / dk
e = beta * (w1 - w2) / dk
gram = j * G + bb * C + e * S
print('difference of the two passes / dk  minus  (jG+bC+eS):', sp.simplify((pass_eq[1] - pass_eq[2]) / dk - gram))
for i, (ki, ji, wi) in {1: (k1, j1, w1), 2: (k2, j2, w2)}.items():
    lam0 = beta * (ji - j) + ki * (wi - bb)
    lam1 = beta * wi - ki * e
    lane = (beta * j + lam0) * C + lam1 * S
    # residual after using the Gram equation (add any multiple of it: here k_i times it)
    resid = sp.simplify(pass_eq[i] - lane - ki * gram)
    print('pass', i, ': Udot/F - lane formula - k_i*(Gram) =', sp.factor(resid))
mu = sp.factor(sp.simplify(k1 * (j1 - j)))
print('mu = k_i (j_i - j) =', mu, '; same for i=2:', sp.simplify(k2 * (j2 - j) - k1 * (j1 - j)) == 0)
print('missing term is mu*G, zero iff L11 = L12 (or k1 k2 = 0); time independent, but G is eliminated only')
print('through G = -(bC+eS)/j with j = j0 + Gamma/F time dependent when Gamma != 0.')
