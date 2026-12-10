"""Rational certificate arithmetic for cells in the (b,q) plane."""
from fractions import Fraction

import sympy as sp

from field_faces import b, q

ONE = (0, 0, 1)
ZERO = (0, 0, 0)
B = (1, 0, 0)
Q = (0, 1, 0)


def vector(polynomial):
    polynomial = sp.Poly(polynomial, b, q, domain=sp.QQ)
    assert polynomial.total_degree() <= 1
    return tuple(Fraction(polynomial.coeff_monomial(x)) for x in (b, q, 1))


def expr(v):
    return v[0]*b + v[1]*q + v[2]


def neg(v):
    return tuple(-a for a in v)


def sub(v, w):
    return tuple(a-d for a, d in zip(v, w, strict=True))


def domain(chart):
    if chart == "Z":
        return [(B, ">"), (Q, ">=")]
    assert chart in ("C", "D")
    return [(B, ">"), ((1, -1, 0), ">")]


def branch(form, sign):
    if sign == -1:
        return neg(form), ">"
    return tuple(form), "=" if sign == 0 else ">"


def premises(cell):
    """Positive/weak forms in the order addressed by a comparison witness."""
    out = [(ONE, True)]
    for form, relation in cell:
        if relation == "=":
            out.extend([(form, False), (neg(form), False)])
        else:
            assert relation in (">=", ">")
            out.append((form, relation == ">"))
    return out


def verify(cell, goal, cert, strict):
    """A positive combination of weak inequalities is strict if a strict summand occurs."""
    basis = premises(cell)
    total = [Fraction(0)]*3
    positive = False
    for index, weight in cert:
        assert type(index) is int and 0 <= index < len(basis)
        form, is_strict = basis[index]
        weight = Fraction(weight)
        assert weight > 0
        total = [s + weight*x for s, x in zip(total, form, strict=True)]
        positive |= is_strict
    assert tuple(total) == tuple(goal) and (positive or not strict), (goal, cert, cell)


def hull(cell):
    """Solve the equations in the current cell by successive affine substitutions."""
    substs = {b: b, q: q}
    for form, relation in cell:
        if relation != "=":
            continue
        eq = expr(form).subs(substs, simultaneous=True).expand()
        variable = next((v for v in (q, b) if eq.coeff(v)), None)
        if variable is None:
            assert eq == 0
            continue
        value = -eq.subs(variable, 0) / eq.coeff(variable)
        substs = {k: e.subs(variable, value) for k, e in substs.items()}
    return substs
