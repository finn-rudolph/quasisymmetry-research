"""Faces of the ten statement equations in the referee's wall chart, as sympy expressions.

faces(h) -> dict name -> list of layers (sympy, in Z, x, l0.., p0.., b, h, profiles), lowest first, after the
leading zero layers are dropped; also the row combination R1 - T^2 R2 (its layers).
Uses reng.py at relative precision PREC (default 6).
"""
import sys
import sympy as sp

sys.path.insert(0, 'swarm/M154/review')
import reng

SYM = {n: sp.Symbol(n) for n in reng.COEF}


def to_sp(f):
    return sp.sympify(str(f), locals=SYM) if not f.is_zero() else sp.Integer(0)


def faces(hval=None, prec=6, names=('E1', 'E2', 'R0', 'R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7')):
    eqs, _ = reng.load_equations()
    eng = reng.Engine(prec, h=hval)
    out, ser = {}, {}
    for nm in names:
        Nc, Nd, s = eng.convert(eqs[nm])
        ser[nm] = s
        s = s.normalize()
        out[nm] = (s.o, [to_sp(f) for f in s.c])
    if 'R1' in ser and 'R2' in ser:
        s = (ser['R1'] - ser['R2'].shiftT(2)).normalize()
        out['W'] = (s.o, [to_sp(f) for f in s.c])
    return out
