"""Safe sympy -> Singular text for polynomials in ring variables with coefficients in Q(r).
Singular lexes "z^2/4" as z^(2/4) and "(1)/(8)" as int division; every term is written as (num)/(den)*monomial with num, den written via number(...)."""
import sympy as sp


def _pw(e):
    return str(e).replace('**', '^')


def coef(cf, par):
    num, den = sp.fraction(sp.together(sp.cancel(cf)))
    pn, pd = sp.Poly(num, *par), sp.Poly(den, *par)
    cn, pn = pn.clear_denoms(); cd, pd = pd.clear_denoms()
    # num/den = (pn/cn)/(pd/cd) = (pn*cd)/(pd*cn)
    pn = pn * int(cd); pd = pd * int(cn)
    def txt(p):
        out = []
        for mon, a in p.terms():
            m = '*'.join(f'{s}^{n}' for s, n in zip(par, mon) if n)
            out.append(f'number({int(a)})' + ('*' + m if m else ''))
        return '+'.join(out) if out else '0'
    return f'({txt(pn)})/({txt(pd)})'


def sing(e, gens, par=(sp.Symbol('r'),)):
    e = sp.expand(e)
    if e == 0:
        return '0'
    num, den = sp.fraction(sp.together(e))
    assert not any(den.has(g) for g in gens), ('denominator in ring variables', den)
    p = sp.Poly(sp.expand(num), *gens)
    out = []
    for mon, cf in p.terms():
        m = '*'.join(f'{g}^{n}' for g, n in zip(gens, mon) if n)
        out.append(coef(cf.as_expr() / den, par) + ('*' + m if m else ''))
    return '+'.join(out)
