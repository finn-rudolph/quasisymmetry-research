"""Jet calculus on one surface: U_ij = d_s^i d_t^j U ; profile functions f_j = d_t^j f (f in a,b,c,a1,c1); constants."""
import sympy as sp, re
def _shift(sym, var):
    nm = str(sym)
    m = re.fullmatch(r'(U|l)_(\d)(\d)', nm)
    if m:
        i, j = int(m.group(2)), int(m.group(3))
        return sp.Symbol('%s_%d%d' % (m.group(1), i + (var == 's'), j + (var == 't')))
    m = re.fullmatch(r'(a|b|c|a1|c1)_(\d+)', nm)
    if m:
        return sp.Integer(0) if var == 's' else sp.Symbol('%s_%d' % (m.group(1), int(m.group(2)) + 1))
    return sp.Integer(0)
def D(e, var):
    return sum(sp.diff(e, x) * _shift(x, var) for x in e.free_symbols)
Dt = lambda e: D(e, 't'); Ds = lambda e: D(e, 's')
