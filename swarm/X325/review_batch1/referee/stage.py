import sys, time, pickle
from conic import *
from linalg import *
S = MP.sym

def solve_q2(a, A, B, c0, s0, k0, om, N=16):
    """returns env: b11, b02, b20, pp as MP in I2 (and whatever else stays free)"""
    def bfun(i, j): return S("b%d%d" % (i, j))
    prof = dict(b=bfun, I2=S("I2"), I4=S("I4"), I6=S("I6"), j2=Fr(0), j4=S("j4"), pp=S("pp"), pp2=S("pp2"), pp4=S("pp4"))
    d, aux = conic_data(a, A, B, om, c0, s0, k0, prof, (S("U"), S("V")), N)
    cx = Ctx(d)
    red, monos = rref_equations(Q(cx, 2).c)
    return red

def lin_solve_2x2(red):
    """red[0]: I2^2 + c1*b20 + c2*pp + c0 = 0 ; red[1]: I2 + e1*b20 + e2*pp + e0 = 0 -> b20, pp as MP(I2)"""
    g = lambda r, key: r.d.get(key, Fr(0))
    kb, kp, k0_ = (("b20", 1),), (("pp", 1),), ()
    c1, c2, c0 = g(red[0], kb), g(red[0], kp), g(red[0], k0_)
    e1, e2, e0 = g(red[1], kb), g(red[1], kp), g(red[1], k0_)
    I2 = S("I2")
    r1 = -(I2 * I2) - c0     # c1 b20 + c2 pp = r1
    r2 = -I2 - e0            # e1 b20 + e2 pp = r2
    det = c1 * e2 - c2 * e1
    b20 = (r1 * e2 - r2 * c2) / det
    pp = (r2 * c1 - r1 * e1) / det
    return b20, pp
