"""Helpers: my engine's rows as sympy expressions in c,d,x,U,V,Z,b and the profile symbols."""
import sympy as sp
from own_rows import Engine, PARAMS

c, d, x, U, V, Z, b, t = sp.symbols('c d x U V Z b t')
P = {k: sp.Symbol(k) for k in PARAMS}
MAP = {'t': t, 'x': x, 'b': b, 'c0': c, 'd0': d, 'c1': U, 'd1': V, 'c2': Z, 'ic': 1 / c, 'id': 1 / d, **P}


def to_sym(E, f):
    names = E.names
    acc = []
    for e, co in f.terms():
        term = sp.Rational(int(co.numerator), int(co.denominator))
        for k, n in zip(names, e):
            if n:
                term *= MAP[k]**n
        acc.append(term)
    return sp.Add(*acc)


_E = None


def engine():
    global _E
    if _E is None:
        _E = Engine().build()
    return _E


def rows(names):
    """name -> (p, q, h) sympy"""
    E = engine()
    out = {}
    for nm in names:
        f, top, ip = E.free_row(nm)
        out[nm] = tuple(to_sym(E, g) for g in E.layers(f))
    return out
