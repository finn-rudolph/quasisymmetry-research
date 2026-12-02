#!/usr/bin/env python3
"""Second referee of M132: the Taylor coefficients of h(F, G) forced by div B = 0, derived here from (S2)/(D):

    div B = 0 in the coordinates (chi, F, G) with volume form W^{-1} dchi dF dG and B = F d_chi + G d_F + h d_G
    <=>  d_F(G / w) + d_G(h / w) = 0  <=>  h_G = G L_F + h L_G,   L = log w.

With f = F - 1, h = sum h_ij f^i G^j / (i! j!), L = sum l_ij f^i G^j / (i! j!), the coefficients h_ij with j >= 1 are
solved order by order; h_i0 (h_F, h_FF, h_FFF, h_FFFF) and all l_ij stay free. Printed for orders <= 4 and compared
with the relations listed in M126 result.md Section 5 (orders <= 3).
"""
import sympy as sp

ORDER = 4


def relations(order=ORDER):
    f, G = sp.symbols('f G')
    hs = {(i, j): sp.Symbol(f'h{i}{j}') for i in range(order + 1) for j in range(order + 1) if 1 <= i + j <= order}
    ls = {(i, j): sp.Symbol(f'l{i}{j}') for i in range(order + 1) for j in range(order + 1) if 1 <= i + j <= order - 1}
    h = sum(v * f**i * G**j / (sp.factorial(i) * sp.factorial(j)) for (i, j), v in hs.items())
    L = sum(v * f**i * G**j / (sp.factorial(i) * sp.factorial(j)) for (i, j), v in ls.items())
    E = sp.expand(sp.diff(h, G) - G * sp.diff(L, f) - h * sp.diff(L, G))
    sol = {}
    for tot in range(order):            # the coefficient of f^a G^b, a + b = tot, contains h_{a, b+1}
        for b in range(tot + 1):
            a = tot - b
            coeff = sp.Poly(E, f, G).coeff_monomial(f**a * G**b)
            coeff = sp.expand(coeff.subs(sol))
            target = hs[(a, b + 1)]
            s_ = sp.solve(sp.Eq(coeff, 0), target)
            assert len(s_) == 1
            sol[target] = sp.expand(s_[0])
    return sol


if __name__ == '__main__':
    sol = relations()
    for k, v in sol.items():
        print(f'{k} = {v}')
    # M126 Section 5: h_FG = h_F om_G, h_GG = om_F, h_FFG = h_FF om_G + 2 h_F l_FG,
    # h_FGG = l_FF + h_FG om_G + h_F l_GG, h_GGG = 2 l_FG + h_GG om_G   (om = l10, l01; l_FF = l20 ...)
    S = sp.Symbol
    h10, h20, l10, l01, l20, l11, l02 = [S(n) for n in ('h10', 'h20', 'l10', 'l01', 'l20', 'l11', 'l02')]
    m126 = {S('h01'): 0, S('h11'): h10 * l01, S('h02'): l10, S('h21'): h20 * l01 + 2 * h10 * l11,
            S('h12'): l20 + h10 * l01 * l01 + h10 * l02, S('h03'): 2 * l11 + l10 * l01}
    ok = all(sp.expand(sol[k] - v) == 0 for k, v in m126.items())
    print('agrees with M126 Sec. 5 at orders <= 3:', ok)
